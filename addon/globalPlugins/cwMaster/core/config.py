"""Persistent configuration management for CW Master Pro.

Stores scalar user preferences in NVDA's ``config.conf["cwmaster"]`` section
(using ``config.conf.spec`` on NVDA 2026.1/2026.2 and guarded
``config.configSections`` compatibility on NVDA 2026.3+), with an atomic JSON
fallback file under ``<configPath>/cwmaster/config.json``.

All disk writes respect ``NVDAState.shouldWriteToDisk()`` when running under
NVDA, and all imports of NVDA modules are optional so ``core.config`` remains
100% testable with pure stdlib outside NVDA.
"""

from __future__ import annotations

import json
import logging
import os
import tempfile
import threading
from dataclasses import asdict, dataclass
from typing import Any, Callable, Dict, Final, List, Optional, Tuple

from .synth import (
    CWConfig,
    MAX_FREQ_HZ,
    MAX_NOISE,
    MAX_QSB_PERIOD_SEC,
    MAX_VOLUME,
    MAX_WPM,
    MIN_FREQ_HZ,
    MIN_NOISE,
    MIN_QSB_PERIOD_SEC,
    MIN_VOLUME,
    MIN_WPM,
)

APP_NAME: Final[str] = "cwmaster"
CONFIG_SECTION: Final[str] = "cwmaster"
SCHEMA_VERSION: Final[int] = 1

MIN_GROUP_SIZE: Final[int] = 1
MAX_GROUP_SIZE: Final[int] = 8
MIN_GROUP_COUNT: Final[int] = 1
MAX_GROUP_COUNT: Final[int] = 100
MIN_CONTEST_SERIAL: Final[int] = 1
MAX_CONTEST_SERIAL: Final[int] = 99999
MIN_KOCH_LESSON: Final[int] = 1
MAX_KOCH_LESSON: Final[int] = 40

VALID_MODES: Final[Tuple[str, ...]] = ("transmit", "receive", "koch")
VALID_CHARSETS: Final[Tuple[str, ...]] = (
    "letters",
    "numbers",
    "alphanumeric",
    "punctuation",
    "koch",
)

MAX_JSON_BYTES: Final[int] = 2 * 1024 * 1024  # 2 MiB ceiling

# Kept identical to addon/installTasks.py CONFIG_SPEC
CONFIG_SPEC: Final[Dict[str, str]] = {
    "wpm_char": f"integer(default=20, min={MIN_WPM}, max={MAX_WPM})",
    "wpm_farnsworth": f"integer(default=12, min={MIN_WPM}, max={MAX_WPM})",
    "frequency": f"integer(default=700, min={MIN_FREQ_HZ}, max={MAX_FREQ_HZ})",
    "noise_level": f"integer(default=0, min={MIN_NOISE}, max={MAX_NOISE})",
    "qsb_enabled": "boolean(default=False)",
    "qsb_period_sec": f"float(default=6.0, min={MIN_QSB_PERIOD_SEC}, max={MAX_QSB_PERIOD_SEC})",
    "volume": f"integer(default=80, min={MIN_VOLUME}, max={MAX_VOLUME})",
    "mode": 'string(default="transmit")',
    "group_size": f"integer(default=5, min={MIN_GROUP_SIZE}, max={MAX_GROUP_SIZE})",
    "group_count": f"integer(default=20, min={MIN_GROUP_COUNT}, max={MAX_GROUP_COUNT})",
    "charset": 'string(default="letters")',
    "callsign": 'string(default="")',
    "contest_serial": f"integer(default=1, min={MIN_CONTEST_SERIAL}, max={MAX_CONTEST_SERIAL})",
    "include_contest_serial": "boolean(default=False)",
    "mask_receive_text": "boolean(default=False)",
    "koch_lesson": f"integer(default=1, min={MIN_KOCH_LESSON}, max={MAX_KOCH_LESSON})",
}

CONFIG_DEFAULTS: Final[Dict[str, Any]] = {
    "wpm_char": 20,
    "wpm_farnsworth": 12,
    "frequency": 700,
    "noise_level": 0,
    "qsb_enabled": False,
    "qsb_period_sec": 6.0,
    "volume": 80,
    "mode": "transmit",
    "group_size": 5,
    "group_count": 20,
    "charset": "letters",
    "callsign": "",
    "contest_serial": 1,
    "include_contest_serial": False,
    "mask_receive_text": False,
    "koch_lesson": 1,
}


