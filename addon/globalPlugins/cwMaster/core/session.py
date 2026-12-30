"""CW training session logic: groups, receive evaluation, Koch, QSOs, presets, and stats.

All classes and functions are pure Python stdlib (no ``wx`` imports) and
persist user progress atomically under NVDA's ``configPath``.
"""

from __future__ import annotations

import datetime
import difflib
import os
import random
import string
import threading
from dataclasses import asdict, dataclass
from typing import Any, Dict, Final, List, Optional, Sequence, Tuple

from .config import (
    MAX_GROUP_COUNT,
    MAX_GROUP_SIZE,
    MAX_KOCH_LESSON,
    MIN_GROUP_COUNT,
    MIN_GROUP_SIZE,
    MIN_KOCH_LESSON,
    get_config_root,
    get_data_dir,
    load_json_safe,
    save_json_atomic,
)

# Classic G4FON / LCWO 40-lesson Koch sequence:
# Lesson 1 introduces 2 characters (K, M), and each subsequent lesson adds 1
# character through Lesson 40 (41 characters including '=' / <BT>).
KOCH_SEQUENCE: Final[Tuple[str, ...]] = (
    "K", "M", "R", "S", "U", "A", "P", "T", "L", "O",
    "W", "I", ".", "N", "J", "E", "F", "0", "Y", ",",
    "V", "G", "5", "/", "Q", "9", "Z", "H", "3", "8",
    "B", "?", "4", "2", "7", "C", "1", "D", "6", "X",
    "=",
)

KOCH_PASS_THRESHOLD: Final[float] = 90.0

CHARSET_CHOICES: Final[Tuple[str, ...]] = (
    "letters",
    "numbers",
    "alphanumeric",
    "punctuation",
    "koch",
)

_PUNCTUATION_TRAIN_CHARS: Final[str] = ".,?/=+-@"

_DX_CALLSIGNS: Final[Tuple[str, ...]] = (
    "W1AW",
    "G3PQA",
    "DL0DA",
    "JA1RL",
    "VK2WI",
    "F6KOP",
    "OH2BH",
    "K1TTT",
    "PY1AA",
    "LU4AA",
    "VE3EJ",
    "EA4URE",
)

_OPERATOR_NAMES: Final[Tuple[str, ...]] = (
    "ALEX",
    "CARLOS",
    "ELENA",
    "HANS",
    "KEN",
    "MARIA",
    "PAUL",
    "SAM",
    "TOM",
    "YUKI",
)

_QTH_NAMES: Final[Tuple[str, ...]] = (
    "BOSTON",
    "LONDON",
    "BERLIN",
    "TOKYO",
    "SYDNEY",
    "PARIS",
    "RIO",
    "MADRID",
    "TORONTO",
    "OSLO",
)

_RIG_NAMES: Final[Tuple[str, ...]] = (
    "IC7300",
    "FT891",
    "TS590",
    "KX3",
    "K4",
    "QRP 5W",
)

_RST_REPORTS: Final[Tuple[str, ...]] = ("599", "589", "579", "559", "599")

MAX_HISTORY_RECORDS: Final[int] = 500


def koch_chars_for_lesson(lesson: int) -> Tuple[str, ...]:
    """Return the active tuple of characters for Koch ``lesson`` (1..40).

    Lesson 1 contains 2 characters (``K``, ``M``); each additional lesson adds
    one new character up to Lesson 40.
    """
    clamped = max(MIN_KOCH_LESSON, min(MAX_KOCH_LESSON, int(lesson)))
    return KOCH_SEQUENCE[: clamped + 1]


