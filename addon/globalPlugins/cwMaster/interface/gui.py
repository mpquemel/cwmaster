"""Accessible wxPython dialogs for CW Master Pro.

Implements:
- ``CWTrainerDialog``: full CW training station supporting Transmit, Receive
  (listening accuracy grading), Koch progressive lessons, parametrizable random
  groups, amateur radio & contest QSO generation, QRN/QSB controls, streaming
  WAV export, and presets/statistics dialogs.
- ``PresetsDialog``: load and delete saved CW text presets.
- ``StatisticsDialog``: view recent 10 sessions, aggregate metrics, and clear
  history with modern ``gui.message.MessageDialog`` confirmation.

Follows NVDA 2026+ UI guidelines:
- Uses ``gui.guiHelper.BoxSizerHelper`` with labeled controls and mnemonics.
- Never invokes ``ShowModal`` inside ``EVT_CHAR_HOOK`` (uses ``wx.CallAfter``).
- Uses modern ``gui.message.MessageDialog`` for confirmations.
- Checks ``isRunningOnSecureDesktop()`` before file dialogs or external help.
- Feeds audio on the main thread via ``wx.CallAfter`` with token-based
  cancellation so Stop aborts in-flight synthesis immediately.
"""

from __future__ import annotations

import os
from pathlib import Path
import threading
from typing import Callable, List, Optional

import gui
from gui import guiHelper, message as gui_message, settingsDialogs
from logHandler import log
import nvwave
import ui
from utils.security import isRunningOnSecureDesktop
import wx

from ..core.config import (
    AppConfig,
    ConfigManager,
    MAX_GROUP_COUNT,
    MAX_GROUP_SIZE,
    MIN_GROUP_COUNT,
    MIN_GROUP_SIZE,
    VALID_MODES,
)
from ..core.i18n import init_translation
from ..core.session import (
    CHARSET_CHOICES,
    KochManager,
    MAX_KOCH_LESSON,
    MIN_KOCH_LESSON,
    PresetManager,
    StatsManager,
    evaluate_copy,
    generate_groups,
    generate_qso,
)
from ..core.synth import (
    CWConfig,
    DEFAULT_SAMPLE_RATE,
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
    MorseSynthesizer,
)
from .settings import CWMasterSettingsPanel, charset_display_labels

init_translation()

_MODE_KEYS = ("transmit", "receive", "koch")
_POOR_CONDITIONS_NOISE = 40
_RX_LEAD_IN_MS = 350.0


def _mode_display_labels() -> List[str]:
    return [
        # Translators: Training mode for sending text as Morse code audio
        _("Transmit"),
        # Translators: Training mode for listening and checking copied characters
        _("Receive (listening copy)"),
        # Translators: Progressive Koch method training mode
        _("Koch method"),
    ]


def _confirm_yes_no(parent: wx.Window, text: str, caption: str) -> bool:
    """Show an accessible NVDA Yes/No confirmation dialog."""
    dlg = gui_message.MessageDialog(
        parent,
        text,
        caption,
        gui_message.DialogType.WARNING,
        gui_message.DefaultButtonSet.YES_NO,
    )
    try:
        return dlg.ShowModal() == gui_message.ReturnCode.YES
    finally:
        dlg.Destroy()


def resolve_help_doc_path(addon_root: Optional[Path] = None) -> Optional[Path]:
    """Locate the localized ``readme.html`` documentation file if available."""
    root = addon_root or Path(__file__).resolve().parents[3]
    doc_root = root / "doc"
    if not doc_root.is_dir():
        return None

    candidates: List[str] = []
    try:
        import languageHandler

        lang = languageHandler.getLanguage()
        if lang:
            candidates.append(lang)
            if "_" in lang:
                candidates.append(lang.split("_")[0])
    except Exception:
        pass
    candidates.append("en")

    for code in candidates:
        candidate = doc_root / code / "readme.html"
        if candidate.is_file():
            return candidate
    return None


def create_wave_player() -> nvwave.WavePlayer:
    """Create an ``nvwave.WavePlayer`` compatible with NVDA 2026.1-2026.3+."""
    kwargs = {
        "channels": 1,
        "samplesPerSec": DEFAULT_SAMPLE_RATE,
        "bitsPerSample": 16,
    }
    audio_purpose = getattr(nvwave, "AudioPurpose", None)
    if audio_purpose is not None and hasattr(audio_purpose, "SOUNDS"):
        kwargs["purpose"] = audio_purpose.SOUNDS
        kwargs["wantDucking"] = False
    try:
        return nvwave.WavePlayer(**kwargs)
    except TypeError:
        return nvwave.WavePlayer(
            channels=1,
            samplesPerSec=DEFAULT_SAMPLE_RATE,
            bitsPerSample=16,
        )


class PresetsDialog(wx.Dialog):
    """Accessible dialog for loading and deleting saved CW text presets."""

    def __init__(self, parent: wx.Window, preset_man: PresetManager) -> None:
        # Translators: Title of the saved CW presets management dialog
        super().__init__(
            parent,
            title=_("Manage CW Presets"),
            style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER,
        )
        self._preset_man = preset_man
        self._presets = self._preset_man.load_presets()
        self.selected_name: Optional[str] = None
        self.selected_text: Optional[str] = None

        main_sizer = wx.BoxSizer(wx.VERTICAL)
        helper = guiHelper.BoxSizerHelper(self, orientation=wx.VERTICAL)

        # Translators: Label for the list of saved CW text presets
        self.list_box = helper.addLabeledControl(
            _("&Saved presets:"),
            wx.ListBox,
            choices=sorted(self._presets.keys()),
        )
        if self.list_box.GetCount() > 0:
            self.list_box.SetSelection(0)

        btn_sizer = wx.BoxSizer(wx.HORIZONTAL)
        # Translators: Button to load the selected preset into the trainer
        self.btn_load = wx.Button(self, wx.ID_OK, label=_("&Load"))
        self.btn_load.Bind(wx.EVT_BUTTON, self._on_load)
        btn_sizer.Add(self.btn_load, 0, wx.RIGHT, 8)

        # Translators: Button to delete the selected preset
        self.btn_delete = wx.Button(self, label=_("&Delete"))
        self.btn_delete.Bind(wx.EVT_BUTTON, self._on_delete)
        btn_sizer.Add(self.btn_delete, 0, wx.RIGHT, 8)

        # Translators: Button to close the presets dialog
        self.btn_close = wx.Button(self, wx.ID_CANCEL, label=_("&Close"))
        btn_sizer.Add(self.btn_close, 0)

        helper.addItem(btn_sizer)
        main_sizer.Add(helper.sizer, 1, wx.EXPAND | wx.ALL, guiHelper.BORDER_FOR_DIALOGS)
        self.SetSizerAndFit(main_sizer)
        self.SetEscapeId(wx.ID_CANCEL)
        self.CenterOnScreen()
        wx.CallAfter(self.list_box.SetFocus)

    def _on_load(self, _evt: wx.CommandEvent) -> None:
        sel = self.list_box.GetSelection()
        if sel == wx.NOT_FOUND:
            # Translators: Spoken when user clicks Load with no preset selected
            ui.message(_("Please select a preset first."))
            return
        name = self.list_box.GetString(sel)
        if name in self._presets:
            self.selected_name = name
            self.selected_text = self._presets[name]
            self.EndModal(wx.ID_OK)

    def _on_delete(self, _evt: wx.CommandEvent) -> None:
        sel = self.list_box.GetSelection()
        if sel == wx.NOT_FOUND:
            # Translators: Spoken when user clicks Delete with no preset selected
            ui.message(_("Please select a preset to delete."))
            return
        name = self.list_box.GetString(sel)
        # Translators: Confirmation message before deleting a saved preset
        confirmed = _confirm_yes_no(
            self,
            _("Delete saved preset '{name}'?").format(name=name),
            # Translators: Title of preset deletion confirmation dialog
            _("Delete Preset"),
        )
        if not confirmed:
            return
        if self._preset_man.delete_preset(name):
            self._presets.pop(name, None)
            self.list_box.Delete(sel)
            if self.list_box.GetCount() > 0:
                self.list_box.SetSelection(min(sel, self.list_box.GetCount() - 1))
            # Translators: Spoken after deleting a saved preset
            ui.message(_("Preset '{name}' deleted.").format(name=name))
        else:
            # Translators: Spoken if deleting a preset fails
            ui.message(_("Could not delete preset."))


