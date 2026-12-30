"""Unit tests for the high-performance PCM CW audio synthesizer."""

from __future__ import annotations

import array
import math
import threading
import time
import wave
from pathlib import Path

import pytest

from globalPlugins.cwMaster.core.synth import (
    CWConfig,
    DEFAULT_SAMPLE_RATE,
    MAX_INT16,
    MIN_INT16,
    MorseSynthesizer,
    compute_timing,
)


def _pcm_to_samples(pcm: bytes) -> array.array:
    arr = array.array("h")
    arr.frombytes(pcm)
    return arr


def _rms(samples) -> float:
    if not samples:
        return 0.0
    return math.sqrt(sum(s * s for s in samples) / len(samples))


class TestParisAndFarnsworthTiming:
    """Verify exact PARIS timing and official ARRL Farnsworth spacing."""

    @pytest.mark.parametrize("wpm", [5, 12, 20, 35, 60])
    def test_standard_paris_element_durations(self, wpm: int):
        t = compute_timing(wpm, wpm)
        expected_dot = 1200.0 / wpm
        assert t.dot_ms == pytest.approx(expected_dot, rel=1e-9)
        assert t.dash_ms == pytest.approx(3.0 * expected_dot, rel=1e-9)
        assert t.intra_char_ms == pytest.approx(expected_dot, rel=1e-9)
        assert t.inter_char_ms == pytest.approx(3.0 * expected_dot, rel=1e-9)
        assert t.word_space_ms == pytest.approx(7.0 * expected_dot, rel=1e-9)
        assert t.effective_wpm == pytest.approx(float(wpm), rel=1e-9)

    @pytest.mark.parametrize("wpm", [10, 20, 40])
    def test_paris_word_rate_exact_duration(self, wpm: int):
        synth = MorseSynthesizer(CWConfig(wpm_char=wpm, wpm_farnsworth=wpm))
        d1 = synth.duration_ms("PARIS")
        d2 = synth.duration_ms("PARIS PARIS")
        # Each additional "PARIS" word adds exactly 50 dot units = 60000 / WPM ms
        assert (d2 - d1) == pytest.approx(60000.0 / wpm, abs=1e-6)

    @pytest.mark.parametrize("wpm_char,wpm_eff", [(20, 10), (25, 12), (30, 15), (18, 8)])
    def test_arrl_farnsworth_stretches_inter_and_word_only(self, wpm_char: int, wpm_eff: int):
        t_std = compute_timing(wpm_char, wpm_char)
        t_farn = compute_timing(wpm_char, wpm_eff)

        # Character elements and intra-character space remain at high character WPM
        assert t_farn.dot_ms == pytest.approx(t_std.dot_ms, rel=1e-9)
        assert t_farn.dash_ms == pytest.approx(t_std.dash_ms, rel=1e-9)
        assert t_farn.intra_char_ms == pytest.approx(t_std.intra_char_ms, rel=1e-9)

        # Inter-character and word gaps are elongated proportionally (3:7 ratio preserved)
        assert t_farn.inter_char_ms > t_std.inter_char_ms
        assert t_farn.word_space_ms > t_std.word_space_ms
        assert (t_farn.word_space_ms / t_farn.inter_char_ms) == pytest.approx(7.0 / 3.0, rel=1e-9)

        # Overall PARIS word rate equals exact wpm_eff
        synth = MorseSynthesizer(CWConfig(wpm_char=wpm_char, wpm_farnsworth=wpm_eff))
        word_cycle_ms = synth.duration_ms("PARIS PARIS") - synth.duration_ms("PARIS")
        assert word_cycle_ms == pytest.approx(60000.0 / wpm_eff, abs=1e-6)

    def test_farnsworth_higher_than_char_wpm_clamps_to_char_wpm(self):
        t1 = compute_timing(15, 30)
        t2 = compute_timing(15, 15)
        assert t1 == t2

    def test_audio_buffer_length_matches_duration_ms(self):
        cfg = CWConfig(wpm_char=20, wpm_farnsworth=12, sample_rate=DEFAULT_SAMPLE_RATE)
        synth = MorseSynthesizer(cfg)
        text = "CQ DE W1AW"
        pcm = synth.text_to_wave(text)
        expected_samples = round((synth.duration_ms(text) / 1000.0) * DEFAULT_SAMPLE_RATE)
        actual_samples = len(pcm) // 2
        # Rounding per element can differ by at most a handful of samples (< 0.5 ms)
        assert abs(actual_samples - expected_samples) < 25


