"""Core pure-Python modules for the CW Master Pro NVDA add-on.

All modules inside ``core`` avoid ``wx`` imports so they remain fast,
deterministic, and directly testable outside NVDA.
"""

from __future__ import annotations

from .config import APP_NAME, CONFIG_DEFAULTS, CONFIG_SECTION, CONFIG_SPEC, AppConfig, ConfigManager
from .morse import (
    ACCENTED_MORSE,
    DIGITS_MORSE,
    LETTERS_MORSE,
    MORSE_CODE,
    PROSIGNS,
    PUNCTUATION_MORSE,
    decode,
    encode,
    tokenize,
)
from .session import (
    CHARSET_CHOICES,
    KOCH_PASS_THRESHOLD,
    KOCH_SEQUENCE,
    MAX_KOCH_LESSON,
    MIN_KOCH_LESSON,
    CopyEvaluation,
    KochAttemptResult,
    KochManager,
    PresetManager,
    QSOResult,
    SessionRecord,
    StatsManager,
    evaluate_copy,
    generate_groups,
    generate_qso,
)
from .synth import (
    CWConfig,
    DEFAULT_ATTACK_DECAY_MS,
    DEFAULT_SAMPLE_RATE,
    MorseSynthesizer,
    TimingSpec,
    compute_timing,
)

__all__ = [
    "ACCENTED_MORSE",
    "APP_NAME",
    "AppConfig",
    "CHARSET_CHOICES",
    "CONFIG_DEFAULTS",
    "CONFIG_SECTION",
    "CONFIG_SPEC",
    "CWConfig",
    "ConfigManager",
    "CopyEvaluation",
    "DEFAULT_ATTACK_DECAY_MS",
    "DEFAULT_SAMPLE_RATE",
    "DIGITS_MORSE",
    "KOCH_PASS_THRESHOLD",
    "KOCH_SEQUENCE",
    "KochAttemptResult",
    "KochManager",
    "LETTERS_MORSE",
    "MAX_KOCH_LESSON",
    "MIN_KOCH_LESSON",
    "MORSE_CODE",
    "MorseSynthesizer",
    "PROSIGNS",
    "PUNCTUATION_MORSE",
    "PresetManager",
    "QSOResult",
    "SessionRecord",
    "StatsManager",
    "TimingSpec",
    "compute_timing",
    "decode",
    "encode",
    "evaluate_copy",
    "generate_groups",
    "generate_qso",
    "tokenize",
]
