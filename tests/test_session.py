"""Unit tests for training sessions: random groups, Receive scoring, Koch, QSO, presets, stats."""

from __future__ import annotations

import random
import string
from pathlib import Path

import pytest

from globalPlugins.cwMaster.core.morse import MORSE_CODE
from globalPlugins.cwMaster.core.session import (
    KOCH_PASS_THRESHOLD,
    KOCH_SEQUENCE,
    MAX_KOCH_LESSON,
    MIN_KOCH_LESSON,
    KochManager,
    PresetManager,
    StatsManager,
    evaluate_copy,
    generate_groups,
    generate_qso,
    koch_chars_for_lesson,
)


class TestGroupGenerator:
    """Verify parametrizable random group generation and charset selection."""

    def test_default_generates_20_groups_of_5_letters(self):
        text = generate_groups(rng=random.Random(1))
        groups = text.split(" ")
        assert len(groups) == 20
        assert all(len(g) == 5 for g in groups)
        assert all(ch in string.ascii_uppercase for g in groups for ch in g)

    def test_custom_count_size_and_clamping(self):
        text = generate_groups(group_count=12, group_size=3, charset="numbers", rng=random.Random(2))
        groups = text.split(" ")
        assert len(groups) == 12
        assert all(len(g) == 3 and g.isdigit() for g in groups)

        # Clamped bounds: count in [1..100], size in [1..8]
        clamped_hi = generate_groups(group_count=500, group_size=20, rng=random.Random(3)).split(" ")
        assert len(clamped_hi) == 100
        assert all(len(g) == 8 for g in clamped_hi)

        clamped_lo = generate_groups(group_count=0, group_size=0, rng=random.Random(4)).split(" ")
        assert len(clamped_lo) == 1
        assert len(clamped_lo[0]) == 1

    def test_alphanumeric_punctuation_and_koch_charsets(self):
        alpha = generate_groups(30, 5, "alphanumeric", rng=random.Random(5)).replace(" ", "")
        assert set(alpha).issubset(set(string.ascii_uppercase + string.digits))
        assert any(c.isdigit() for c in alpha) and any(c.isalpha() for c in alpha)

        punct = generate_groups(40, 5, "punctuation", rng=random.Random(6)).replace(" ", "")
        assert any(c in ".,?/=+-@" for c in punct)

        koch_l1 = generate_groups(20, 5, "koch", koch_lesson=1, rng=random.Random(7)).replace(" ", "")
        assert set(koch_l1).issubset({"K", "M"})


class TestReceiveEvaluation:
    """Verify Receive mode character comparison and accuracy calculation."""

    def test_exact_match_and_whitespace_case_insensitivity(self):
        ev = evaluate_copy("PARIS LONDON", "paris  london")
        assert ev.correct == 11
        assert ev.total == 11
        assert ev.accuracy_pct == 100.0
        assert ev.passed_koch is True

    def test_90_percent_accuracy_18_of_20(self):
        expected = "ABCDE FGHIJ KLMNO PQRST"
        received = "ABCDE FGHIJ KLMNO PQRXX"
        ev = evaluate_copy(expected, received)
        assert ev.correct == 18
        assert ev.total == 20
        assert ev.accuracy_pct == 90.0
        assert ev.passed_koch is True

    def test_single_omitted_char_preserves_alignment(self):
        # Missing 'R' in PARIS should score 10/11 (90.9%), not catastrophically drop
        ev = evaluate_copy("PARIS LONDON", "PAIS LONDON")
        assert ev.correct == 10
        assert ev.total == 11
        assert ev.accuracy_pct == pytest.approx(90.9, abs=0.1)

    def test_extra_inserted_characters_penalize_score(self):
        ev = evaluate_copy("ABCDE", "ABCDEZZZZZ")
        assert ev.correct == 5
        assert ev.total == 10
        assert ev.accuracy_pct == 50.0
        assert ev.passed_koch is False

    def test_empty_input_handling(self):
        assert evaluate_copy("ABCDE", "").accuracy_pct == 0.0
        assert evaluate_copy("", "ABC").accuracy_pct == 0.0


