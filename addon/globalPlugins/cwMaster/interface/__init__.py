"""Accessible NVDA GUI dialogs and SettingsPanel for CW Master Pro."""

from __future__ import annotations

from .gui import CWTrainerDialog, PresetsDialog, StatisticsDialog
from .settings import CWMasterSettingsPanel, RuntimeContext, clear_runtime_context, get_runtime_context, set_runtime_context

__all__ = [
    "CWMasterSettingsPanel",
    "CWTrainerDialog",
    "PresetsDialog",
    "RuntimeContext",
    "StatisticsDialog",
    "clear_runtime_context",
    "get_runtime_context",
    "set_runtime_context",
]
