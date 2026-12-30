"""Installation and uninstallation lifecycle hooks for the CW Master Pro NVDA add-on.

Per NVDA Add-on Developer Guide section 18.7:
- Never imports modules from ``globalPlugins/cwMaster`` (prevents file-in-use locks).
- Guards ``config.configSections`` with ``hasattr`` so the add-on installs cleanly on
  NVDA 2026.1/2026.2 while using native custom configuration sections on NVDA 2026.3+.
- ``onUninstall()`` never displays dialogs, requests user input, or silently deletes
  user presets/progress files (logs preservation notices instead).
"""

from __future__ import annotations

import os
from typing import Dict

import config
import globalVars
from logHandler import log

try:
    import addonHandler

    addonHandler.initTranslation()
except Exception:
    pass

if "_" not in globals():
    def _(message: str) -> str:  # type: ignore[misc]
        return message


CONFIG_SECTION = "cwmaster"

# Kept self-contained and identical to globalPlugins/cwMaster/core/config.py CONFIG_SPEC
CONFIG_SPEC: Dict[str, str] = {
    "wpm_char": "integer(default=20, min=5, max=60)",
    "wpm_farnsworth": "integer(default=12, min=5, max=60)",
    "frequency": "integer(default=700, min=300, max=1200)",
    "noise_level": "integer(default=0, min=0, max=100)",
    "qsb_enabled": "boolean(default=False)",
    "qsb_period_sec": "float(default=6.0, min=1.0, max=30.0)",
    "volume": "integer(default=80, min=0, max=100)",
    "mode": 'string(default="transmit")',
    "group_size": "integer(default=5, min=1, max=8)",
    "group_count": "integer(default=20, min=1, max=100)",
    "charset": 'string(default="letters")',
    "callsign": 'string(default="")',
    "contest_serial": "integer(default=1, min=1, max=99999)",
    "include_contest_serial": "boolean(default=False)",
    "mask_receive_text": "boolean(default=False)",
    "koch_lesson": "integer(default=1, min=1, max=40)",
}


def onInstall() -> None:
    """Register the CW Master Pro configuration section on NVDA 2026.3+."""
    if hasattr(config, "configSections"):
        try:
            config.configSections.registerSection(
                CONFIG_SECTION,
                dict(CONFIG_SPEC),
                isBaseOnly=True,
            )
            log.info("CW Master: registered custom configuration section '%s'", CONFIG_SECTION)
        except Exception:
            log.warning(
                "CW Master: failed to register custom configuration section '%s'",
                CONFIG_SECTION,
                exc_info=True,
            )


def onUninstall() -> None:
    """Unregister the custom config section and log preserved user data files."""
    if hasattr(config, "configSections"):
        try:
            config.configSections.unregisterSection(CONFIG_SECTION)
            log.info("CW Master: unregistered custom configuration section '%s'", CONFIG_SECTION)
        except Exception:
            log.debug(
                "CW Master: custom configuration section '%s' was already unregistered or absent",
                CONFIG_SECTION,
                exc_info=True,
            )

    # Never delete user presets, Koch progress, or statistics without consent; log only.
    try:
        cfg_path = getattr(getattr(globalVars, "appArgs", None), "configPath", "") or ""
        if cfg_path:
            presets_file = os.path.join(cfg_path, "cwMaster_presets.json")
            data_dir = os.path.join(cfg_path, CONFIG_SECTION)
            if os.path.isfile(presets_file):
                log.info(
                    "CW Master: preserving user presets file during uninstall: %s",
                    presets_file,
                )
            if os.path.isdir(data_dir):
                log.info(
                    "CW Master: preserving user progress and statistics directory during uninstall: %s",
                    data_dir,
                )
    except Exception:
        log.debug("CW Master: unable to inspect user data paths during uninstall", exc_info=True)
