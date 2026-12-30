"""High-performance PCM CW audio synthesizer with raised-cosine envelope, QRN, and QSB.

Implements:
- Exact PARIS standard timing (dot = 1200 / WPM ms, dash = 3 dots, intra = 1 dot,
  inter-character = 3 dots, inter-word = 7 dots).
- Official ARRL Farnsworth spacing (W1NJM method): characters sent at ``wpm_char``,
  inter-character and inter-word gaps stretched proportionally to meet
  ``wpm_farnsworth`` overall word rate.
- Raised-cosine (cos^2 / Hann half-window) attack and decay envelope eliminating
  key clicks.
- Fast ``array``-based PCM s16le generation with optional white-noise QRN and
  continuous sinusoidal QSB ionospheric fading (0.1 to 1.0 signal amplitude).
- Streaming chunk generation and atomic streaming WAV file export with
  cancellation support.
"""

from __future__ import annotations

import array
import math
import os
import random
import sys
import tempfile
import threading
import wave
from dataclasses import dataclass
from pathlib import Path
from typing import Final, Iterator, List, Optional, Union

from .morse import tokenize

DEFAULT_SAMPLE_RATE: Final[int] = 44100
DEFAULT_ATTACK_DECAY_MS: Final[float] = 5.0

MIN_WPM: Final[int] = 5
MAX_WPM: Final[int] = 60
MIN_FREQ_HZ: Final[int] = 300
MAX_FREQ_HZ: Final[int] = 1200
MIN_NOISE: Final[int] = 0
MAX_NOISE: Final[int] = 100
MIN_VOLUME: Final[int] = 0
MAX_VOLUME: Final[int] = 100
MIN_QSB_PERIOD_SEC: Final[float] = 1.0
MAX_QSB_PERIOD_SEC: Final[float] = 30.0

MAX_INT16: Final[int] = 32767
MIN_INT16: Final[int] = -32768

_QSB_LUT_SIZE: Final[int] = 4096
_QSB_LUT_MASK: Final[int] = _QSB_LUT_SIZE - 1
_QSB_MIN_AMP: Final[float] = 0.1
_QSB_MAX_AMP: Final[float] = 1.0
_QSB_LUT: Final[tuple[float, ...]] = tuple(
    _QSB_MIN_AMP + (_QSB_MAX_AMP - _QSB_MIN_AMP) * 0.5 * (1.0 + math.cos(2.0 * math.pi * i / _QSB_LUT_SIZE))
    for i in range(_QSB_LUT_SIZE)
)

# Relative maximum amplitudes before clamping so signal + QRN stay clean and realistic
_SIGNAL_HEADROOM: Final[float] = 0.90
_NOISE_HEADROOM: Final[float] = 0.30
_NOISE_POOL_SECONDS: Final[int] = 3


def _clamp_int(value: int, low: int, high: int) -> int:
    return max(low, min(high, int(value)))


def _clamp_float(value: float, low: float, high: float) -> float:
    return max(low, min(high, float(value)))


@dataclass(slots=True)
class CWConfig:
    """Parameters governing CW audio synthesis."""

    wpm_char: int = 20
    wpm_farnsworth: int = 12
    frequency: int = 700
    noise_level: int = 0
    qsb_enabled: bool = False
    qsb_period_sec: float = 6.0
    volume: int = 80
    sample_rate: int = DEFAULT_SAMPLE_RATE
    attack_decay_ms: float = DEFAULT_ATTACK_DECAY_MS

    def __post_init__(self) -> None:
        self.wpm_char = _clamp_int(self.wpm_char, MIN_WPM, MAX_WPM)
        self.wpm_farnsworth = _clamp_int(self.wpm_farnsworth, MIN_WPM, MAX_WPM)
        self.frequency = _clamp_int(self.frequency, MIN_FREQ_HZ, MAX_FREQ_HZ)
        self.noise_level = _clamp_int(self.noise_level, MIN_NOISE, MAX_NOISE)
        self.qsb_enabled = bool(self.qsb_enabled)
        self.qsb_period_sec = _clamp_float(self.qsb_period_sec, MIN_QSB_PERIOD_SEC, MAX_QSB_PERIOD_SEC)
        self.volume = _clamp_int(self.volume, MIN_VOLUME, MAX_VOLUME)
        self.sample_rate = max(8000, min(96000, int(self.sample_rate)))
        self.attack_decay_ms = _clamp_float(self.attack_decay_ms, 0.5, 25.0)