def generate_groups(
    group_count: int = 20,
    group_size: int = 5,
    charset: str = "letters",
    *,
    koch_lesson: int = 1,
    custom_chars: Optional[Sequence[str]] = None,
    rng: Optional[random.Random] = None,
) -> str:
    """Generate random Morse practice groups.

    Args:
        group_count: Number of groups to generate (clamped to 1..100).
        group_size: Characters per group (clamped to 1..8).
        charset: One of ``"letters"``, ``"numbers"``, ``"alphanumeric"``,
            ``"punctuation"``, or ``"koch"``.
        koch_lesson: Active Koch lesson (1..40) used when ``charset == "koch"``.
        custom_chars: Optional explicit sequence of characters overriding
            ``charset``.
        rng: Optional ``random.Random`` instance for deterministic testing.

    Returns:
        Space-separated random character groups.
    """
    count = max(MIN_GROUP_COUNT, min(MAX_GROUP_COUNT, int(group_count)))
    size = max(MIN_GROUP_SIZE, min(MAX_GROUP_SIZE, int(group_size)))
    rand = rng if rng is not None else random.Random()

    if custom_chars:
        pool: Sequence[str] = [str(c).upper() for c in custom_chars if str(c).strip()]
    else:
        key = str(charset or "letters").strip().lower()
        if key == "numbers":
            pool = string.digits
        elif key == "alphanumeric":
            pool = string.ascii_uppercase + string.digits
        elif key == "punctuation":
            pool = string.ascii_uppercase + string.digits + _PUNCTUATION_TRAIN_CHARS
        elif key == "koch":
            pool = koch_chars_for_lesson(koch_lesson)
        else:
            pool = string.ascii_uppercase

    if not pool:
        pool = string.ascii_uppercase

    groups = ["".join(rand.choices(pool, k=size)) for _ in range(count)]
    return " ".join(groups)


@dataclass(frozen=True, slots=True)
class CopyEvaluation:
    """Character-level accuracy report for Receive and Koch training modes."""

    correct: int
    total: int
    accuracy_pct: float
    expected_clean: str
    received_clean: str
    passed_koch: bool


def _normalize_for_copy(text: str) -> str:
    """Normalize text for CW copy scoring (uppercase, collapse/remove whitespace)."""
    return "".join(ch for ch in text.upper() if not ch.isspace())


def evaluate_copy(expected: str, received: str) -> CopyEvaluation:
    """Compare user-copied text against transmitted text character by character.

    Uses sequence alignment (``difflib.SequenceMatcher``) over non-whitespace
    uppercase characters so a single missed character does not unfairly shift
    and penalize all subsequent characters, while penalizing extra inserted
    characters via ``total = max(len(expected), len(received))``.

    Args:
        expected: The transmitted CW text.
        received: The text typed by the operator.

    Returns:
        A ``CopyEvaluation`` summary including accuracy percentage and whether
        the 90% Koch advancement threshold was reached.
    """
    exp = _normalize_for_copy(expected)
    got = _normalize_for_copy(received)

    if not exp:
        return CopyEvaluation(
            correct=0,
            total=len(got),
            accuracy_pct=0.0,
            expected_clean=exp,
            received_clean=got,
            passed_koch=False,
        )

    matcher = difflib.SequenceMatcher(None, exp, got, autojunk=False)
    matched = sum(block.size for block in matcher.get_matching_blocks())
    total = max(len(exp), len(got))
    accuracy = round((matched / total) * 100.0, 1) if total > 0 else 0.0

    return CopyEvaluation(
        correct=matched,
        total=total,
        accuracy_pct=accuracy,
        expected_clean=exp,
        received_clean=got,
        passed_koch=accuracy >= KOCH_PASS_THRESHOLD,
    )


@dataclass(frozen=True, slots=True)
class KochAttemptResult:
    """Outcome of a single Koch lesson evaluation."""

    lesson: int
    evaluation: CopyEvaluation
    passed: bool
    best_score: float
    can_advance: bool
    next_lesson: int


