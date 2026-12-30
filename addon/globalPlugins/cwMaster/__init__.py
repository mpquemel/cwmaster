"""CW Master Pro NVDA GlobalPlugin — Accessible Morse Code Trainer for Amateur Radio.

Lifecycle & architecture:
- Pure-Python core modules live under ``core/`` (Morse ITU tables, raised-cosine
  PCM synthesizer with ARRL Farnsworth / QRN / QSB, config.conf + JSON fallback,
  Koch/Receive/QSO/preset/statistics managers).
- Accessible wxPython UI lives under ``interface/`` (``CWTrainerDialog`` and
  ``CWMasterSettingsPanel``).
- Safe global keyboard shortcut: ``kb:NVDA+alt+shift+m``.
  Verified against NVDA 2026.3.3 built-in gestures:
  - ``kb:NVDA+shift+c`` is already bound in ``NVDAObjects/window/excel.py``
    (set table column headers), so using it in a GlobalPlugin would hijack Excel.
  - ``kb:NVDA+alt+m`` is bound globally to math interaction, while
    ``kb:NVDA+alt+shift+m`` is completely free across ``globalCommands.py``,
    ``browseMode.py``, ``excel.py``, and ``winword.py``, and follows the same
    safe three-modifier prefix convention as SatTracker.
"""

from __future__ import annotations

import os
from typing import Optional

import config
import globalPluginHandler
import gui
from gui import settingsDialogs
from logHandler import log
import nvwave
import scriptHandler
import ui
import wx

from .core.config import ConfigManager
from .core.i18n import init_translation
from .core.session import KochManager, PresetManager, StatsManager
from .interface.gui import CWTrainerDialog, create_wave_player
from .interface.settings import (
    CWMasterSettingsPanel,
    RuntimeContext,
    clear_runtime_context,
    set_runtime_context,
)

init_translation()

# Translators: Category name for CW Master Pro commands in NVDA Input Gestures dialog
SCRIPT_CATEGORY = _("CW Master Pro")