@dataclass(frozen=True, slots=True)
class TimingSpec:
    """Exact millisecond durations for all Morse elements and spaces."""

    dot_ms: float
    dash_ms: float
    intra_char_ms: float
    inter_char_ms: float
    word_space_ms: float
    effective_wpm: float


def compute_timing(wpm_char: int, wpm_farnsworth: int) -> TimingSpec:
    """Compute exact PARIS and ARRL Farnsworth element durations in milliseconds.

    Under PARIS timing, the word ``PARIS `` comprises 31 dot-units of tones and
    intra-character spaces plus 19 dot-units of inter-character (4 x 3 = 12) and
    inter-word (7) spacing, totaling 50 units:

    - ``dot_ms = 1200 / c``
    - ``dash_ms = 3 * dot_ms``
    - ``intra_char_ms = dot_ms``
    - When ``eff < c``, official ARRL Farnsworth sets:
      ``Ta = (60000 / eff) - (37200 / c)``,
      ``inter_char_ms = 3 * Ta / 19``,
      ``word_space_ms = 7 * Ta / 19``.

    Args:
        wpm_char: Character speed in words per minute (5-60).
        wpm_farnsworth: Target effective speed in words per minute (5-60).

    Returns:
        A ``TimingSpec`` with all five element/space durations in milliseconds.
    """
    c = float(_clamp_int(wpm_char, MIN_WPM, MAX_WPM))
    eff = float(min(int(c), _clamp_int(wpm_farnsworth, MIN_WPM, MAX_WPM)))

    dot_ms = 1200.0 / c
    dash_ms = 3.0 * dot_ms
    intra_char_ms = dot_ms

    if eff >= c:
        inter_char_ms = 3.0 * dot_ms
        word_space_ms = 7.0 * dot_ms
    else:
        ta_ms = (60000.0 / eff) - (37200.0 / c)
        farnsworth_unit = ta_ms / 19.0
        inter_char_ms = 3.0 * farnsworth_unit
        word_space_ms = 7.0 * farnsworth_unit

    return TimingSpec(
        dot_ms=dot_ms,
        dash_ms=dash_ms,
        intra_char_ms=intra_char_ms,
        inter_char_ms=inter_char_ms,
        word_space_ms=word_space_ms,
        effective_wpm=eff,
    )


def _to_le_bytes(samples: array.array) -> bytes:
    """Convert a signed 16-bit ``array('h')`` into little-endian PCM bytes."""
    if sys.byteorder != "little":
        swapped = array.array("h", samples)
        swapped.byteswap()
        return swapped.tobytes()
    return samples.tobytes()