class StatisticsDialog(wx.Dialog):
    """Accessible dialog displaying the last 10 training sessions and summary."""

    def __init__(self, parent: wx.Window, stats_man: StatsManager) -> None:
        # Translators: Title of the training statistics dialog
        super().__init__(
            parent,
            title=_("CW Master Pro - Statistics"),
            style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER,
        )
        self._stats_man = stats_man

        main_sizer = wx.BoxSizer(wx.VERTICAL)
        helper = guiHelper.BoxSizerHelper(self, orientation=wx.VERTICAL)

        self.summary_label = helper.addItem(wx.StaticText(self, label=""))

        # Translators: Label for the recent training sessions table
        self.list_ctrl = helper.addLabeledControl(
            _("&Recent sessions (last 10):"),
            wx.ListCtrl,
            style=wx.LC_REPORT | wx.LC_SINGLE_SEL | wx.BORDER_SUNKEN,
            size=(620, 220),
        )
        # Translators: Column header for session date and time
        self.list_ctrl.InsertColumn(0, _("Date"), width=140)
        # Translators: Column header for training mode
        self.list_ctrl.InsertColumn(1, _("Mode"), width=100)
        # Translators: Column header for character and Farnsworth WPM speed
        self.list_ctrl.InsertColumn(2, _("WPM"), width=90)
        # Translators: Column header for receive accuracy percentage
        self.list_ctrl.InsertColumn(3, _("Accuracy"), width=140)
        # Translators: Column header for session duration in seconds
        self.list_ctrl.InsertColumn(4, _("Duration"), width=110)

        btn_sizer = wx.BoxSizer(wx.HORIZONTAL)
        # Translators: Button to clear all recorded training history
        self.btn_clear = wx.Button(self, label=_("C&lear History"))
        self.btn_clear.Bind(wx.EVT_BUTTON, self._on_clear)
        btn_sizer.Add(self.btn_clear, 0, wx.RIGHT, 8)

        # Translators: Button to close the statistics dialog
        self.btn_close = wx.Button(self, wx.ID_CLOSE, label=_("&Close"))
        self.btn_close.Bind(wx.EVT_BUTTON, lambda _e: self.EndModal(wx.ID_CLOSE))
        btn_sizer.Add(self.btn_close, 0)

        helper.addItem(btn_sizer)
        main_sizer.Add(helper.sizer, 1, wx.EXPAND | wx.ALL, guiHelper.BORDER_FOR_DIALOGS)
        self.SetSizerAndFit(main_sizer)
        self.SetEscapeId(wx.ID_CLOSE)
        self.CenterOnScreen()

        self._populate()
        wx.CallAfter(self.list_ctrl.SetFocus)

    def _populate(self) -> None:
        self.list_ctrl.DeleteAllItems()
        summary = self._stats_man.get_summary()
        # Translators: Aggregate statistics summary line
        self.summary_label.SetLabel(
            _(
                "Total sessions: {total} | Average accuracy: {acc:.1f}% | "
                "Best speed: {wpm} WPM | Total practice: {dur:.1f} s"
            ).format(
                total=summary["total_sessions"],
                acc=summary["avg_accuracy_pct"],
                wpm=summary["best_wpm"],
                dur=summary["total_duration_sec"],
            )
        )

        mode_names = {
            "transmit": _("Transmit"),
            "receive": _("Receive"),
            "koch": _("Koch"),
        }
        recent = self._stats_man.get_recent(limit=10)
        for idx, rec in enumerate(recent):
            mode_label = mode_names.get(rec.mode, rec.mode)
            if rec.lesson is not None:
                # Translators: Koch mode label with lesson number in statistics table
                mode_label = _("Koch L{lesson}").format(lesson=rec.lesson)
            row = self.list_ctrl.InsertItem(idx, rec.timestamp)
            self.list_ctrl.SetItem(row, 1, mode_label)
            self.list_ctrl.SetItem(row, 2, f"{rec.wpm_char}/{rec.wpm_farnsworth}")
            if rec.accuracy_pct is not None:
                acc_text = f"{rec.correct_chars}/{rec.total_chars} ({rec.accuracy_pct:.1f}%)"
            else:
                # Translators: Placeholder when accuracy does not apply (transmit mode)
                acc_text = _("N/A")
            self.list_ctrl.SetItem(row, 3, acc_text)
            self.list_ctrl.SetItem(row, 4, f"{rec.duration_sec:.1f} s")

    def _on_clear(self, _evt: wx.CommandEvent) -> None:
        # Translators: Confirmation message before erasing all statistics
        confirmed = _confirm_yes_no(
            self,
            _("Clear all recorded CW training statistics?"),
            # Translators: Title of clear statistics confirmation dialog
            _("Clear History"),
        )
        if not confirmed:
            return
        self._stats_man.clear()
        self._populate()
        # Translators: Spoken after clearing statistics history
        ui.message(_("Training history cleared."))