class TestKochMethod:
    """Verify 40-lesson Koch sequence, 90% advancement threshold, and JSON persistence."""

    def test_koch_sequence_integrity(self):
        assert len(KOCH_SEQUENCE) == MAX_KOCH_LESSON + 1
        assert len(set(KOCH_SEQUENCE)) == len(KOCH_SEQUENCE)
        for ch in KOCH_SEQUENCE:
            assert ch in MORSE_CODE, f"Koch character {ch!r} missing from MORSE_CODE"

        assert koch_chars_for_lesson(1) == ("K", "M")
        assert koch_chars_for_lesson(2) == ("K", "M", "R")
        assert koch_chars_for_lesson(4) == ("K", "M", "R", "S", "U")
        assert len(koch_chars_for_lesson(40)) == 41

    def test_koch_evaluation_threshold_and_advancement(self, isolated_nvda_env: Path):
        km = KochManager(str(isolated_nvda_env))
        assert km.current_lesson == MIN_KOCH_LESSON

        # Below 90%: fails, does not advance
        text = "KMKMK MKMKM KMKMK MKMKM"  # 20 chars
        bad_attempt = km.evaluate_attempt(text, "KMKMK MKMKM KMKMK XXXXX", auto_advance=True)
        assert bad_attempt.passed is False
        assert bad_attempt.can_advance is False
        assert km.current_lesson == 1
        assert km.get_best_score(1) == pytest.approx(75.0, abs=0.1)

        # Exactly 90% (18/20): passes and advances when auto_advance=True
        good_attempt = km.evaluate_attempt(text, "KMKMK MKMKM KMKMK MKMXX", auto_advance=True)
        assert good_attempt.passed is True
        assert good_attempt.evaluation.accuracy_pct >= KOCH_PASS_THRESHOLD
        assert good_attempt.can_advance is True
        assert good_attempt.next_lesson == 2
        assert km.current_lesson == 2
        assert km.get_best_score(1) == 90.0

        # Reload from disk confirms persistence
        km2 = KochManager(str(isolated_nvda_env))
        assert km2.current_lesson == 2
        assert km2.get_best_score(1) == 90.0

    def test_koch_final_lesson_does_not_overflow(self, isolated_nvda_env: Path):
        km = KochManager(str(isolated_nvda_env))
        km.set_lesson(MAX_KOCH_LESSON)
        new_lesson, advanced = km.advance_lesson()
        assert new_lesson == MAX_KOCH_LESSON
        assert advanced is False

        attempt = km.evaluate_attempt("K M R S U", "K M R S U", auto_advance=True)
        assert attempt.passed is True
        assert attempt.can_advance is False
        assert km.current_lesson == MAX_KOCH_LESSON


class TestQsoPresetsAndStats:
    """Verify QSO/contest generation, removable presets, and statistics persistence."""

    def test_qso_uses_empty_default_placeholder_and_never_hardcodes_personal_call(self):
        rng = random.Random(42)
        for _ in range(30):
            res = generate_qso("", include_serial=False, rng=rng)
            assert "PY1MEL" not in res.text
            assert res.user_callsign == "TEST"
            assert res.is_contest is False
            assert len(res.text) > 10

    def test_qso_uses_configured_callsign_and_contest_serials(self):
        rng = random.Random(99)
        seen_with_user = False
        for _ in range(25):
            res = generate_qso("N0CALL", include_serial=False, rng=rng)
            if "N0CALL" in res.text:
                seen_with_user = True
        assert seen_with_user is True

        # Contest serials increment sequentially with 3-digit zero-padding
        r1 = generate_qso("N0CALL", include_serial=True, serial_number=1, rng=random.Random(10))
        assert r1.is_contest is True
        assert r1.serial_used == 1
        assert r1.next_serial == 2

        # Verify at least one contest exchange contains "599" and "007"
        found_serial = False
        for seed in range(20):
            r = generate_qso("N0CALL", include_serial=True, serial_number=7, rng=random.Random(seed))
            if "599" in r.text and "007" in r.text:
                found_serial = True
                break
        assert found_serial is True

    def test_preset_manager_save_load_delete_and_disk_guard(self, isolated_nvda_env: Path):
        import NVDAState

        pm = PresetManager(str(isolated_nvda_env))
        assert pm.presets_path.endswith("cwMaster_presets.json")
        assert pm.load_presets() == {}

        assert pm.save_preset("Daily Warmup", "CQ CQ DE W1AW K") is True
        assert pm.save_preset("Numbers", "599 001 73") is True
        assert pm.save_preset("   ", "ignored") is False

        loaded = pm.load_presets()
        assert loaded == {"Daily Warmup": "CQ CQ DE W1AW K", "Numbers": "599 001 73"}

        # Delete removes the entry cleanly
        assert pm.delete_preset("Daily Warmup") is True
        assert pm.delete_preset("Missing") is False
        assert pm.load_presets() == {"Numbers": "599 001 73"}

        # Respects shouldWriteToDisk() == False
        NVDAState._allow_disk = False
        assert pm.save_preset("Blocked", "TEST") is False
        NVDAState._allow_disk = True
        assert "Blocked" not in pm.load_presets()

    def test_stats_manager_records_recent_10_summary_and_clear(self, isolated_nvda_env: Path):
        sm = StatsManager(str(isolated_nvda_env))
        assert sm.get_recent(10) == []

        for idx in range(15):
            sm.record_session(
                mode="koch" if idx % 2 == 0 else "receive",
                wpm_char=18 + (idx % 5),
                wpm_farnsworth=12,
                duration_sec=10.0,
                accuracy_pct=80.0 + idx,
                correct_chars=18,
                total_chars=20,
                lesson=(idx % 5) + 1 if idx % 2 == 0 else None,
            )

        recent = sm.get_recent(10)
        assert len(recent) == 10
        # Newest first
        assert recent[0].accuracy_pct == 94.0
        assert recent[-1].accuracy_pct == 85.0

        summary = sm.get_summary()
        assert summary["total_sessions"] == 15
        assert summary["best_wpm"] == 22
        assert summary["total_duration_sec"] == 150.0

        # Reload from disk
        sm2 = StatsManager(str(isolated_nvda_env))
        assert len(sm2.get_recent(10)) == 10

        # Clear history
        assert sm2.clear() is True
        assert sm2.get_recent(10) == []
        assert sm2.get_summary()["total_sessions"] == 0