def _get_logger() -> Any:
    try:
        from logHandler import log

        return log
    except Exception:
        return logging.getLogger("cwMaster")


def can_write_to_disk() -> bool:
    """Return ``True`` when disk persistence is allowed by NVDA (or outside NVDA)."""
    try:
        from NVDAState import shouldWriteToDisk

        return bool(shouldWriteToDisk())
    except Exception:
        return True


def get_config_root(base_config_path: Optional[str] = None) -> str:
    """Return the NVDA user config directory (or a fallback directory outside NVDA)."""
    if base_config_path:
        return base_config_path
    try:
        import globalVars

        cfg_path = getattr(getattr(globalVars, "appArgs", None), "configPath", "") or ""
        if cfg_path:
            return str(cfg_path)
    except Exception:
        pass
    return os.path.join(os.path.expanduser("~"), ".cwmaster")


def get_data_dir(base_config_path: Optional[str] = None) -> str:
    """Return the persistent CW Master data directory under NVDA's ``configPath``."""
    return os.path.join(get_config_root(base_config_path), APP_NAME)


def save_json_atomic(path: str, payload: Dict[str, Any]) -> bool:
    """Atomically write UTF-8 JSON with ``schemaVersion`` when disk writes are allowed."""
    log = _get_logger()
    if not can_write_to_disk():
        log.debug("CW Master: skipping disk write to %s (shouldWriteToDisk=False)", path)
        return False

    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)

    data = dict(payload)
    data["schemaVersion"] = SCHEMA_VERSION

    fd, tmp_path = tempfile.mkstemp(dir=directory or ".", prefix=".cwm_", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, path)
        return True
    except Exception:
        log.error("CW Master: failed atomic JSON write to %s", path, exc_info=True)
        try:
            os.remove(tmp_path)
        except OSError:
            pass
        return False


def load_json_safe(path: str, default: Dict[str, Any]) -> Dict[str, Any]:
    """Safely load a JSON object from disk with size and type validation."""
    log = _get_logger()
    if not os.path.isfile(path):
        return dict(default)
    try:
        if os.path.getsize(path) > MAX_JSON_BYTES:
            log.warning("CW Master: refusing oversized JSON file: %s", path)
            return dict(default)
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        if not isinstance(data, dict):
            log.warning(
                "CW Master: expected JSON object in %s, got %s",
                path,
                type(data).__name__,
            )
            return dict(default)
        return data
    except Exception:
        log.warning("CW Master: invalid or corrupted JSON in %s", path, exc_info=True)
        return dict(default)


def _safe_int(value: Any, default: int, low: int, high: int) -> int:
    try:
        if isinstance(value, bool):
            return default
        parsed = int(value)
    except (TypeError, ValueError):
        return default
    return max(low, min(high, parsed))


def _safe_float(value: Any, default: float, low: float, high: float) -> float:
    try:
        if isinstance(value, bool):
            return default
        parsed = float(value)
    except (TypeError, ValueError):
        return default
    return max(low, min(high, parsed))


def _safe_bool(value: Any, default: bool) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        low = value.strip().lower()
        if low in {"true", "1", "yes", "on"}:
            return True
        if low in {"false", "0", "no", "off"}:
            return False
        return default
    if isinstance(value, (int, float)):
        return bool(value)
    return default


def _sanitize_callsign(raw: Any) -> str:
    if not isinstance(raw, str):
        return ""
    cleaned = "".join(ch for ch in raw.strip().upper() if ch.isalnum() or ch in "/-")
    return cleaned[:16]