class CWTrainerDialog(wx.Dialog):
    """Main accessible CW Master Pro training window."""

    def __init__(
        self,
        parent: Optional[wx.Window],
        config_man: ConfigManager,
        koch_man: KochManager,
        preset_man: PresetManager,
        stats_man: StatsManager,
        wave_player: Optional[nvwave.WavePlayer] = None,
        on_closed: Optional[Callable[[], None]] = None,
    ) -> None:
        # Translators: Title of the main CW Master Pro training dialog
        super().__init__(
            parent,
            title=_("CW Master Pro - Morse Code Training Station"),
            style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER | wx.MINIMIZE_BOX,
        )
        self._config_man = config_man
        self._koch_man = koch_man
        self._preset_man = preset_man
        self._stats_man = stats_man
        self._owns_player = wave_player is None
        self.wave_player: Optional[nvwave.WavePlayer] = wave_player or create_wave_player()
        self._on_closed_cb = on_closed

        # State guards for concurrency and cancellation
        self._state_lock = threading.RLock()
        self._is_playing: bool = False
        self._is_exporting: bool = False
        self._closing: bool = False
        self._playback_token: int = 0
        self._cancel_event: threading.Event = threading.Event()
        self._export_cancel_event: threading.Event = threading.Event()
        self._worker_threads: List[threading.Thread] = []

        # Hidden authoritative text when blind/masked receive mode is active
        self._active_text: str = ""
        self._last_played_duration_sec: float = 0.0

        cfg = self._config_man.get_config()
        self._contest_serial: int = cfg.contest_serial
        self._callsign: str = cfg.callsign
        self._build_ui(cfg)

        self.Bind(wx.EVT_CHAR_HOOK, self.on_char_hook)
        self.Bind(wx.EVT_CLOSE, self.on_close)

        self._config_man.add_change_listener(self._on_external_config_change)
        wx.CallAfter(self.text_ctrl.SetFocus)

    def _build_ui(self, cfg: AppConfig) -> None:
        outer_sizer = wx.BoxSizer(wx.VERTICAL)
        helper = guiHelper.BoxSizerHelper(self, orientation=wx.VERTICAL)

        # --- Section 1: Mode & Koch Bar ---
        mode_sizer = wx.BoxSizer(wx.HORIZONTAL)
        # Translators: Label for selecting training mode
        mode_sizer.Add(
            wx.StaticText(self, label=_("Training &mode:")),
            0,
            wx.ALIGN_CENTER_VERTICAL | wx.RIGHT,
            6,
        )
        self.choice_mode = wx.Choice(self, choices=_mode_display_labels())
        mode_idx = _MODE_KEYS.index(cfg.mode) if cfg.mode in _MODE_KEYS else 0
        self.choice_mode.SetSelection(mode_idx)
        self.choice_mode.Bind(wx.EVT_CHOICE, self.on_mode_changed)
        mode_sizer.Add(self.choice_mode, 0, wx.RIGHT, 12)

        # Translators: Checkbox to hide transmitted text in receive/Koch mode
        self.chk_mask = wx.CheckBox(self, label=_("&Mask text (blind copy)"))
        self.chk_mask.SetValue(cfg.mask_receive_text)
        self.chk_mask.Bind(wx.EVT_CHECKBOX, self.on_mask_toggled)
        mode_sizer.Add(self.chk_mask, 0, wx.ALIGN_CENTER_VERTICAL)
        helper.addItem(mode_sizer)

        # --- Section 2: Source Text Area (Initial Focus) ---
        # Translators: Label for main Morse transmission text box
        self.text_ctrl = helper.addLabeledControl(
            _("&Text to transmit:"),
            wx.TextCtrl,
            style=wx.TE_MULTILINE,
            size=(580, 100),
        )
        self.text_ctrl.Bind(wx.EVT_TEXT, self._on_source_text_edited)

        # --- Section 3: Receive / Listening Copy Area ---
        # Translators: Label for user's copied text input in Receive and Koch modes
        self.answer_ctrl = helper.addLabeledControl(
            _("&Your copied text (Receive / Koch):"),
            wx.TextCtrl,
            style=wx.TE_MULTILINE,
            size=(580, 80),
        )

        rx_koch_sizer = wx.BoxSizer(wx.HORIZONTAL)
        # Translators: Button to compare copied answer with transmitted text
        self.btn_check_answer = wx.Button(self, label=_("&Check Answer"))
        self.btn_check_answer.Bind(wx.EVT_BUTTON, self.on_check_answer)
        rx_koch_sizer.Add(self.btn_check_answer, 0, wx.RIGHT, 8)

        # Translators: Button to start the active Koch lesson exercise
        self.btn_koch_start = wx.Button(self, label=_("Start &Lesson"))
        self.btn_koch_start.Bind(wx.EVT_BUTTON, self.on_koch_start)
        rx_koch_sizer.Add(self.btn_koch_start, 0, wx.RIGHT, 8)

        # Translators: Button to advance to the next Koch lesson
        self.btn_koch_next = wx.Button(self, label=_("&Next Lesson"))
        self.btn_koch_next.Bind(wx.EVT_BUTTON, self.on_koch_next)
        rx_koch_sizer.Add(self.btn_koch_next, 0, wx.RIGHT, 8)

        # Translators: Button to step back to the previous Koch lesson
        self.btn_koch_prev = wx.Button(self, label=_("Pre&vious Lesson"))
        self.btn_koch_prev.Bind(wx.EVT_BUTTON, self.on_koch_prev)
        rx_koch_sizer.Add(self.btn_koch_prev, 0, wx.RIGHT, 10)

        self.lbl_koch_status = wx.StaticText(self, label="")
        rx_koch_sizer.Add(self.lbl_koch_status, 1, wx.ALIGN_CENTER_VERTICAL)
        helper.addItem(rx_koch_sizer)

        # --- Section 4: Generators & Presets ---
        gen_grid = wx.FlexGridSizer(rows=1, cols=6, vgap=6, hgap=8)
        # Translators: Label for number of random groups to generate
        gen_grid.Add(wx.StaticText(self, label=_("Groups:")), 0, wx.ALIGN_CENTER_VERTICAL)
        self.spin_group_count = wx.SpinCtrl(
            self,
            min=MIN_GROUP_COUNT,
            max=MAX_GROUP_COUNT,
            initial=cfg.group_count,
        )
        gen_grid.Add(self.spin_group_count)

        # Translators: Label for characters per random group
        gen_grid.Add(wx.StaticText(self, label=_("Size:")), 0, wx.ALIGN_CENTER_VERTICAL)
        self.spin_group_size = wx.SpinCtrl(
            self,
            min=MIN_GROUP_SIZE,
            max=MAX_GROUP_SIZE,
            initial=cfg.group_size,
        )
        gen_grid.Add(self.spin_group_size)

        # Translators: Label for character set choice in group generator
        gen_grid.Add(wx.StaticText(self, label=_("Alphabet:")), 0, wx.ALIGN_CENTER_VERTICAL)
        self.choice_charset = wx.Choice(self, choices=charset_display_labels())
        cs_idx = CHARSET_CHOICES.index(cfg.charset) if cfg.charset in CHARSET_CHOICES else 0
        self.choice_charset.SetSelection(cs_idx)
        gen_grid.Add(self.choice_charset)
        helper.addItem(gen_grid)

        tools_sizer = wx.BoxSizer(wx.HORIZONTAL)
        # Translators: Button to generate random CW practice groups
        self.btn_gen_groups = wx.Button(self, label=_("&Generate Groups (Ctrl+G)"))
        self.btn_gen_groups.Bind(wx.EVT_BUTTON, self.on_gen_groups)
        tools_sizer.Add(self.btn_gen_groups, 0, wx.RIGHT, 6)

        # Translators: Button to generate a realistic amateur radio practice QSO
        self.btn_gen_qso = wx.Button(self, label=_("Practice &QSO"))
        self.btn_gen_qso.Bind(wx.EVT_BUTTON, self.on_gen_qso)
        tools_sizer.Add(self.btn_gen_qso, 0, wx.RIGHT, 6)

        # Translators: Checkbox to include a sequential contest serial number in QSOs
        self.chk_contest_serial = wx.CheckBox(self, label=_("Contest ser&ial"))
        self.chk_contest_serial.SetValue(cfg.include_contest_serial)
        tools_sizer.Add(self.chk_contest_serial, 0, wx.ALIGN_CENTER_VERTICAL | wx.RIGHT, 10)

        # Translators: Button to save the current text as a named preset
        self.btn_save_preset = wx.Button(self, label=_("&Save Preset (Ctrl+S)"))
        self.btn_save_preset.Bind(wx.EVT_BUTTON, self.on_save_preset)
        tools_sizer.Add(self.btn_save_preset, 0, wx.RIGHT, 6)

        # Translators: Button to open the preset manager dialog
        self.btn_manage_presets = wx.Button(self, label=_("Manage P&resets..."))
        self.btn_manage_presets.Bind(wx.EVT_BUTTON, self.on_manage_presets)
        tools_sizer.Add(self.btn_manage_presets, 0)
        helper.addItem(tools_sizer)

        # --- Section 5: Radio & Audio Controls ---
        radio_grid = wx.FlexGridSizer(rows=2, cols=8, vgap=8, hgap=8)

        # Translators: Label for character speed WPM spinner
        radio_grid.Add(wx.StaticText(self, label=_("Char WPM:")), 0, wx.ALIGN_CENTER_VERTICAL)
        self.spin_char_wpm = wx.SpinCtrl(self, min=MIN_WPM, max=MAX_WPM, initial=cfg.wpm_char)
        radio_grid.Add(self.spin_char_wpm)

        # Translators: Label for Farnsworth effective speed WPM spinner
        radio_grid.Add(wx.StaticText(self, label=_("Farnsworth WPM:")), 0, wx.ALIGN_CENTER_VERTICAL)
        self.spin_farn_wpm = wx.SpinCtrl(
            self,
            min=MIN_WPM,
            max=MAX_WPM,
            initial=cfg.wpm_farnsworth,
        )
        radio_grid.Add(self.spin_farn_wpm)

        # Translators: Label for Morse tone frequency spinner in Hertz
        radio_grid.Add(wx.StaticText(self, label=_("Tone (Hz):")), 0, wx.ALIGN_CENTER_VERTICAL)
        self.spin_freq = wx.SpinCtrl(
            self,
            min=MIN_FREQ_HZ,
            max=MAX_FREQ_HZ,
            initial=cfg.frequency,
        )
        radio_grid.Add(self.spin_freq)

        # Translators: Label for audio volume percentage spinner
        radio_grid.Add(wx.StaticText(self, label=_("Volume (%):")), 0, wx.ALIGN_CENTER_VERTICAL)
        self.spin_volume = wx.SpinCtrl(self, min=MIN_VOLUME, max=MAX_VOLUME, initial=cfg.volume)
        radio_grid.Add(self.spin_volume)

        # Translators: Label for background QRN noise percentage spinner
        radio_grid.Add(wx.StaticText(self, label=_("QRN / Noise (%):")), 0, wx.ALIGN_CENTER_VERTICAL)
        self.spin_noise = wx.SpinCtrl(
            self,
            min=MIN_NOISE,
            max=MAX_NOISE,
            initial=cfg.noise_level,
        )
        radio_grid.Add(self.spin_noise)

        # Translators: Checkbox enabling QSB fading
        self.chk_qsb = wx.CheckBox(self, label=_("QSB fading"))
        self.chk_qsb.SetValue(cfg.qsb_enabled)
        radio_grid.Add(self.chk_qsb, 0, wx.ALIGN_CENTER_VERTICAL)

        # Translators: Label for QSB fading period in seconds
        radio_grid.Add(wx.StaticText(self, label=_("QSB period (s):")), 0, wx.ALIGN_CENTER_VERTICAL)
        self.spin_qsb_period = wx.SpinCtrl(
            self,
            min=int(MIN_QSB_PERIOD_SEC),
            max=int(MAX_QSB_PERIOD_SEC),
            initial=int(round(cfg.qsb_period_sec)),
        )
        radio_grid.Add(self.spin_qsb_period)

        # Translators: Button to toggle poor HF band conditions (40% QRN + QSB)
        self.btn_poor_cond = wx.Button(self, label=_("Poor &Conditions"))
        self.btn_poor_cond.Bind(wx.EVT_BUTTON, self.on_toggle_poor_conditions)
        radio_grid.Add(self.btn_poor_cond)
        helper.addItem(radio_grid)

        speed_sizer = wx.BoxSizer(wx.HORIZONTAL)
        # Translators: Quick button to decrease character WPM by 2
        self.btn_wpm_down = wx.Button(self, label=_("WPM &Down (F7)"))
        self.btn_wpm_down.Bind(wx.EVT_BUTTON, self.on_wpm_down)
        speed_sizer.Add(self.btn_wpm_down, 0, wx.RIGHT, 8)

        # Translators: Quick button to increase character WPM by 2
        self.btn_wpm_up = wx.Button(self, label=_("WPM &Up (F8)"))
        self.btn_wpm_up.Bind(wx.EVT_BUTTON, self.on_wpm_up)
        speed_sizer.Add(self.btn_wpm_up, 0)
        helper.addItem(speed_sizer)

        # --- Section 6: Playback, Export, Stats, Settings, Help, Close ---
        action_sizer = wx.BoxSizer(wx.HORIZONTAL)

        # Translators: Button to start Morse audio playback
        self.btn_play = wx.Button(self, label=_("&Play (F5)"))
        self.btn_play.Bind(wx.EVT_BUTTON, self.on_play)
        action_sizer.Add(self.btn_play, 0, wx.RIGHT, 6)

        # Translators: Button to stop Morse audio playback
        self.btn_stop = wx.Button(self, label=_("St&op (F6)"))
        self.btn_stop.Bind(wx.EVT_BUTTON, self.on_stop)
        action_sizer.Add(self.btn_stop, 0, wx.RIGHT, 6)

        # Translators: Button to export Morse audio to a WAV file
        self.btn_export_wav = wx.Button(self, label=_("&Export WAV..."))
        self.btn_export_wav.Bind(wx.EVT_BUTTON, self.on_export_wav)
        action_sizer.Add(self.btn_export_wav, 0, wx.RIGHT, 6)

        # Translators: Button to view recent CW training statistics
        self.btn_stats = wx.Button(self, label=_("S&tatistics..."))
        self.btn_stats.Bind(wx.EVT_BUTTON, self.on_open_stats)
        action_sizer.Add(self.btn_stats, 0, wx.RIGHT, 6)

        # Translators: Button to open CW Master Pro settings in NVDA Settings
        self.btn_settings = wx.Button(self, label=_("Settin&gs..."))
        self.btn_settings.Bind(wx.EVT_BUTTON, self.on_open_settings)
        action_sizer.Add(self.btn_settings, 0, wx.RIGHT, 6)

        # Translators: Button to open the CW Master Pro help documentation
        self.btn_help = wx.Button(self, label=_("&Help (F1)"))
        self.btn_help.Bind(wx.EVT_BUTTON, self.on_help)
        action_sizer.Add(self.btn_help, 0, wx.RIGHT, 6)

        # Translators: Button to close the CW Master Pro window
        self.btn_close = wx.Button(self, wx.ID_CLOSE, label=_("Cl&ose"))
        self.btn_close.Bind(wx.EVT_BUTTON, lambda _e: self.Close())
        action_sizer.Add(self.btn_close, 0)

        helper.addItem(action_sizer)

        outer_sizer.Add(helper.sizer, 1, wx.EXPAND | wx.ALL, guiHelper.BORDER_FOR_DIALOGS)
        self.SetSizerAndFit(outer_sizer)
        self.CenterOnScreen()

        self._update_koch_label()
        self._apply_mask_display()

    # --- Helpers ---

    def _current_mode(self) -> str:
        sel = self.choice_mode.GetSelection()
        if 0 <= sel < len(_MODE_KEYS):
            return _MODE_KEYS[sel]
        return "transmit"

    def _current_charset(self) -> str:
        sel = self.choice_charset.GetSelection()
        if 0 <= sel < len(CHARSET_CHOICES):
            return CHARSET_CHOICES[sel]
        return "letters"

    def _is_masked_active(self) -> bool:
        return bool(self.chk_mask.GetValue()) and self._current_mode() in ("receive", "koch")

    def _set_source_text(self, text: str) -> None:
        self._active_text = text
        self._apply_mask_display()

    def _get_source_text(self) -> str:
        if self._is_masked_active():
            return self._active_text
        return self.text_ctrl.GetValue()

    def _on_source_text_edited(self, evt: wx.CommandEvent) -> None:
        if not self._is_masked_active():
            self._active_text = self.text_ctrl.GetValue()
        evt.Skip()

    def _apply_mask_display(self) -> None:
        masked = self._is_masked_active()
        if masked:
            # Translators: Placeholder shown in source text field during blind copy mode
            placeholder = _("[Hidden in blind copy mode]") if self._active_text else ""
            if hasattr(self.text_ctrl, "ChangeValue"):
                self.text_ctrl.ChangeValue(placeholder)
            else:
                self.text_ctrl.SetValue(placeholder)
            if hasattr(self.text_ctrl, "SetEditable"):
                self.text_ctrl.SetEditable(False)
        else:
            if hasattr(self.text_ctrl, "SetEditable"):
                self.text_ctrl.SetEditable(True)
            if hasattr(self.text_ctrl, "ChangeValue"):
                self.text_ctrl.ChangeValue(self._active_text)
            else:
                self.text_ctrl.SetValue(self._active_text)

    def _update_koch_label(self) -> None:
        lesson = self._koch_man.current_lesson
        chars = self._koch_man.format_lesson_chars(lesson)
        best = self._koch_man.get_best_score(lesson)
        # Translators: Koch lesson status indicator showing lesson number, characters, and best score
        self.lbl_koch_status.SetLabel(
            _("Lesson {lesson}/{max_lesson}: {chars} (Best: {best:.0f}%)").format(
                lesson=lesson,
                max_lesson=MAX_KOCH_LESSON,
                chars=chars,
                best=best,
            )
        )

    def _collect_app_config(self) -> AppConfig:
        mode = self._current_mode()
        if mode not in VALID_MODES:
            mode = "transmit"
        return AppConfig(
            wpm_char=self.spin_char_wpm.GetValue(),
            wpm_farnsworth=self.spin_farn_wpm.GetValue(),
            frequency=self.spin_freq.GetValue(),
            noise_level=self.spin_noise.GetValue(),
            qsb_enabled=self.chk_qsb.GetValue(),
            qsb_period_sec=float(self.spin_qsb_period.GetValue()),
            volume=self.spin_volume.GetValue(),
            mode=mode,
            group_size=self.spin_group_size.GetValue(),
            group_count=self.spin_group_count.GetValue(),
            charset=self._current_charset(),
            callsign=self._callsign,
            contest_serial=self._contest_serial,
            include_contest_serial=self.chk_contest_serial.GetValue(),
            mask_receive_text=self.chk_mask.GetValue(),
            koch_lesson=self._koch_man.current_lesson,
        )

    def _get_cw_config(self) -> CWConfig:
        return self._collect_app_config().to_cw_config()

    def _persist_config(self) -> None:
        try:
            self._config_man.save_config(self._collect_app_config(), notify=False)
        except Exception:
            log.error("CW Master: failed to persist trainer config", exc_info=True)

    def _on_external_config_change(self, cfg: AppConfig) -> None:
        if self._closing:
            return
        self._callsign = cfg.callsign
        self._contest_serial = cfg.contest_serial
        wx.CallAfter(self._sync_from_config, cfg)

    def _sync_from_config(self, cfg: AppConfig) -> None:
        if self._closing:
            return
        try:
            self.spin_char_wpm.SetValue(cfg.wpm_char)
            self.spin_farn_wpm.SetValue(cfg.wpm_farnsworth)
            self.spin_freq.SetValue(cfg.frequency)
            self.spin_volume.SetValue(cfg.volume)
            self.spin_noise.SetValue(cfg.noise_level)
            self.chk_qsb.SetValue(cfg.qsb_enabled)
            self.spin_qsb_period.SetValue(int(round(cfg.qsb_period_sec)))
            self.spin_group_count.SetValue(cfg.group_count)
            self.spin_group_size.SetValue(cfg.group_size)
            if cfg.charset in CHARSET_CHOICES:
                self.choice_charset.SetSelection(CHARSET_CHOICES.index(cfg.charset))
            self.chk_mask.SetValue(cfg.mask_receive_text)
            self._apply_mask_display()
        except Exception:
            log.debug("CW Master: ignored sync while dialog closing", exc_info=True)

    # --- Keyboard Shortcuts (Never ShowModal inside EVT_CHAR_HOOK!) ---

    def on_char_hook(self, evt: wx.KeyEvent) -> None:
        key = evt.GetKeyCode()
        ctrl = evt.ControlDown()
        alt = evt.AltDown()
        shift = evt.ShiftDown()

        if key == wx.WXK_F5 and not ctrl and not alt:
            wx.CallAfter(self.on_play, None)
            return
        if key == wx.WXK_F6 and not ctrl and not alt:
            wx.CallAfter(self.on_stop, None)
            return
        if key == wx.WXK_F7 and not ctrl and not alt:
            wx.CallAfter(self.on_wpm_down, None)
            return
        if key == wx.WXK_F8 and not ctrl and not alt:
            wx.CallAfter(self.on_wpm_up, None)
            return
        if key == wx.WXK_F1 and not ctrl and not alt:
            wx.CallAfter(self.on_help, None)
            return
        if ctrl and not alt and not shift and key in (ord("S"), ord("s")):
            wx.CallAfter(self.on_save_preset, None)
            return
        if ctrl and not alt and not shift and key in (ord("G"), ord("g")):
            wx.CallAfter(self.on_gen_groups, None)
            return
        if key == wx.WXK_ESCAPE and not ctrl and not alt:
            wx.CallAfter(self.Close)
            return

        evt.Skip()

    # --- Mode & Mask Handlers ---

    def on_mode_changed(self, _evt: Optional[wx.CommandEvent]) -> None:
        if hasattr(self.text_ctrl, "IsEditable") and self.text_ctrl.IsEditable():
            self._active_text = self.text_ctrl.GetValue()
        mode = self._current_mode()
        if mode == "koch":
            self.choice_charset.SetSelection(CHARSET_CHOICES.index("koch"))
        self._apply_mask_display()
        labels = _mode_display_labels()
        sel = _MODE_KEYS.index(mode)
        # Translators: Spoken announcement when switching training mode
        ui.message(_("Mode: {mode}.").format(mode=labels[sel]))

    def on_mask_toggled(self, _evt: Optional[wx.CommandEvent]) -> None:
        if hasattr(self.text_ctrl, "IsEditable") and self.text_ctrl.IsEditable():
            self._active_text = self.text_ctrl.GetValue()
        self._apply_mask_display()
        if self.chk_mask.GetValue():
            # Translators: Spoken when blind copy mode is turned on
            ui.message(_("Blind copy enabled. Transmitted text hidden in receive and Koch modes."))
        else:
            # Translators: Spoken when blind copy mode is turned off
            ui.message(_("Blind copy disabled. Transmitted text visible."))

    # --- Generators & Presets ---

    def on_gen_groups(self, _evt: Optional[wx.CommandEvent]) -> None:
        count = self.spin_group_count.GetValue()
        size = self.spin_group_size.GetValue()
        charset = "koch" if self._current_mode() == "koch" else self._current_charset()
        text = generate_groups(
            group_count=count,
            group_size=size,
            charset=charset,
            koch_lesson=self._koch_man.current_lesson,
        )
        self._set_source_text(text)
        self.answer_ctrl.SetValue("")
        # Translators: Spoken announcement after generating random Morse practice groups
        ui.message(
            _("Generated {count} groups of {size} characters.").format(
                count=count,
                size=size,
            )
        )
        if self._is_masked_active():
            self.answer_ctrl.SetFocus()
        else:
            self.text_ctrl.SetFocus()

    def on_gen_qso(self, _evt: Optional[wx.CommandEvent]) -> None:
        include_serial = self.chk_contest_serial.GetValue()
        result = generate_qso(
            user_callsign=self._callsign,
            include_serial=include_serial,
            serial_number=self._contest_serial,
        )
        self._contest_serial = result.next_serial
        self._set_source_text(result.text)
        self.answer_ctrl.SetValue("")
        if result.is_contest and result.serial_used is not None:
            # Translators: Spoken after generating a contest QSO with serial number
            ui.message(
                _("Contest QSO generated with serial {serial:03d}.").format(
                    serial=result.serial_used
                )
            )
        else:
            # Translators: Spoken after generating a standard practice QSO
            ui.message(_("Practice QSO generated with {callsign}.").format(callsign=result.dx_callsign))
        self._persist_config()
        if self._is_masked_active():
            self.answer_ctrl.SetFocus()
        else:
            self.text_ctrl.SetFocus()

    def on_save_preset(self, _evt: Optional[wx.CommandEvent]) -> None:
        text = self._get_source_text().strip()
        if not text:
            # Translators: Spoken when attempting to save an empty text preset
            ui.message(_("There is no text to save."))
            return

        # Translators: Prompt asking for a name when saving a CW text preset
        dlg = wx.TextEntryDialog(self, _("Preset name:"), _("Save CW Preset"))
        try:
            if dlg.ShowModal() == wx.ID_OK:
                name = dlg.GetValue().strip()
                if not name:
                    # Translators: Spoken when the user submits a blank preset name
                    ui.message(_("Preset name cannot be empty."))
                    return
                if self._preset_man.save_preset(name, text):
                    # Translators: Spoken after successfully saving a preset
                    ui.message(_("Preset '{name}' saved.").format(name=name))
                else:
                    # Translators: Spoken when saving a preset fails or disk write is blocked
                    ui.message(_("Could not save preset."))
        finally:
            dlg.Destroy()

    def on_manage_presets(self, _evt: Optional[wx.CommandEvent]) -> None:
        presets = self._preset_man.load_presets()
        if not presets:
            # Translators: Spoken when no saved presets exist
            ui.message(_("No saved presets found."))
            return

        dlg = PresetsDialog(self, self._preset_man)
        try:
            if dlg.ShowModal() == wx.ID_OK and dlg.selected_text is not None:
                self._set_source_text(dlg.selected_text)
                # Translators: Spoken after loading a saved preset
                ui.message(_("Preset '{name}' loaded.").format(name=dlg.selected_name or ""))
                if self._is_masked_active():
                    self.answer_ctrl.SetFocus()
                else:
                    self.text_ctrl.SetFocus()
        finally:
            dlg.Destroy()

    # --- Koch & Receive Evaluation ---

    def on_koch_start(self, _evt: Optional[wx.CommandEvent]) -> None:
        self.stop_playback(announce=False)
        self.choice_mode.SetSelection(_MODE_KEYS.index("koch"))
        self.choice_charset.SetSelection(CHARSET_CHOICES.index("koch"))
        lesson = self._koch_man.current_lesson
        chars = self._koch_man.format_lesson_chars(lesson)
        text = self._koch_man.generate_lesson_text(
            lesson,
            group_count=self.spin_group_count.GetValue(),
            group_size=self.spin_group_size.GetValue(),
        )
        self._set_source_text(text)
        self.answer_ctrl.SetValue("")
        self._update_koch_label()
        self.answer_ctrl.SetFocus()
        # Translators: Spoken announcement when starting a Koch lesson
        ui.message(_("Lesson {lesson}: {chars}").format(lesson=lesson, chars=chars))
        self.on_play(None, announce_start=False)

    def on_koch_next(self, _evt: Optional[wx.CommandEvent]) -> None:
        new_lesson, advanced = self._koch_man.advance_lesson()
        self._update_koch_label()
        self._persist_config()
        chars = self._koch_man.format_lesson_chars(new_lesson)
        if advanced:
            # Translators: Spoken when advancing to the next Koch lesson
            ui.message(_("Lesson {lesson}: {chars}").format(lesson=new_lesson, chars=chars))
        else:
            # Translators: Spoken when already at the final Koch lesson
            ui.message(
                _("Already on the final lesson {lesson}: {chars}").format(
                    lesson=new_lesson,
                    chars=chars,
                )
            )

    def on_koch_prev(self, _evt: Optional[wx.CommandEvent]) -> None:
        cur = self._koch_man.current_lesson
        if cur <= MIN_KOCH_LESSON:
            chars = self._koch_man.format_lesson_chars(cur)
            # Translators: Spoken when already on Koch Lesson 1
            ui.message(_("Already on lesson {lesson}: {chars}").format(lesson=cur, chars=chars))
            return
        new_lesson = self._koch_man.set_lesson(cur - 1)
        self._update_koch_label()
        self._persist_config()
        chars = self._koch_man.format_lesson_chars(new_lesson)
        # Translators: Spoken when stepping back to a previous Koch lesson
        ui.message(_("Lesson {lesson}: {chars}").format(lesson=new_lesson, chars=chars))

    def on_check_answer(self, _evt: Optional[wx.CommandEvent]) -> None:
        expected = self._get_source_text().strip()
        if not expected:
            # Translators: Spoken when checking an answer without any transmitted text
            ui.message(_("Generate or enter text before checking your answer."))
            return

        received = self.answer_ctrl.GetValue().strip()
        mode = self._current_mode()
        wpm_char = self.spin_char_wpm.GetValue()
        wpm_farn = self.spin_farn_wpm.GetValue()

        if mode == "koch":
            attempt = self._koch_man.evaluate_attempt(expected, received, auto_advance=False)
            ev = attempt.evaluation
            self._update_koch_label()
            self._stats_man.record_session(
                mode="koch",
                wpm_char=wpm_char,
                wpm_farnsworth=wpm_farn,
                duration_sec=self._last_played_duration_sec,
                accuracy_pct=ev.accuracy_pct,
                correct_chars=ev.correct,
                total_chars=ev.total,
                lesson=attempt.lesson,
            )
            if attempt.passed and attempt.can_advance:
                # Translators: Spoken Koch result when the operator passes (>= 90%)
                ui.message(
                    _(
                        "You copied {correct} of {total} characters correctly, {pct:.0f} percent. "
                        "Lesson {lesson} passed! You may advance to lesson {next_lesson}."
                    ).format(
                        correct=ev.correct,
                        total=ev.total,
                        pct=ev.accuracy_pct,
                        lesson=attempt.lesson,
                        next_lesson=attempt.next_lesson,
                    )
                )
            elif attempt.passed:
                # Translators: Spoken Koch result when passing the final lesson
                ui.message(
                    _(
                        "You copied {correct} of {total} characters correctly, {pct:.0f} percent. "
                        "Final lesson {lesson} mastered!"
                    ).format(
                        correct=ev.correct,
                        total=ev.total,
                        pct=ev.accuracy_pct,
                        lesson=attempt.lesson,
                    )
                )
            else:
                # Translators: Spoken Koch result when below the 90% advancement threshold
                ui.message(
                    _(
                        "You copied {correct} of {total} characters correctly, {pct:.0f} percent. "
                        "Reach 90 percent to advance."
                    ).format(
                        correct=ev.correct,
                        total=ev.total,
                        pct=ev.accuracy_pct,
                    )
                )
            return

        ev = evaluate_copy(expected, received)
        self._stats_man.record_session(
            mode="receive",
            wpm_char=wpm_char,
            wpm_farnsworth=wpm_farn,
            duration_sec=self._last_played_duration_sec,
            accuracy_pct=ev.accuracy_pct,
            correct_chars=ev.correct,
            total_chars=ev.total,
        )
        # Translators: Spoken Receive mode accuracy report
        ui.message(
            _("You copied {correct} of {total} characters correctly, {pct:.0f} percent.").format(
                correct=ev.correct,
                total=ev.total,
                pct=ev.accuracy_pct,
            )
        )

    # --- Radio Speed & Band Condition Quick Controls ---

    def on_wpm_up(self, _evt: Optional[wx.CommandEvent]) -> None:
        new_wpm = min(MAX_WPM, self.spin_char_wpm.GetValue() + 2)
        self.spin_char_wpm.SetValue(new_wpm)
        # Translators: Spoken when increasing character speed WPM
        ui.message(_("{wpm} WPM.").format(wpm=new_wpm))

    def on_wpm_down(self, _evt: Optional[wx.CommandEvent]) -> None:
        new_wpm = max(MIN_WPM, self.spin_char_wpm.GetValue() - 2)
        self.spin_char_wpm.SetValue(new_wpm)
        # Translators: Spoken when decreasing character speed WPM
        ui.message(_("{wpm} WPM.").format(wpm=new_wpm))

    def on_toggle_poor_conditions(self, _evt: Optional[wx.CommandEvent]) -> None:
        if self.spin_noise.GetValue() >= _POOR_CONDITIONS_NOISE and self.chk_qsb.GetValue():
            self.spin_noise.SetValue(0)
            self.chk_qsb.SetValue(False)
            # Translators: Spoken when resetting poor HF band conditions back to clean signal
            ui.message(_("Clean band conditions restored: QRN 0 percent, QSB off."))
        else:
            self.spin_noise.SetValue(_POOR_CONDITIONS_NOISE)
            self.chk_qsb.SetValue(True)
            # Translators: Spoken when enabling simulated poor HF band conditions
            ui.message(
                _("Poor band conditions enabled: QRN {noise} percent and QSB fading on.").format(
                    noise=_POOR_CONDITIONS_NOISE
                )
            )

    # --- Audio Playback & Streaming WAV Export ---

    def on_play(self, _evt: Optional[wx.CommandEvent], *, announce_start: bool = True) -> None:
        text = self._get_source_text().strip()
        if not text:
            # Translators: Spoken when clicking Play with empty text
            ui.message(_("Enter or generate text first."))
            return

        with self._state_lock:
            if self._is_playing:
                # Translators: Spoken when Play is pressed while audio is already playing
                ui.message(_("Playback is already in progress. Press F6 to stop."))
                return
            self._is_playing = True
            self._playback_token += 1
            token = self._playback_token
            cancel_event = threading.Event()
            self._cancel_event = cancel_event

        cfg = self._get_cw_config()
        mode = self._current_mode()
        lead_in = _RX_LEAD_IN_MS if mode in ("receive", "koch") else 0.0

        t = threading.Thread(
            target=self._worker_play,
            args=(token, cfg, text, mode, lead_in, cancel_event, announce_start),
            daemon=True,
        )
        with self._state_lock:
            self._worker_threads = [th for th in self._worker_threads if th.is_alive()]
            self._worker_threads.append(t)
        t.start()

    def _worker_play(
        self,
        token: int,
        cfg: CWConfig,
        text: str,
        mode: str,
        lead_in_ms: float,
        cancel_event: threading.Event,
        announce_start: bool = True,
    ) -> None:
        try:
            synth = MorseSynthesizer(cfg)
            dur_sec = synth.duration_ms(text) / 1000.0
            raw_data = synth.text_to_wave(text, cancel_event=cancel_event, lead_in_ms=lead_in_ms)
            if cancel_event.is_set():
                return
            with self._state_lock:
                if token != self._playback_token or self._closing:
                    return
                self._last_played_duration_sec = dur_sec
            wx.CallAfter(self._main_thread_play, token, raw_data, dur_sec, cfg, mode, announce_start)
        except Exception:
            log.error("CW Master: audio synthesis failed", exc_info=True)
            with self._state_lock:
                if token == self._playback_token:
                    self._is_playing = False
            # Translators: Spoken when audio generation encounters an error
            wx.CallAfter(ui.message, _("Error generating Morse audio."))

    def _main_thread_play(
        self,
        token: int,
        wave_data: bytes,
        dur_sec: float,
        cfg: CWConfig,
        mode: str,
        announce_start: bool = True,
    ) -> None:
        with self._state_lock:
            if token != self._playback_token or self._closing:
                return
            player = self.wave_player

        if not wave_data or player is None:
            with self._state_lock:
                if token == self._playback_token:
                    self._is_playing = False
            # Translators: Spoken when input text contains no valid Morse symbols
            ui.message(_("No transmittable Morse characters found."))
            return

        try:
            player.stop()
            if announce_start:
                # Translators: Spoken right as Morse audio transmission starts
                ui.message(_("Transmitting ({seconds:.1f} seconds).").format(seconds=dur_sec))

            def _on_done() -> None:
                wx.CallAfter(self._on_playback_finished, token, dur_sec, cfg, mode)

            try:
                player.feed(wave_data, onDone=_on_done)
            except TypeError:
                player.feed(wave_data)
                self._on_playback_finished(token, dur_sec, cfg, mode)
        except Exception:
            log.error("CW Master: audio playback failed", exc_info=True)
            with self._state_lock:
                if token == self._playback_token:
                    self._is_playing = False
            # Translators: Spoken when playing Morse audio fails
            ui.message(_("Audio playback failed."))

    def _on_playback_finished(
        self,
        token: int,
        dur_sec: float,
        cfg: CWConfig,
        mode: str,
    ) -> None:
        with self._state_lock:
            if token != self._playback_token:
                return
            self._is_playing = False

        if mode == "transmit" and dur_sec > 0.0:
            self._stats_man.record_session(
                mode="transmit",
                wpm_char=cfg.wpm_char,
                wpm_farnsworth=cfg.wpm_farnsworth,
                duration_sec=dur_sec,
            )

    def on_stop(self, _evt: Optional[wx.CommandEvent]) -> None:
        self.stop_playback(announce=True)

    def stop_playback(self, *, announce: bool = False) -> None:
        """Cancel any active synthesis thread and halt audio playback immediately."""
        with self._state_lock:
            self._playback_token += 1
            self._cancel_event.set()
            self._is_playing = False
            player = self.wave_player

        if player is not None:
            try:
                player.stop()
            except Exception:
                log.debug("CW Master: wave_player.stop failed", exc_info=True)

        if announce:
            # Translators: Spoken when Morse playback is stopped by the user
            ui.message(_("Stopped."))

    def on_export_wav(self, _evt: Optional[wx.CommandEvent]) -> None:
        if isRunningOnSecureDesktop():
            # Translators: Spoken when attempting file export on Windows secure desktop
            ui.message(_("File export is disabled on the secure desktop."))
            return

        text = self._get_source_text().strip()
        if not text:
            # Translators: Spoken when attempting to export WAV with no text
            ui.message(_("Enter or generate text before exporting WAV."))
            return

        with self._state_lock:
            if self._is_exporting:
                # Translators: Spoken when WAV export is already running
                ui.message(_("A WAV export is already in progress."))
                return

        # Translators: Title of Save WAV file dialog
        with wx.FileDialog(
            self,
            _("Export CW Audio as WAV"),
            wildcard="WAV files (*.wav)|*.wav",
            style=wx.FD_SAVE | wx.FD_OVERWRITE_PROMPT,
        ) as file_dlg:
            if file_dlg.ShowModal() == wx.ID_CANCEL:
                return
            pathname = file_dlg.GetPath()

        cfg = self._get_cw_config()
        with self._state_lock:
            self._is_exporting = True
            export_cancel = threading.Event()
            self._export_cancel_event = export_cancel

        # Translators: Spoken when starting streaming WAV rendering
        ui.message(_("Exporting WAV file..."))
        t = threading.Thread(
            target=self._worker_export_wav,
            args=(cfg, text, pathname, export_cancel),
            daemon=True,
        )
        with self._state_lock:
            self._worker_threads.append(t)
        t.start()

    def _worker_export_wav(
        self,
        cfg: CWConfig,
        text: str,
        filepath: str,
        cancel_event: threading.Event,
    ) -> None:
        try:
            synth = MorseSynthesizer(cfg)
            written = synth.render_wav_file(text, filepath, cancel_event=cancel_event)
            if cancel_event.is_set():
                return
            if written > 0:
                # Translators: Spoken after successfully exporting a WAV file
                wx.CallAfter(ui.message, _("WAV file exported successfully."))
            else:
                # Translators: Spoken when text had no valid Morse characters to export
                wx.CallAfter(ui.message, _("No valid Morse characters to export."))
        except Exception:
            log.error("CW Master: WAV export failed", exc_info=True)
            # Translators: Spoken when exporting a WAV file fails
            wx.CallAfter(ui.message, _("Failed to export WAV file."))
        finally:
            with self._state_lock:
                self._is_exporting = False

    # --- Secondary Dialogs & Help ---

    def on_open_stats(self, _evt: Optional[wx.CommandEvent]) -> None:
        dlg = StatisticsDialog(self, self._stats_man)
        try:
            dlg.ShowModal()
        finally:
            dlg.Destroy()

    def on_open_settings(self, _evt: Optional[wx.CommandEvent]) -> None:
        self._persist_config()
        try:
            gui.mainFrame.popupSettingsDialog(
                settingsDialogs.NVDASettingsDialog,
                CWMasterSettingsPanel,
            )
        except Exception:
            log.error("CW Master: failed opening NVDA Settings panel", exc_info=True)
            # Translators: Spoken if NVDA Settings could not be opened
            ui.message(_("Could not open CW Master Pro settings."))

    def on_help(self, _evt: Optional[wx.CommandEvent]) -> None:
        if isRunningOnSecureDesktop():
            # Translators: Spoken when help cannot be opened on Windows secure desktop
            ui.message(_("Help documentation is unavailable on the secure desktop."))
            return

        doc_path = resolve_help_doc_path()
        if doc_path is None:
            # Translators: Spoken when the localized help manual has not been generated yet
            ui.message(_("Help documentation is not installed yet."))
            return

        try:
            startfile = getattr(os, "startfile", None)
            if callable(startfile):
                startfile(str(doc_path))
                # Translators: Spoken when opening the help documentation in browser
                ui.message(_("Opening CW Master Pro documentation."))
            else:
                # Translators: Spoken if the platform cannot launch help files directly
                ui.message(_("Help file located at {path}.").format(path=str(doc_path)))
        except Exception:
            log.error("CW Master: failed opening help documentation", exc_info=True)
            # Translators: Spoken when opening the help file fails
            ui.message(_("Could not open help documentation."))

    # --- Lifecycle & Teardown ---

    def shutdown_and_close(self) -> None:
        """Stop all activity, persist preferences, and release resources."""
        with self._state_lock:
            if self._closing:
                return
            self._closing = True
            self._export_cancel_event.set()

        self.stop_playback(announce=False)
        self._persist_config()
        self._config_man.remove_change_listener(self._on_external_config_change)

        with self._state_lock:
            threads = list(self._worker_threads)
            self._worker_threads.clear()
        for t in threads:
            if t.is_alive():
                t.join(timeout=1.0)

        if self._owns_player and self.wave_player is not None:
            try:
                self.wave_player.close()
            except Exception:
                log.debug("CW Master: error closing WavePlayer", exc_info=True)
            self.wave_player = None

        if self._on_closed_cb is not None:
            cb = self._on_closed_cb
            self._on_closed_cb = None
            try:
                cb()
            except Exception:
                log.debug("CW Master: on_closed callback error", exc_info=True)

    def on_close(self, _evt: wx.CloseEvent) -> None:
        self.shutdown_and_close()
        self.Destroy()