class MorseSynthesizer:
    """Fast PCM 16-bit mono CW audio generator with QRN and QSB simulation."""

    def __init__(self, config: CWConfig, *, seed: Optional[int] = None) -> None:
        self.cfg = config
        self.timing = compute_timing(config.wpm_char, config.wpm_farnsworth)
        self._rng = random.Random(seed)

        sr = config.sample_rate
        self._dot_samples = max(1, round((self.timing.dot_ms / 1000.0) * sr))
        self._dash_samples = max(1, round((self.timing.dash_ms / 1000.0) * sr))
        self._intra_samples = max(1, round((self.timing.intra_char_ms / 1000.0) * sr))
        self._inter_samples = max(1, round((self.timing.inter_char_ms / 1000.0) * sr))
        self._word_samples = max(1, round((self.timing.word_space_ms / 1000.0) * sr))

        vol_scale = config.volume / 100.0
        self._signal_amp = MAX_INT16 * _SIGNAL_HEADROOM * vol_scale
        self._noise_scale = (config.noise_level / 100.0) * _NOISE_HEADROOM * vol_scale

        # Precompute clean raised-cosine dot and dash waveforms once
        self._dot_wave: List[float] = self._build_tone_floats(self._dot_samples)
        self._dash_wave: List[float] = self._build_tone_floats(self._dash_samples)

        # Fast-path cached PCM buffers for clean synthesis (no QRN, no QSB)
        self._clean_fast_path = (config.noise_level == 0 or config.volume == 0) and not config.qsb_enabled
        if self._clean_fast_path:
            self._dot_bytes = self._floats_to_pcm_bytes(self._dot_wave)
            self._dash_bytes = self._floats_to_pcm_bytes(self._dash_wave)
            self._intra_bytes = b"\x00\x00" * self._intra_samples
            self._inter_bytes = b"\x00\x00" * self._inter_samples
            self._word_bytes = b"\x00\x00" * self._word_samples
        else:
            self._dot_bytes = b""
            self._dash_bytes = b""
            self._intra_bytes = b""
            self._inter_bytes = b""
            self._word_bytes = b""

        # Lazy noise pool (created only when QRN is active and volume > 0)
        self._noise_pool: Optional[array.array] = None
        self._noise_pool_bytes: bytes = b""
        self._noise_offset: int = 0

        # QSB phase increment per sample into the 4096-entry cosine table
        self._qsb_phase_step = _QSB_LUT_SIZE / (config.qsb_period_sec * sr)

    def _build_tone_floats(self, num_samples: int) -> List[float]:
        """Build a pre-scaled sine tone with a raised-cosine (cos^2) envelope."""
        if num_samples <= 0 or self._signal_amp <= 0.0:
            return [0.0] * max(0, num_samples)

        sr = self.cfg.sample_rate
        omega = 2.0 * math.pi * self.cfg.frequency / sr
        amp = self._signal_amp

        fade_samples = min(
            int((self.cfg.attack_decay_ms / 1000.0) * sr),
            num_samples // 2,
        )
        # Ensure at least 1 edge sample is zeroed when tone has >= 2 samples
        if fade_samples < 1 and num_samples >= 2:
            fade_samples = 1

        # Precompute attack/decay half-cosine ramp:
        # sin^2(pi/2 * i / N) == 0.5 * (1 - cos(pi * i / N))
        # At i == 0 this is exactly 0.0; at i == N it reaches 1.0 smoothly.
        ramp = [
            0.5 * (1.0 - math.cos(math.pi * i / fade_samples))
            for i in range(fade_samples)
        ]

        sin = math.sin
        samples = [0.0] * num_samples
        tail_start = num_samples - fade_samples

        for i in range(fade_samples):
            samples[i] = amp * ramp[i] * sin(omega * i)

        for i in range(fade_samples, tail_start):
            samples[i] = amp * sin(omega * i)

        last_idx = num_samples - 1
        for i in range(tail_start, num_samples):
            samples[i] = amp * ramp[last_idx - i] * sin(omega * i)

        return samples

    @staticmethod
    def _floats_to_pcm_bytes(wave_floats: List[float]) -> bytes:
        arr = array.array(
            "h",
            (
                MAX_INT16 if v >= MAX_INT16 else (MIN_INT16 if v <= MIN_INT16 else int(round(v)))
                for v in wave_floats
            ),
        )
        return _to_le_bytes(arr)

    def _ensure_noise_pool(self) -> None:
        """Build a 3-second pre-scaled white noise pool in memory using fast C bytes."""
        if self._noise_pool is not None:
            return
        pool_len = max(self.cfg.sample_rate * _NOISE_POOL_SECONDS, self._word_samples + 1024)
        raw = array.array("h")
        raw.frombytes(self._rng.randbytes(pool_len * 2))
        scale = self._noise_scale
        scaled = array.array("h", (int(x * scale) for x in raw))
        self._noise_pool = scaled
        self._noise_pool_bytes = _to_le_bytes(scaled)
        self._noise_offset = self._rng.randrange(0, pool_len)

    def _next_noise_slice(self, num_samples: int) -> array.array:
        """Return ``num_samples`` of white noise from the pool without audible looping."""
        self._ensure_noise_pool()
        assert self._noise_pool is not None
        pool = self._noise_pool
        pool_len = len(pool)

        if num_samples <= pool_len:
            start = self._noise_offset
            end = start + num_samples
            if end <= pool_len:
                out = pool[start:end]
            else:
                first = pool[start:]
                second = pool[: end - pool_len]
                out = array.array("h", first)
                out.extend(second)
            # Advance with an irregular stride so repeated slices never sound periodic
            self._noise_offset = (start + num_samples + self._rng.randrange(97, 997)) % pool_len
            return out

        out = array.array("h")
        remaining = num_samples
        while remaining > 0:
            take = min(remaining, pool_len)
            out.extend(self._next_noise_slice(take))
            remaining -= take
        return out

    def _generate_silence_bytes(self, num_samples: int) -> bytes:
        """Generate silence or pure QRN static of ``num_samples`` length."""
        if num_samples <= 0:
            return b""
        if self._noise_scale <= 0.0:
            return b"\x00\x00" * num_samples

        self._ensure_noise_pool()
        assert self._noise_pool is not None
        pool_len = len(self._noise_pool)
        pool_bytes = self._noise_pool_bytes

        chunks: List[bytes] = []
        remaining = num_samples
        while remaining > 0:
            start = self._noise_offset
            avail = pool_len - start
            take = min(remaining, avail)
            chunks.append(pool_bytes[start * 2 : (start + take) * 2])
            self._noise_offset = (start + take + self._rng.randrange(97, 997)) % pool_len
            remaining -= take
        return b"".join(chunks)

    def _render_tone(self, base_wave: List[float], sample_cursor: int) -> bytes:
        """Render one dot or dash applying active QSB and/or QRN."""
        num_samples = len(base_wave)
        has_qsb = self.cfg.qsb_enabled
        has_qrn = self._noise_scale > 0.0

        if not has_qsb and not has_qrn:
            return self._floats_to_pcm_bytes(base_wave)

        if has_qsb:
            lut = _QSB_LUT
            mask = _QSB_LUT_MASK
            step = self._qsb_phase_step
            phase0 = sample_cursor * step

            if has_qrn:
                noise = self._next_noise_slice(num_samples)
                arr = array.array(
                    "h",
                    (
                        MAX_INT16
                        if (val := int(round(s * lut[int(phase0 + i * step) & mask])) + n) >= MAX_INT16
                        else (MIN_INT16 if val <= MIN_INT16 else val)
                        for i, (s, n) in enumerate(zip(base_wave, noise))
                    ),
                )
                return _to_le_bytes(arr)

            arr = array.array(
                "h",
                (
                    MAX_INT16
                    if (val := int(round(s * lut[int(phase0 + i * step) & mask]))) >= MAX_INT16
                    else (MIN_INT16 if val <= MIN_INT16 else val)
                    for i, s in enumerate(base_wave)
                ),
            )
            return _to_le_bytes(arr)

        # QRN only (no QSB)
        noise = self._next_noise_slice(num_samples)
        arr = array.array(
            "h",
            (
                MAX_INT16
                if (val := int(round(s)) + n) >= MAX_INT16
                else (MIN_INT16 if val <= MIN_INT16 else val)
                for s, n in zip(base_wave, noise)
            ),
        )
        return _to_le_bytes(arr)

    def duration_ms(self, text: str) -> float:
        """Calculate the exact audio duration in milliseconds for ``text``."""
        words = tokenize(text)
        if not words:
            return 0.0

        t = self.timing
        total_ms = 0.0
        for w_idx, word in enumerate(words):
            for c_idx, code in enumerate(word):
                for s_idx, symbol in enumerate(code):
                    total_ms += t.dot_ms if symbol == "." else t.dash_ms
                    if s_idx < len(code) - 1:
                        total_ms += t.intra_char_ms
                if c_idx < len(word) - 1:
                    total_ms += t.inter_char_ms
            if w_idx < len(words) - 1:
                total_ms += t.word_space_ms
        return total_ms

    def iter_wave_chunks(
        self,
        text: str,
        *,
        cancel_event: Optional[threading.Event] = None,
        lead_in_ms: float = 0.0,
    ) -> Iterator[bytes]:
        """Yield PCM s16le mono audio chunks word-by-word with cancellation checks.

        Args:
            text: Plain text (or text with bracketed prosigns) to synthesize.
            cancel_event: Optional ``threading.Event`` checked frequently to
                abort generation early.
            lead_in_ms: Optional silence/QRN lead-in prepended before the first
                character (useful during interactive listening sessions).

        Yields:
            Little-endian signed 16-bit mono PCM byte chunks.
        """
        words = tokenize(text)
        if not words:
            return

        sample_cursor = 0

        if lead_in_ms > 0.0:
            if cancel_event is not None and cancel_event.is_set():
                return
            lead_samples = int((lead_in_ms / 1000.0) * self.cfg.sample_rate)
            if lead_samples > 0:
                yield self._generate_silence_bytes(lead_samples)
                sample_cursor += lead_samples

        fast = self._clean_fast_path
        dot_n = self._dot_samples
        dash_n = self._dash_samples
        intra_n = self._intra_samples
        inter_n = self._inter_samples
        word_n = self._word_samples

        num_words = len(words)
        for w_idx, word in enumerate(words):
            if cancel_event is not None and cancel_event.is_set():
                return

            word_parts: List[bytes] = []
            num_chars = len(word)
            for c_idx, code in enumerate(word):
                if cancel_event is not None and cancel_event.is_set():
                    return

                code_len = len(code)
                for s_idx, symbol in enumerate(code):
                    if symbol == ".":
                        if fast:
                            word_parts.append(self._dot_bytes)
                        else:
                            word_parts.append(self._render_tone(self._dot_wave, sample_cursor))
                        sample_cursor += dot_n
                    elif symbol == "-":
                        if fast:
                            word_parts.append(self._dash_bytes)
                        else:
                            word_parts.append(self._render_tone(self._dash_wave, sample_cursor))
                        sample_cursor += dash_n

                    if s_idx < code_len - 1:
                        word_parts.append(
                            self._intra_bytes if fast else self._generate_silence_bytes(intra_n)
                        )
                        sample_cursor += intra_n

                if c_idx < num_chars - 1:
                    word_parts.append(
                        self._inter_bytes if fast else self._generate_silence_bytes(inter_n)
                    )
                    sample_cursor += inter_n

            if w_idx < num_words - 1:
                word_parts.append(
                    self._word_bytes if fast else self._generate_silence_bytes(word_n)
                )
                sample_cursor += word_n

            yield b"".join(word_parts)

    def text_to_wave(
        self,
        text: str,
        *,
        cancel_event: Optional[threading.Event] = None,
        lead_in_ms: float = 0.0,
    ) -> bytes:
        """Convert ``text`` into a complete PCM s16le mono audio buffer.

        Returns empty ``bytes`` if ``text`` has no encodable symbols or if
        ``cancel_event`` is triggered before completion.
        """
        chunks: List[bytes] = []
        for chunk in self.iter_wave_chunks(text, cancel_event=cancel_event, lead_in_ms=lead_in_ms):
            chunks.append(chunk)
        if cancel_event is not None and cancel_event.is_set():
            return b""
        return b"".join(chunks)

    def render_wav_file(
        self,
        text: str,
        path: Union[str, Path],
        *,
        cancel_event: Optional[threading.Event] = None,
    ) -> int:
        """Stream synthesized CW audio directly to a 16-bit mono WAV file.

        Writes to a sibling temporary file and replaces the target atomically so
        partial or cancelled renders never leave corrupt WAV files behind.

        Args:
            text: Text to render.
            path: Destination ``.wav`` file path.
            cancel_event: Optional event allowing early cancellation.

        Returns:
            Total PCM payload bytes written, or ``0`` if cancelled or empty.
        """
        target = Path(path)
        if target.parent and not target.parent.exists():
            target.parent.mkdir(parents=True, exist_ok=True)

        if not tokenize(text):
            return 0

        fd, tmp_name = tempfile.mkstemp(
            dir=str(target.parent) if str(target.parent) else ".",
            prefix=".cwmaster_",
            suffix=".wav.tmp",
        )
        os.close(fd)
        total_bytes = 0
        cancelled = False

        try:
            with wave.open(tmp_name, "wb") as wav_file:
                wav_file.setnchannels(1)
                wav_file.setsampwidth(2)
                wav_file.setframerate(self.cfg.sample_rate)

                for chunk in self.iter_wave_chunks(text, cancel_event=cancel_event):
                    if cancel_event is not None and cancel_event.is_set():
                        cancelled = True
                        break
                    wav_file.writeframes(chunk)
                    total_bytes += len(chunk)

            if cancelled or (cancel_event is not None and cancel_event.is_set()):
                try:
                    os.remove(tmp_name)
                except OSError:
                    pass
                return 0

            os.replace(tmp_name, str(target))
            return total_bytes
        except Exception:
            try:
                os.remove(tmp_name)
            except OSError:
                pass
            raise
