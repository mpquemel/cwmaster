"""NVDA Settings panel and runtime context for CW Master Pro."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Optional

from gui import guiHelper, settingsDialogs
from logHandler import log
import wx

from ..core.config import (
    AppConfig,
    ConfigManager,
    MAX_CONTEST_SERIAL,
    MAX_GROUP_COUNT,
    MAX_GROUP_SIZE,
    MIN_CONTEST_SERIAL,
    MIN_GROUP_COUNT,
    MIN_GROUP_SIZE,
)
from ..core.i18n import init_translation
from ..core.session import CHARSET_CHOICES, KochManager, PresetManager, StatsManager
from ..core.synth import (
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

init_translation()


@dataclass
class RuntimeContext:
    """Shared service container connecting GlobalPlugin, SettingsPanel, and GUI dialogs."""

    config_man: ConfigManager
    koch_man: KochManager
    preset_man: PresetManager
    stats_man: StatsManager
    get_wave_player: Optional[Callable[[], object]] = None


_runtime_context: Optional[RuntimeContext] = None


def set_runtime_context(ctx: RuntimeContext) -> None:
    """Register the active plugin ``RuntimeContext``."""
    global _runtime_context
    _runtime_context = ctx


def get_runtime_context() -> Optional[RuntimeContext]:
    """Return the active ``RuntimeContext``, or ``None`` if unloaded."""
    return _runtime_context


def clear_runtime_context() -> None:
    """Clear the active ``RuntimeContext`` on plugin termination."""
    global _runtime_context
    _runtime_context = None


def charset_display_labels() -> list[str]:
    """Return localized display labels ordered identically to ``CHARSET_CHOICES``."""
    return [
        # Translators: Random group character set option
        _("Letters (A-Z)"),
        # Translators: Random group character set option
        _("Numbers (0-9)"),
        # Translators: Random group character set option
        _("Letters and numbers"),
        # Translators: Random group character set option
        _("Letters, numbers, and punctuation"),
        # Translators: Random group character set option using active Koch lesson
        _("Current Koch lesson"),
    ]


class CWMasterSettingsPanel(settingsDialogs.SettingsPanel):
    """CW Master Pro category panel in NVDA's Preferences -> Settings dialog."""

    # Translators: Title of the CW Master Pro panel in NVDA Settings
    title = _("CW Master Pro")

    def makeSettings(self, settingsSizer: wx.Sizer) -> None:
        ctx = get_runtime_context()
        self._config_man = ctx.config_man if ctx is not None else ConfigManager()
        cfg = self._config_man.get_config()

        helper = guiHelper.BoxSizerHelper(self, sizer=settingsSizer)

        # Translators: Label for amateur radio callsign field in settings
        self.callsign_ctrl = helper.addLabeledControl(
            _("Station &callsign (optional):"),
            wx.TextCtrl,
            value=cfg.callsign,
        )
        if hasattr(self.callsign_ctrl, "SetHint"):
            # Translators: Placeholder hint for callsign input field
            self.callsign_ctrl.SetHint(_("e.g., W1AW"))

        # Translators: Label for default character speed in WPM
        self.spin_wpm_char = helper.addLabeledControl(
            _("Character &WPM:"),
            wx.SpinCtrl,
            min=MIN_WPM,
            max=MAX_WPM,
            initial=cfg.wpm_char,
        )

        # Translators: Label for default Farnsworth effective speed in WPM
        self.spin_wpm_farn = helper.addLabeledControl(
            _("&Farnsworth WPM:"),
            wx.SpinCtrl,
            min=MIN_WPM,
            max=MAX_WPM,
            initial=cfg.wpm_farnsworth,
        )

        # Translators: Label for Morse tone pitch in Hertz
        self.spin_freq = helper.addLabeledControl(
            _("Tone &pitch (Hz):"),
            wx.SpinCtrl,
            min=MIN_FREQ_HZ,
            max=MAX_FREQ_HZ,
            initial=cfg.frequency,
        )

        # Translators: Label for audio output volume percentage
        self.spin_volume = helper.addLabeledControl(
            _("&Volume (%):"),
            wx.SpinCtrl,
            min=MIN_VOLUME,
            max=MAX_VOLUME,
            initial=cfg.volume,
        )

        # Translators: Label for background QRN noise level percentage
        self.spin_noise = helper.addLabeledControl(
            _("QRN / &Noise (%):"),
            wx.SpinCtrl,
            min=MIN_NOISE,
            max=MAX_NOISE,
            initial=cfg.noise_level,
        )

        # Translators: Checkbox enabling simulated ionospheric QSB fading
        self.chk_qsb = helper.addItem(
            wx.CheckBox(self, label=_("Enable &QSB fading"))
        )
        self.chk_qsb.SetValue(cfg.qsb_enabled)

        # Translators: Label for QSB fading cycle duration in seconds
        self.spin_qsb_period = helper.addLabeledControl(
            _("QSB fading p&eriod (seconds):"),
            wx.SpinCtrl,
            min=int(MIN_QSB_PERIOD_SEC),
            max=int(MAX_QSB_PERIOD_SEC),
            initial=int(round(cfg.qsb_period_sec)),
        )

        # Translators: Label for default number of random practice groups
        self.spin_group_count = helper.addLabeledControl(
            _("Default group &count:"),
            wx.SpinCtrl,
            min=MIN_GROUP_COUNT,
            max=MAX_GROUP_COUNT,
            initial=cfg.group_count,
        )

        # Translators: Label for default characters per practice group
        self.spin_group_size = helper.addLabeledControl(
            _("Default group &size:"),
            wx.SpinCtrl,
            min=MIN_GROUP_SIZE,
            max=MAX_GROUP_SIZE,
            initial=cfg.group_size,
        )

        # Translators: Label for default random group character set
        self.choice_charset = helper.addLabeledControl(
            _("Default &character set:"),
            wx.Choice,
            choices=charset_display_labels(),
        )
        charset_idx = (
            CHARSET_CHOICES.index(cfg.charset) if cfg.charset in CHARSET_CHOICES else 0
        )
        self.choice_charset.SetSelection(charset_idx)

        # Translators: Label for next contest QSO sequential serial number
        self.spin_serial = helper.addLabeledControl(
            _("Next contest serial &number:"),
            wx.SpinCtrl,
            min=MIN_CONTEST_SERIAL,
            max=MAX_CONTEST_SERIAL,
            initial=cfg.contest_serial,
        )

        # Translators: Checkbox to hide transmitted text during receive/Koch exercises
        self.chk_mask = helper.addItem(
            wx.CheckBox(self, label=_("&Mask transmitted text in receive mode (blind copy)"))
        )
        self.chk_mask.SetValue(cfg.mask_receive_text)

    def onSave(self) -> None:
        try:
            current = self._config_man.get_config()
            charset_sel = self.choice_charset.GetSelection()
            charset = (
                CHARSET_CHOICES[charset_sel]
                if 0 <= charset_sel < len(CHARSET_CHOICES)
                else current.charset
            )
            updated = AppConfig(
                wpm_char=self.spin_wpm_char.GetValue(),
                wpm_farnsworth=self.spin_wpm_farn.GetValue(),
                frequency=self.spin_freq.GetValue(),
                noise_level=self.spin_noise.GetValue(),
                qsb_enabled=self.chk_qsb.GetValue(),
                qsb_period_sec=float(self.spin_qsb_period.GetValue()),
                volume=self.spin_volume.GetValue(),
                mode=current.mode,
                group_size=self.spin_group_size.GetValue(),
                group_count=self.spin_group_count.GetValue(),
                charset=charset,
                callsign=self.callsign_ctrl.GetValue(),
                contest_serial=self.spin_serial.GetValue(),
                include_contest_serial=current.include_contest_serial,
                mask_receive_text=self.chk_mask.GetValue(),
                koch_lesson=current.koch_lesson,
            )
            self._config_man.save_config(updated)
        except Exception:
            log.error("CW Master: failed to save settings panel values", exc_info=True)