class KochManager:
    """Manages Koch method lesson progression and best-score persistence."""

    def __init__(self, base_config_path: Optional[str] = None) -> None:
        self._lock = threading.RLock()
        self.data_dir = get_data_dir(base_config_path)
        self.progress_path = os.path.join(self.data_dir, "koch_progress.json")
        self.current_lesson: int = MIN_KOCH_LESSON
        self.best_scores: Dict[int, float] = {}
        self.reload()

    def reload(self) -> None:
        """Load persisted Koch lesson state from disk."""
        with self._lock:
            data = load_json_safe(
                self.progress_path,
                {"current_lesson": MIN_KOCH_LESSON, "best_scores": {}},
            )
            try:
                lesson = int(data.get("current_lesson", MIN_KOCH_LESSON))
            except (TypeError, ValueError):
                lesson = MIN_KOCH_LESSON
            self.current_lesson = max(MIN_KOCH_LESSON, min(MAX_KOCH_LESSON, lesson))

            scores: Dict[int, float] = {}
            raw_scores = data.get("best_scores")
            if isinstance(raw_scores, dict):
                for k, v in raw_scores.items():
                    try:
                        l_idx = int(k)
                        score = max(0.0, min(100.0, float(v)))
                        if MIN_KOCH_LESSON <= l_idx <= MAX_KOCH_LESSON:
                            scores[l_idx] = round(score, 1)
                    except (TypeError, ValueError):
                        continue
            self.best_scores = scores

    def save(self) -> bool:
        """Persist current Koch lesson and best scores atomically."""
        with self._lock:
            payload = {
                "current_lesson": self.current_lesson,
                "best_scores": {str(k): v for k, v in sorted(self.best_scores.items())},
            }
            return save_json_atomic(self.progress_path, payload)

    def chars_for_lesson(self, lesson: Optional[int] = None) -> Tuple[str, ...]:
        """Return characters for ``lesson`` (defaults to ``self.current_lesson``)."""
        target = self.current_lesson if lesson is None else lesson
        return koch_chars_for_lesson(target)

    def format_lesson_chars(self, lesson: Optional[int] = None) -> str:
        """Return space-separated characters for announcing a Koch lesson."""
        return " ".join(self.chars_for_lesson(lesson))

    def set_lesson(self, lesson: int) -> int:
        """Set and persist the active Koch lesson (clamped to 1..40)."""
        with self._lock:
            self.current_lesson = max(MIN_KOCH_LESSON, min(MAX_KOCH_LESSON, int(lesson)))
        self.save()
        return self.current_lesson

    def advance_lesson(self) -> Tuple[int, bool]:
        """Advance to the next Koch lesson if not already at Lesson 40.

        Returns:
            Tuple ``(new_lesson, advanced)`` where ``advanced`` is ``False`` if
            already on the final lesson.
        """
        with self._lock:
            if self.current_lesson >= MAX_KOCH_LESSON:
                return self.current_lesson, False
            self.current_lesson += 1
            new_lesson = self.current_lesson
        self.save()
        return new_lesson, True

    def get_best_score(self, lesson: Optional[int] = None) -> float:
        target = self.current_lesson if lesson is None else int(lesson)
        with self._lock:
            return self.best_scores.get(target, 0.0)

    def generate_lesson_text(
        self,
        lesson: Optional[int] = None,
        *,
        group_count: int = 10,
        group_size: int = 5,
        rng: Optional[random.Random] = None,
    ) -> str:
        """Generate practice groups drawn exclusively from the given Koch lesson."""
        target = self.current_lesson if lesson is None else lesson
        return generate_groups(
            group_count=group_count,
            group_size=group_size,
            charset="koch",
            koch_lesson=target,
            rng=rng,
        )

    def evaluate_attempt(
        self,
        expected: str,
        received: str,
        *,
        lesson: Optional[int] = None,
        auto_advance: bool = False,
    ) -> KochAttemptResult:
        """Score a Koch lesson copy attempt, update best score, and optionally advance."""
        with self._lock:
            target = (
                self.current_lesson
                if lesson is None
                else max(MIN_KOCH_LESSON, min(MAX_KOCH_LESSON, int(lesson)))
            )
            evaluation = evaluate_copy(expected, received)
            prev_best = self.best_scores.get(target, 0.0)
            best = max(prev_best, evaluation.accuracy_pct)
            self.best_scores[target] = round(best, 1)

            passed = evaluation.passed_koch
            can_advance = passed and target < MAX_KOCH_LESSON
            next_lesson = target + 1 if can_advance else target

            if auto_advance and can_advance and target == self.current_lesson:
                self.current_lesson = next_lesson

        self.save()
        return KochAttemptResult(
            lesson=target,
            evaluation=evaluation,
            passed=passed,
            best_score=best,
            can_advance=can_advance,
            next_lesson=next_lesson,
        )


@dataclass(frozen=True, slots=True)
class QSOResult:
    """Generated amateur radio CW QSO simulation text and metadata."""

    text: str
    dx_callsign: str
    user_callsign: str
    is_contest: bool
    serial_used: Optional[int]
    next_serial: int