class TestEnvelopeQrnQsbAndClipping:
    """Verify raised-cosine envelope, QRN noise floor, QSB fading, volume, and bounds."""

    def test_raised_cosine_tone_starts_and_ends_at_zero(self):
        synth = MorseSynthesizer(CWConfig(wpm_char=20, wpm_farnsworth=20, noise_level=0, volume=100))
        pcm = synth.text_to_wave("T")  # Single dash
        samples = _pcm_to_samples(pcm)
        assert len(samples) > 1000
        assert abs(samples[0]) == 0
        assert abs(samples[-1]) == 0
        # Edge samples near start/end are strongly attenuated compared to mid-tone peak
        mid_peak = max(abs(s) for s in samples[len(samples) // 3 : 2 * len(samples) // 3])
        assert mid_peak > 20000
        assert abs(samples[5]) < mid_peak * 0.05
        assert abs(samples[-6]) < mid_peak * 0.05

    def test_no_sample_overflows_int16_under_extreme_mix(self):
        cfg = CWConfig(
            wpm_char=20,
            wpm_farnsworth=20,
            volume=100,
            noise_level=100,
            qsb_enabled=True,
            qsb_period_sec=2.0,
        )
        synth = MorseSynthesizer(cfg, seed=42)
        pcm = synth.text_to_wave("CQ CQ DE W1AW TEST 599")
        samples = _pcm_to_samples(pcm)
        assert len(samples) > 0
        assert min(samples) >= MIN_INT16
        assert max(samples) <= MAX_INT16

    def test_qrn_zero_silence_is_exact_zeros_and_nonzero_has_energy(self):
        # "I" = ".." -> dot + intra_char silence + dot
        cfg_clean = CWConfig(wpm_char=15, wpm_farnsworth=15, noise_level=0, volume=80)
        synth_clean = MorseSynthesizer(cfg_clean)
        s_clean = _pcm_to_samples(synth_clean.text_to_wave("I"))
        dot_n = synth_clean._dot_samples
        intra_n = synth_clean._intra_samples
        gap_clean = s_clean[dot_n : dot_n + intra_n]
        assert len(gap_clean) == intra_n
        assert all(v == 0 for v in gap_clean)

        cfg_low = CWConfig(wpm_char=15, wpm_farnsworth=15, noise_level=20, volume=80)
        synth_low = MorseSynthesizer(cfg_low, seed=101)
        s_low = _pcm_to_samples(synth_low.text_to_wave("I"))
        gap_low = s_low[dot_n : dot_n + intra_n]
        rms_low = _rms(gap_low)
        assert rms_low > 100.0

        cfg_high = CWConfig(wpm_char=15, wpm_farnsworth=15, noise_level=80, volume=80)
        synth_high = MorseSynthesizer(cfg_high, seed=101)
        s_high = _pcm_to_samples(synth_high.text_to_wave("I"))
        gap_high = s_high[dot_n : dot_n + intra_n]
        rms_high = _rms(gap_high)
        assert rms_high > rms_low * 2.5

    def test_qsb_modulates_signal_amplitude_between_0_1_and_1_0(self):
        # At 10 WPM, a dash is 360 ms and intra-space is 120 ms; "0000" (20 dashes) spans ~9.5 s
        cfg = CWConfig(
            wpm_char=10,
            wpm_farnsworth=10,
            noise_level=0,
            qsb_enabled=True,
            qsb_period_sec=4.0,
            volume=100,
        )
        synth = MorseSynthesizer(cfg)
        pcm = synth.text_to_wave("0000")
        samples = _pcm_to_samples(pcm)

        # Measure peak amplitude inside each dash's steady center region
        dash_n = synth._dash_samples
        intra_n = synth._intra_samples
        inter_n = synth._inter_samples

        peaks = []
        cursor = 0
        for char_idx in range(4):
            for dash_idx in range(5):
                center = samples[cursor + dash_n // 3 : cursor + 2 * dash_n // 3]
                peaks.append(max(abs(v) for v in center))
                cursor += dash_n
                if dash_idx < 4:
                    cursor += intra_n
            if char_idx < 3:
                cursor += inter_n

        max_peak = max(peaks)
        min_peak = min(peaks)
        ratio = min_peak / max_peak
        # QSB spans 0.1 to 1.0, so minimum dash center should dip well below 0.25x and stay >= 0.08x
        assert 0.08 <= ratio <= 0.25, f"Unexpected QSB min/max ratio: {ratio:.3f}"

    def test_volume_zero_mutes_signal_and_volume_scales_amplitude(self):
        s_zero = _pcm_to_samples(
            MorseSynthesizer(CWConfig(volume=0, noise_level=50)).text_to_wave("PARIS")
        )
        assert all(v == 0 for v in s_zero)

        s_low = _pcm_to_samples(MorseSynthesizer(CWConfig(volume=25)).text_to_wave("T"))
        s_high = _pcm_to_samples(MorseSynthesizer(CWConfig(volume=100)).text_to_wave("T"))
        assert max(abs(v) for v in s_high) > max(abs(v) for v in s_low) * 3.5

    def test_empty_or_unencodable_text_returns_empty_bytes(self):
        synth = MorseSynthesizer(CWConfig())
        assert synth.duration_ms("") == 0.0
        assert synth.text_to_wave("") == b""
        assert synth.text_to_wave("   ###   ") == b""


class TestWavStreamingCancellationAndPerformance:
    """Verify streaming WAV export, cancellation, and vectorized synthesis speed."""

    def test_render_wav_file_produces_valid_44100_mono_16bit_riff(self, tmp_path: Path):
        out_wav = tmp_path / "cw_test.wav"
        cfg = CWConfig(wpm_char=20, wpm_farnsworth=15, frequency=750, noise_level=10)
        synth = MorseSynthesizer(cfg, seed=7)
        text = "CQ DE W1AW K"

        written = synth.render_wav_file(text, out_wav)
        assert written > 0
        assert out_wav.is_file()

        raw_header = out_wav.read_bytes()[:12]
        assert raw_header[:4] == b"RIFF"
        assert raw_header[8:12] == b"WAVE"

        with wave.open(str(out_wav), "rb") as wf:
            assert wf.getnchannels() == 1
            assert wf.getsampwidth() == 2
            assert wf.getframerate() == 44100
            assert wf.getnframes() * 2 == written
            actual_sec = wf.getnframes() / 44100.0
            expected_sec = synth.duration_ms(text) / 1000.0
            assert abs(actual_sec - expected_sec) < 0.01

    def test_cancellation_aborts_synthesis_and_cleans_temp_wav(self, tmp_path: Path):
        synth = MorseSynthesizer(CWConfig(wpm_char=20, wpm_farnsworth=20))
        cancel = threading.Event()
        cancel.set()

        assert synth.text_to_wave("PARIS PARIS PARIS", cancel_event=cancel) == b""

        out_wav = tmp_path / "cancelled.wav"
        assert synth.render_wav_file("PARIS PARIS PARIS", out_wav, cancel_event=cancel) == 0
        assert not out_wav.exists()
        # No leftover temporary files
        assert list(tmp_path.iterdir()) == []

    def test_mid_stream_cancellation_stops_iter_wave_chunks_early(self):
        synth = MorseSynthesizer(CWConfig(wpm_char=20, wpm_farnsworth=20))
        cancel = threading.Event()
        yielded = 0
        for _chunk in synth.iter_wave_chunks("ONE TWO THREE FOUR FIVE SIX", cancel_event=cancel):
            yielded += 1
            if yielded == 2:
                cancel.set()
        assert yielded == 2

    def test_synthesis_performance_fast_for_long_text(self):
        # 20 repetitions of "PARIS" at 20 WPM = ~60 seconds of clean CW
        text = " ".join(["PARIS"] * 20)
        synth_clean = MorseSynthesizer(CWConfig(wpm_char=20, wpm_farnsworth=20))
        t0 = time.perf_counter()
        pcm = synth_clean.text_to_wave(text)
        elapsed_clean = time.perf_counter() - t0
        assert len(pcm) > 4_000_000
        assert elapsed_clean < 0.5, f"Clean 60s synthesis too slow: {elapsed_clean:.3f}s"

        # 4 repetitions (~12 s) with QRN + QSB active
        synth_fx = MorseSynthesizer(
            CWConfig(wpm_char=20, wpm_farnsworth=20, noise_level=30, qsb_enabled=True),
            seed=123,
        )
        t1 = time.perf_counter()
        pcm_fx = synth_fx.text_to_wave(" ".join(["PARIS"] * 4))
        elapsed_fx = time.perf_counter() - t1
        assert len(pcm_fx) > 800_000
        assert elapsed_fx < 1.0, f"QRN+QSB synthesis too slow: {elapsed_fx:.3f}s"