@dataclass
class AppConfig:
    """Validated CW Master Pro configuration model."""

    wpm_char: int = 20
    wpm_farnsworth: int = 12
    frequency: int = 700
    noise_level: int = 0
    qsb_enabled: bool = False
    qsb_period_sec: float = 6.0
    volume: int = 80
    mode: str = "transmit"
    group_size: int = 5
    group_count: int = 20
    charset: str = "letters"
    callsign: str = ""
    contest_serial: int = 1
    include_contest_serial: bool = False
    mask_receive_text: bool = False
    koch_lesson: int = 1

    def __post_init__(self) -> None:
        self.wpm_char = _safe_int(self.wpm_char, 20, MIN_WPM, MAX_WPM)
        self.wpm_farnsworth = _safe_int(self.wpm_farnsworth, 12, MIN_WPM, MAX_WPM)
        self.frequency = _safe_int(self.frequency, 700, MIN_FREQ_HZ, MAX_FREQ_HZ)
        self.noise_level = _safe_int(self.noise_level, 0, MIN_NOISE, MAX_NOISE)
        self.qsb_enabled = _safe_bool(self.qsb_enabled, False)
        self.qsb_period_sec = _safe_float(
            self.qsb_period_sec, 6.0, MIN_QSB_PERIOD_SEC, MAX_QSB_PERIOD_SEC
        )
        self.volume = _safe_int(self.volume, 80, MIN_VOLUME, MAX_VOLUME)
        mode_val = str(self.mode or "transmit").strip().lower()
        self.mode = mode_val if mode_val in VALID_MODES else "transmit"
        self.group_size = _safe_int(self.group_size, 5, MIN_GROUP_SIZE, MAX_GROUP_SIZE)
        self.group_count = _safe_int(self.group_count, 20, MIN_GROUP_COUNT, MAX_GROUP_COUNT)
        charset_val = str(self.charset or "letters").strip().lower()
        self.charset = charset_val if charset_val in VALID_CHARSETS else "letters"
        self.callsign = _sanitize_callsign(self.callsign)
        self.contest_serial = _safe_int(
            self.contest_serial, 1, MIN_CONTEST_SERIAL, MAX_CONTEST_SERIAL
        )
        self.include_contest_serial = _safe_bool(self.include_contest_serial, False)
        self.mask_receive_text = _safe_bool(self.mask_receive_text, False)
        self.koch_lesson = _safe_int(self.koch_lesson, 1, MIN_KOCH_LESSON, MAX_KOCH_LESSON)

    def to_cw_config(self) -> CWConfig:
        """Build a ``CWConfig`` synthesizer configuration from user preferences."""
        return CWConfig(
            wpm_char=self.wpm_char,
            wpm_farnsworth=self.wpm_farnsworth,
            frequency=self.frequency,
            noise_level=self.noise_level,
            qsb_enabled=self.qsb_enabled,
            qsb_period_sec=self.qsb_period_sec,
            volume=self.volume,
        )

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_mapping(cls, raw: Dict[str, Any]) -> "AppConfig":
        """Construct a validated ``AppConfig`` from any mapping (config.conf or JSON)."""
        return cls(
            wpm_char=raw.get("wpm_char", CONFIG_DEFAULTS["wpm_char"]),
            wpm_farnsworth=raw.get("wpm_farnsworth", CONFIG_DEFAULTS["wpm_farnsworth"]),
            frequency=raw.get("frequency", CONFIG_DEFAULTS["frequency"]),
            noise_level=raw.get("noise_level", CONFIG_DEFAULTS["noise_level"]),
            qsb_enabled=raw.get("qsb_enabled", CONFIG_DEFAULTS["qsb_enabled"]),
            qsb_period_sec=raw.get("qsb_period_sec", CONFIG_DEFAULTS["qsb_period_sec"]),
            volume=raw.get("volume", CONFIG_DEFAULTS["volume"]),
            mode=raw.get("mode", CONFIG_DEFAULTS["mode"]),
            group_size=raw.get("group_size", CONFIG_DEFAULTS["group_size"]),
            group_count=raw.get("group_count", CONFIG_DEFAULTS["group_count"]),
            charset=raw.get("charset", CONFIG_DEFAULTS["charset"]),
            callsign=raw.get("callsign", CONFIG_DEFAULTS["callsign"]),
            contest_serial=raw.get("contest_serial", CONFIG_DEFAULTS["contest_serial"]),
            include_contest_serial=raw.get(
                "include_contest_serial", CONFIG_DEFAULTS["include_contest_serial"]
            ),
            mask_receive_text=raw.get("mask_receive_text", CONFIG_DEFAULTS["mask_receive_text"]),
            koch_lesson=raw.get("koch_lesson", CONFIG_DEFAULTS["koch_lesson"]),
        )


def _get_nvda_config_module() -> Any:
    try:
        import config as nvda_config

        return nvda_config
    except Exception:
        return None