def generate_qso(
    user_callsign: str = "",
    *,
    include_serial: bool = False,
    serial_number: int = 1,
    rng: Optional[random.Random] = None,
) -> QSOResult:
    """Generate a realistic amateur radio CW QSO or contest exchange.

    Args:
        user_callsign: User's station callsign. If empty, a neutral placeholder
            (``TEST``) is used without hardcoding any personal callsign.
        include_serial: When ``True``, produces a CW contest exchange with a
            zero-padded sequential serial number (e.g. ``599 001``).
        serial_number: Current sequential contest serial number (>= 1).
        rng: Optional ``random.Random`` instance for deterministic testing.

    Returns:
        A ``QSOResult`` containing the generated QSO text and next serial.
    """
    rand = rng if rng is not None else random.Random()
    cleaned_user = "".join(
        ch for ch in (user_callsign or "").strip().upper() if ch.isalnum() or ch in "/-"
    )[:16]
    my_call = cleaned_user or "TEST"

    candidates = [cs for cs in _DX_CALLSIGNS if cs != my_call]
    dx_call = rand.choice(candidates)
    serial = max(1, int(serial_number))

    if include_serial:
        ser_str = f"{serial:03d}"
        dx_ser_str = f"{rand.randint(1, 450):03d}"
        templates = (
            f"CQ TEST DE {dx_call} {dx_call} TEST",
            f"{my_call} DE {dx_call} 599 {ser_str} {ser_str} BK",
            f"CQ TEST {dx_call} {my_call} DE {dx_call} TU 599 {ser_str} K",
            f"{my_call} DE {dx_call} R 599 {dx_ser_str} UR 599 {ser_str} TU {dx_call} TEST",
        )
        text = rand.choice(templates)
        return QSOResult(
            text=text,
            dx_callsign=dx_call,
            user_callsign=my_call,
            is_contest=True,
            serial_used=serial,
            next_serial=serial + 1,
        )

    rst = rand.choice(_RST_REPORTS)
    name = rand.choice(_OPERATOR_NAMES)
    qth = rand.choice(_QTH_NAMES)
    rig = rand.choice(_RIG_NAMES)

    templates = (
        f"CQ CQ CQ DE {dx_call} {dx_call} K",
        f"{my_call} DE {dx_call} GM OM UR RST {rst} {rst} NAME {name} QTH {qth} HW? {my_call} DE {dx_call} <KN>",
        f"{my_call} DE {dx_call} R R FB {name} RIG {rig} ANT DIPOLE <BT> 73 GL <SK>",
        f"CQ DX CQ DX DE {dx_call} {dx_call} PSE K",
        f"{my_call} DE {dx_call} TNX FER CALL UR RST {rst} QTH {qth} <AR> {my_call} DE {dx_call} <KN>",
    )
    text = rand.choice(templates)
    return QSOResult(
        text=text,
        dx_callsign=dx_call,
        user_callsign=my_call,
        is_contest=False,
        serial_used=None,
        next_serial=serial,
    )


class PresetManager:
    """Manages saved CW text presets in ``<configPath>/cwMaster_presets.json``."""

    def __init__(self, base_config_path: Optional[str] = None) -> None:
        self._lock = threading.RLock()
        root = get_config_root(base_config_path)
        self.presets_path = os.path.join(root, "cwMaster_presets.json")

    def load_presets(self) -> Dict[str, str]:
        """Return all saved ``name -> text`` presets (filtering metadata keys)."""
        with self._lock:
            raw = load_json_safe(self.presets_path, {})
            result: Dict[str, str] = {}
            for key, val in raw.items():
                if key == "schemaVersion":
                    continue
                if isinstance(key, str) and isinstance(val, str):
                    result[key] = val
            return result

    def save_preset(self, name: str, text: str) -> bool:
        """Save or overwrite a named preset atomically."""
        cleaned_name = (name or "").strip()
        if not cleaned_name:
            return False
        with self._lock:
            presets = self.load_presets()
            presets[cleaned_name] = text
            return save_json_atomic(self.presets_path, presets)

    def delete_preset(self, name: str) -> bool:
        """Delete a named preset if it exists."""
        with self._lock:
            presets = self.load_presets()
            if name not in presets:
                return False
            del presets[name]
            return save_json_atomic(self.presets_path, presets)