class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    """NVDA GlobalPlugin providing the CW Master Pro Morse Code Trainer."""

    scriptCategory = SCRIPT_CATEGORY

    # Documented global gesture map (NVDA 2026.3.3 conflict-free; see module docstring)
    __gestures = {
        "kb:NVDA+alt+shift+m": "openCWTrainer",
    }

    def __init__(self) -> None:
        super().__init__()
        self._terminated = False
        self._menu_item: Optional[wx.MenuItem] = None
        self._settings_panel_registered = False
        self._profile_switch_registered = False
        self._dialog: Optional[CWTrainerDialog] = None
        self._wave_player: Optional[nvwave.WavePlayer] = None

        self.config_man = ConfigManager()
        self.koch_man = KochManager(self.config_man.config_root)
        cfg_boot = self.config_man.get_config()
        if not os.path.isfile(self.koch_man.progress_path) and cfg_boot.koch_lesson > 1:
            self.koch_man.set_lesson(cfg_boot.koch_lesson)
        self.preset_man = PresetManager(self.config_man.config_root)
        self.stats_man = StatsManager(self.config_man.config_root)

        set_runtime_context(
            RuntimeContext(
                config_man=self.config_man,
                koch_man=self.koch_man,
                preset_man=self.preset_man,
                stats_man=self.stats_man,
                get_wave_player=self._get_or_create_wave_player,
            )
        )
        self._register_nvda_hooks()

    def _register_nvda_hooks(self) -> None:
        """Register SettingsPanel, Tools menu item, and config profile listener."""
        try:
            if CWMasterSettingsPanel not in settingsDialogs.NVDASettingsDialog.categoryClasses:
                settingsDialogs.NVDASettingsDialog.categoryClasses.append(CWMasterSettingsPanel)
                self._settings_panel_registered = True
        except Exception:
            log.warning("CW Master: could not register SettingsPanel", exc_info=True)

        try:
            tools_menu = gui.mainFrame.sysTrayIcon.toolsMenu
            # Translators: Menu item in NVDA Tools menu to open CW Master Pro
            self._menu_item = tools_menu.Append(wx.ID_ANY, _("CW &Master Pro..."))
            gui.mainFrame.sysTrayIcon.Bind(
                wx.EVT_MENU,
                self._on_open_menu,
                id=self._menu_item.GetId(),
            )
        except Exception:
            log.warning("CW Master: could not add Tools menu entry", exc_info=True)

        try:
            if hasattr(config, "post_configProfileSwitch"):
                config.post_configProfileSwitch.register(self._on_profile_switch)
                self._profile_switch_registered = True
        except Exception:
            log.warning("CW Master: could not register post_configProfileSwitch", exc_info=True)

    def _get_or_create_wave_player(self) -> nvwave.WavePlayer:
        if self._wave_player is None:
            self._wave_player = create_wave_player()
        return self._wave_player

    def _on_profile_switch(self) -> None:
        if self._terminated:
            return
        try:
            cfg = self.config_man.get_config()
            if self._dialog is not None:
                self._dialog._on_external_config_change(cfg)
        except Exception:
            log.debug("CW Master: profile switch reload failed", exc_info=True)

    def _on_dialog_closed(self) -> None:
        self._dialog = None

    def _on_open_menu(self, _evt: Optional[wx.CommandEvent]) -> None:
        self.open_trainer_dialog()

    def open_trainer_dialog(self) -> None:
        """Open the CW Master Pro trainer window (or raise it if already open)."""
        if self._terminated:
            return
        if self._dialog is not None:
            try:
                if hasattr(self._dialog, "Raise"):
                    self._dialog.Raise()
                if hasattr(self._dialog, "SetFocus"):
                    self._dialog.SetFocus()
                return
            except Exception:
                self._dialog = None

        try:
            player = self._get_or_create_wave_player()
            gui.mainFrame.prePopup()
            try:
                self._dialog = CWTrainerDialog(
                    gui.mainFrame,
                    config_man=self.config_man,
                    koch_man=self.koch_man,
                    preset_man=self.preset_man,
                    stats_man=self.stats_man,
                    wave_player=player,
                    on_closed=self._on_dialog_closed,
                )
                self._dialog.Show()
            finally:
                gui.mainFrame.postPopup()
        except Exception:
            log.error("CW Master: failed to open trainer window", exc_info=True)
            # Translators: Spoken error when opening the CW Master Pro window fails
            ui.message(_("Could not open CW Master Pro."))

    @scriptHandler.script(
        # Translators: Input help description for opening CW Master Pro
        description=_("Open the CW Master Pro Morse Code Trainer window"),
        category=SCRIPT_CATEGORY,
        speakOnDemand=True,
    )
    def script_openCWTrainer(self, gesture) -> None:
        wx.CallAfter(self.open_trainer_dialog)

    @scriptHandler.script(
        # Translators: Input help description for opening CW Master Pro settings
        description=_("Open CW Master Pro settings"),
        category=SCRIPT_CATEGORY,
        speakOnDemand=True,
    )
    def script_openSettings(self, gesture) -> None:
        wx.CallAfter(
            gui.mainFrame.popupSettingsDialog,
            settingsDialogs.NVDASettingsDialog,
            CWMasterSettingsPanel,
        )

    def terminate(self) -> None:
        """Stop playback, close WavePlayer, detach UI hooks, and clean up cleanly."""
        self._terminated = True

        # 1. Shut down trainer window if open
        if self._dialog is not None:
            dlg = self._dialog
            self._dialog = None
            try:
                dlg.shutdown_and_close()
                dlg.Destroy()
            except Exception:
                log.debug("CW Master: error closing trainer dialog during terminate", exc_info=True)

        # 2. Explicitly close WavePlayer so audio device is released
        if self._wave_player is not None:
            try:
                self._wave_player.close()
            except Exception:
                log.debug("CW Master: error closing WavePlayer during terminate", exc_info=True)
            self._wave_player = None

        clear_runtime_context()

        # 3. Remove SettingsPanel registration
        if self._settings_panel_registered:
            try:
                settingsDialogs.NVDASettingsDialog.categoryClasses.remove(CWMasterSettingsPanel)
            except ValueError:
                pass
            except Exception:
                log.warning("CW Master: failed removing SettingsPanel", exc_info=True)
            self._settings_panel_registered = False

        # 4. Unbind EVT_MENU and remove Tools menu item
        if self._menu_item is not None:
            try:
                gui.mainFrame.sysTrayIcon.Unbind(
                    wx.EVT_MENU,
                    id=self._menu_item.GetId(),
                )
                gui.mainFrame.sysTrayIcon.toolsMenu.Remove(self._menu_item)
            except Exception:
                log.warning("CW Master: failed removing Tools menu item", exc_info=True)
            self._menu_item = None

        # 5. Unregister config profile switch callback
        if self._profile_switch_registered:
            try:
                if hasattr(config, "post_configProfileSwitch"):
                    config.post_configProfileSwitch.unregister(self._on_profile_switch)
            except Exception:
                log.warning("CW Master: failed unregistering post_configProfileSwitch", exc_info=True)
            self._profile_switch_registered = False

        super().terminate()