def ensure_config_section() -> bool:
    """Ensure ``config.conf["cwmaster"]`` and its spec exist when NVDA is loaded.

    Guards ``config.configSections`` with ``hasattr`` so the add-on works
    smoothly on NVDA 2026.1/2026.2 as well as NVDA 2026.3+.

    Returns:
        ``True`` if ``config.conf[CONFIG_SECTION]`` is ready for reading/writing,
        ``False`` if NVDA configuration is unavailable (JSON fallback mode).
    """
    log = _get_logger()
    nvda_config = _get_nvda_config_module()
    if nvda_config is None or not hasattr(nvda_config, "conf"):
        return False

    try:
        conf = nvda_config.conf
        if hasattr(conf, "spec"):
            conf.spec[CONFIG_SECTION] = dict(CONFIG_SPEC)
        if CONFIG_SECTION not in conf:
            conf[CONFIG_SECTION] = dict(CONFIG_DEFAULTS)
        else:
            section = conf[CONFIG_SECTION]
            for key, default_val in CONFIG_DEFAULTS.items():
                if key not in section:
                    section[key] = default_val
        return True
    except Exception:
        log.warning("CW Master: unable to initialize config.conf section", exc_info=True)
        return False


class ConfigManager:
    """Unified manager for NVDA ``config.conf`` + atomic JSON fallback storage."""

    def __init__(self, base_config_path: Optional[str] = None) -> None:
        self._lock = threading.RLock()
        self.config_root = get_config_root(base_config_path)
        self.data_dir = get_data_dir(self.config_root)
        self.json_path = os.path.join(self.data_dir, "config.json")
        self._listeners: List[Callable[[AppConfig], None]] = []

        self._conf_available = ensure_config_section()
        self._bootstrap_from_fallback_if_needed()

    def _bootstrap_from_fallback_if_needed(self) -> None:
        """If ``config.conf`` has only defaults but a fallback JSON exists, hydrate it."""
        if not os.path.isfile(self.json_path):
            return
        json_data = load_json_safe(self.json_path, {})
        if not json_data:
            return
        nvda_config = _get_nvda_config_module()
        if not self._conf_available or nvda_config is None:
            return
        try:
            section = nvda_config.conf[CONFIG_SECTION]
            sec_defaults = set(getattr(section, "defaults", ()))
            # Only hydrate keys that are still at default values
            is_pristine = all(
                (key in sec_defaults) or section.get(key) == default_val
                for key, default_val in CONFIG_DEFAULTS.items()
            )
            if is_pristine:
                cfg = AppConfig.from_mapping(json_data)
                for key, val in cfg.to_dict().items():
                    section[key] = val
        except Exception:
            _get_logger().debug("CW Master: fallback hydration skipped", exc_info=True)

    def add_change_listener(self, callback: Callable[[AppConfig], None]) -> None:
        with self._lock:
            if callback not in self._listeners:
                self._listeners.append(callback)

    def remove_change_listener(self, callback: Callable[[AppConfig], None]) -> None:
        with self._lock:
            if callback in self._listeners:
                self._listeners.remove(callback)

    def _notify_listeners(self, cfg: AppConfig) -> None:
        with self._lock:
            listeners = list(self._listeners)
        for cb in listeners:
            try:
                cb(cfg)
            except Exception:
                _get_logger().error("CW Master: config listener failed", exc_info=True)

    def get_config(self) -> AppConfig:
        """Return a validated snapshot of the current user configuration."""
        with self._lock:
            nvda_config = _get_nvda_config_module()
            if nvda_config is not None and ensure_config_section():
                try:
                    section = nvda_config.conf[CONFIG_SECTION]
                    mapping = {
                        key: section.get(key, default_val)
                        for key, default_val in CONFIG_DEFAULTS.items()
                    }
                    return AppConfig.from_mapping(mapping)
                except Exception:
                    _get_logger().warning(
                        "CW Master: falling back to JSON config after config.conf read error",
                        exc_info=True,
                    )

            data = load_json_safe(self.json_path, dict(CONFIG_DEFAULTS))
            return AppConfig.from_mapping(data)

    def save_config(self, cfg: AppConfig, *, notify: bool = True) -> bool:
        """Persist validated settings to ``config.conf`` and atomic JSON fallback."""
        validated = AppConfig.from_mapping(cfg.to_dict())
        payload = validated.to_dict()

        with self._lock:
            nvda_config = _get_nvda_config_module()
            if nvda_config is not None and ensure_config_section():
                try:
                    section = nvda_config.conf[CONFIG_SECTION]
                    for key, val in payload.items():
                        section[key] = val
                except Exception:
                    _get_logger().warning(
                        "CW Master: failed writing to config.conf section",
                        exc_info=True,
                    )

            saved_json = save_json_atomic(self.json_path, payload)

        if notify:
            self._notify_listeners(validated)
        return saved_json