@dataclass(frozen=True, slots=True)
class SessionRecord:
    """Single logged training session entry."""

    timestamp: str
    mode: str
    wpm_char: int
    wpm_farnsworth: int
    accuracy_pct: Optional[float]
    correct_chars: int
    total_chars: int
    duration_sec: float
    lesson: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, raw: Dict[str, Any]) -> Optional["SessionRecord"]:
        try:
            acc_raw = raw.get("accuracy_pct")
            acc = None if acc_raw is None else round(float(acc_raw), 1)
            lesson_raw = raw.get("lesson")
            lesson = None if lesson_raw is None else int(lesson_raw)
            return cls(
                timestamp=str(raw.get("timestamp", "")),
                mode=str(raw.get("mode", "transmit")),
                wpm_char=int(raw.get("wpm_char", 20)),
                wpm_farnsworth=int(raw.get("wpm_farnsworth", 12)),
                accuracy_pct=acc,
                correct_chars=int(raw.get("correct_chars", 0)),
                total_chars=int(raw.get("total_chars", 0)),
                duration_sec=round(max(0.0, float(raw.get("duration_sec", 0.0))), 2),
                lesson=lesson,
            )
        except (TypeError, ValueError):
            return None


class StatsManager:
    """Persists training session history and summary metrics in JSON."""

    def __init__(self, base_config_path: Optional[str] = None) -> None:
        self._lock = threading.RLock()
        self.data_dir = get_data_dir(base_config_path)
        self.stats_path = os.path.join(self.data_dir, "stats.json")
        self._records: List[SessionRecord] = []
        self.reload()

    def reload(self) -> None:
        with self._lock:
            data = load_json_safe(self.stats_path, {"sessions": []})
            raw_list = data.get("sessions")
            parsed: List[SessionRecord] = []
            if isinstance(raw_list, list):
                for item in raw_list:
                    if isinstance(item, dict):
                        rec = SessionRecord.from_dict(item)
                        if rec is not None:
                            parsed.append(rec)
            self._records = parsed[-MAX_HISTORY_RECORDS:]

    def record_session(
        self,
        *,
        mode: str,
        wpm_char: int,
        wpm_farnsworth: int,
        duration_sec: float,
        accuracy_pct: Optional[float] = None,
        correct_chars: int = 0,
        total_chars: int = 0,
        lesson: Optional[int] = None,
        timestamp: Optional[str] = None,
    ) -> SessionRecord:
        """Append a new session entry and save atomically."""
        ts = timestamp or datetime.datetime.now(datetime.timezone.utc).strftime(
            "%Y-%m-%d %H:%M UTC"
        )
        rec = SessionRecord(
            timestamp=ts,
            mode=str(mode),
            wpm_char=int(wpm_char),
            wpm_farnsworth=int(wpm_farnsworth),
            accuracy_pct=None if accuracy_pct is None else round(float(accuracy_pct), 1),
            correct_chars=int(correct_chars),
            total_chars=int(total_chars),
            duration_sec=round(max(0.0, float(duration_sec)), 2),
            lesson=lesson,
        )
        with self._lock:
            self._records.append(rec)
            if len(self._records) > MAX_HISTORY_RECORDS:
                self._records = self._records[-MAX_HISTORY_RECORDS:]
            save_json_atomic(
                self.stats_path,
                {"sessions": [r.to_dict() for r in self._records]},
            )
        return rec

    def get_recent(self, limit: int = 10) -> List[SessionRecord]:
        """Return up to ``limit`` most recent sessions (newest first)."""
        with self._lock:
            if limit <= 0:
                return []
            return list(reversed(self._records[-limit:]))

    def get_summary(self) -> Dict[str, Any]:
        """Return aggregate statistics across all recorded sessions."""
        with self._lock:
            total = len(self._records)
            if total == 0:
                return {
                    "total_sessions": 0,
                    "avg_accuracy_pct": 0.0,
                    "total_duration_sec": 0.0,
                    "best_wpm": 0,
                }
            scored = [r.accuracy_pct for r in self._records if r.accuracy_pct is not None]
            avg_acc = round(sum(scored) / len(scored), 1) if scored else 0.0
            total_dur = round(sum(r.duration_sec for r in self._records), 1)
            best_wpm = max(r.wpm_char for r in self._records)
            return {
                "total_sessions": total,
                "avg_accuracy_pct": avg_acc,
                "total_duration_sec": total_dur,
                "best_wpm": best_wpm,
            }

    def clear(self) -> bool:
        """Clear all recorded session history."""
        with self._lock:
            self._records.clear()
            return save_json_atomic(self.stats_path, {"sessions": []})
