"""Headless NVDA runtime stubs and fixtures for CW Master Pro pytest suite."""

from __future__ import annotations

import logging
import sys
import tempfile
import types
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
ADDON_DIR = REPO_ROOT / "addon"
if str(ADDON_DIR) not in sys.path:
    sys.path.insert(0, str(ADDON_DIR))
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))


def _install_nvda_stubs() -> None:
    """Install lightweight NVDA and wxPython stubs so all add-on modules run in pytest."""
    # 1. logHandler
    log_mod = types.ModuleType("logHandler")
    log_mod.log = logging.getLogger("cwMaster.test")  # type: ignore[attr-defined]
    sys.modules.setdefault("logHandler", log_mod)

    # 2. globalVars
    gv_mod = types.ModuleType("globalVars")
    default_cfg_dir = tempfile.mkdtemp(prefix="cwmaster_test_cfg_")
    gv_mod.appArgs = types.SimpleNamespace(configPath=default_cfg_dir, secure=False)  # type: ignore[attr-defined]
    sys.modules.setdefault("globalVars", gv_mod)

    # 3. NVDAState
    state_mod = types.ModuleType("NVDAState")
    state_mod._allow_disk = True  # type: ignore[attr-defined]
    state_mod.shouldWriteToDisk = lambda: state_mod._allow_disk  # type: ignore[attr-defined]
    sys.modules.setdefault("NVDAState", state_mod)

    # 4. utils.security
    utils_mod = types.ModuleType("utils")
    sec_mod = types.ModuleType("utils.security")
    sec_mod._secure_desktop = False  # type: ignore[attr-defined]
    sec_mod.isRunningOnSecureDesktop = lambda: sec_mod._secure_desktop  # type: ignore[attr-defined]
    utils_mod.security = sec_mod  # type: ignore[attr-defined]
    sys.modules.setdefault("utils", utils_mod)
    sys.modules.setdefault("utils.security", sec_mod)

    # 5. languageHandler
    lh_mod = types.ModuleType("languageHandler")
    lh_mod.getLanguage = lambda: "en"  # type: ignore[attr-defined]
    sys.modules.setdefault("languageHandler", lh_mod)

    # 6. config (conf + spec + post_configProfileSwitch + configSections)
    class _ConfDict(dict):
        def __init__(self) -> None:
            super().__init__()
            self.spec: Dict[str, Any] = {}

        def save(self) -> None:
            pass

    class _Action:
        def __init__(self) -> None:
            self.handlers: List[Callable] = []

        def register(self, cb: Callable) -> None:
            if cb not in self.handlers:
                self.handlers.append(cb)

        def unregister(self, cb: Callable) -> None:
            if cb in self.handlers:
                self.handlers.remove(cb)

        def notify(self) -> None:
            for cb in list(self.handlers):
                cb()

    class _ConfigSections:
        def __init__(self) -> None:
            self.registered: Dict[str, Dict[str, Any]] = {}

        def registerSection(self, name: str, spec: Dict[str, Any], isBaseOnly: bool = False) -> None:
            self.registered[name] = {"spec": dict(spec), "isBaseOnly": isBaseOnly}

        def unregisterSection(self, name: str) -> None:
            self.registered.pop(name, None)

    cfg_mod = types.ModuleType("config")
    cfg_mod.conf = _ConfDict()  # type: ignore[attr-defined]
    cfg_mod.post_configProfileSwitch = _Action()  # type: ignore[attr-defined]
    cfg_mod.configSections = _ConfigSections()  # type: ignore[attr-defined]
    sys.modules.setdefault("config", cfg_mod)

    # 7. addonHandler
    ah_mod = types.ModuleType("addonHandler")

    class _AddonError(Exception):
        pass

    ah_mod.AddonError = _AddonError  # type: ignore[attr-defined]
    ah_mod.initTranslation = lambda: None  # type: ignore[attr-defined]
    sys.modules.setdefault("addonHandler", ah_mod)

    # 8. globalPluginHandler
    gph_mod = types.ModuleType("globalPluginHandler")

    class _GlobalPlugin:
        def __init__(self) -> None:
            pass

        def terminate(self) -> None:
            pass

    gph_mod.GlobalPlugin = _GlobalPlugin  # type: ignore[attr-defined]
    sys.modules.setdefault("globalPluginHandler", gph_mod)

    # 9. scriptHandler
    sh_mod = types.ModuleType("scriptHandler")

    def _script(
        description: str = "",
        category: Optional[str] = None,
        gesture: Optional[str] = None,
        gestures: Optional[List[str]] = None,
        canPropagate: bool = False,
        bypassInputHelp: bool = False,
        allowInSleepMode: bool = False,
        resumeSayAllMode: Optional[int] = None,
        speakOnDemand: bool = False,
    ):
        def _decorator(func):
            func.__doc__ = description
            func.category = category
            func.speakOnDemand = speakOnDemand
            all_gestures: List[str] = []
            if gesture:
                all_gestures.append(gesture)
            if gestures:
                all_gestures.extend(gestures)
            func.gestures = all_gestures
            return func

        return _decorator

    sh_mod.script = _script  # type: ignore[attr-defined]
    sys.modules.setdefault("scriptHandler", sh_mod)

    # 10. ui
    ui_mod = types.ModuleType("ui")
    ui_mod.messages = []  # type: ignore[attr-defined]
    ui_mod.message = lambda text: ui_mod.messages.append(text)  # type: ignore[attr-defined]
    sys.modules.setdefault("ui", ui_mod)

    # 11. nvwave
    nvwave_mod = types.ModuleType("nvwave")
    nvwave_mod.AudioPurpose = types.SimpleNamespace(SPEECH=1, SOUNDS=2)  # type: ignore[attr-defined]

    class _WavePlayer:
        instances: List["_WavePlayer"] = []

        def __init__(
            self,
            channels: int = 1,
            samplesPerSec: int = 44100,
            bitsPerSample: int = 16,
            wantDucking: bool = True,
            purpose: Any = None,
        ) -> None:
            self.channels = channels
            self.samplesPerSec = samplesPerSec
            self.bitsPerSample = bitsPerSample
            self.wantDucking = wantDucking
            self.purpose = purpose
            self.fed_chunks: List[bytes] = []
            self.stop_calls: int = 0
            self.close_calls: int = 0
            self.closed: bool = False
            self.auto_fire_on_done: bool = True
            self.pending_on_done: Optional[Callable[[], None]] = None
            _WavePlayer.instances.append(self)

        def feed(self, data: bytes, size: Optional[int] = None, onDone: Optional[Callable[[], None]] = None) -> None:
            self.fed_chunks.append(data)
            if onDone is not None:
                if self.auto_fire_on_done:
                    onDone()
                else:
                    self.pending_on_done = onDone

        def stop(self) -> None:
            self.stop_calls += 1
            self.pending_on_done = None

        def close(self) -> None:
            self.close_calls += 1
            self.closed = True

    nvwave_mod.WavePlayer = _WavePlayer  # type: ignore[attr-defined]
    sys.modules.setdefault("nvwave", nvwave_mod)

    # 12. wx stateful stubs (enables full headless testing of GUI widgets and dialogs)
    wx_mod = types.ModuleType("wx")

    class _EvtHandler:
        def __init__(self) -> None:
            self._bindings: List[Any] = []

        def Bind(self, event, handler, source=None, id=None) -> None:
            self._bindings.append((event, handler, source, id))

        def Unbind(self, event, source=None, id=None, handler=None) -> bool:
            before = len(self._bindings)
            self._bindings = [
                b for b in self._bindings if not (b[0] == event and (id is None or b[3] == id))
            ]
            return len(self._bindings) < before

    class _Window(_EvtHandler):
        def __init__(self, parent=None, *args, **kwargs) -> None:
            super().__init__()
            self.parent = parent
            self.focused = False
            self.destroyed = False
            self.shown = False

        def SetFocus(self) -> None:
            self.focused = True

        def Raise(self) -> None:
            pass

        def Show(self, show: bool = True) -> None:
            self.shown = show

        def Close(self) -> None:
            for ev, handler, _src, _id in list(self._bindings):
                if ev == wx_mod.EVT_CLOSE:
                    handler(types.SimpleNamespace())
                    return
            self.Destroy()

        def Destroy(self) -> None:
            self.destroyed = True

    class _Dialog(_Window):
        def __init__(self, parent=None, title: str = "", style: int = 0, *args, **kwargs) -> None:
            super().__init__(parent)
            self.title = title
            self.style = style
            self.escape_id = None
            self.modal_result = wx_mod.ID_OK

        def ShowModal(self) -> int:
            return self.modal_result

        def EndModal(self, code: int) -> None:
            self.modal_result = code

        def SetEscapeId(self, item_id: int) -> None:
            self.escape_id = item_id

        def CenterOnScreen(self) -> None:
            pass

        def SetSizer(self, _sizer) -> None:
            pass

        def SetSizerAndFit(self, _sizer) -> None:
            pass

    class _StaticText(_Window):
        def __init__(self, parent=None, label: str = "", *args, **kwargs) -> None:
            super().__init__(parent)
            self._label = label

        def SetLabel(self, label: str) -> None:
            self._label = label

        def GetLabel(self) -> str:
            return self._label

    class _TextCtrl(_Window):
        def __init__(self, parent=None, value: str = "", *args, **kwargs) -> None:
            super().__init__(parent)
            self._value = value
            self._editable = True
            self._hint = ""

        def GetValue(self) -> str:
            return self._value

        def SetValue(self, value: str) -> None:
            self._value = str(value)

        def ChangeValue(self, value: str) -> None:
            self._value = str(value)

        def SetEditable(self, editable: bool) -> None:
            self._editable = bool(editable)

        def IsEditable(self) -> bool:
            return self._editable

        def SetHint(self, hint: str) -> None:
            self._hint = hint

    class _SpinCtrl(_Window):
        def __init__(self, parent=None, min: int = 0, max: int = 100, initial: int = 0, *args, **kwargs) -> None:
            super().__init__(parent)
            self._min = min
            self._max = max
            self._value = initial

        def GetValue(self) -> int:
            return self._value

        def SetValue(self, value: int) -> None:
            self._value = max(self._min, min(self._max, int(value)))

    class _CheckBox(_Window):
        def __init__(self, parent=None, label: str = "", *args, **kwargs) -> None:
            super().__init__(parent)
            self._label = label
            self._value = False

        def GetValue(self) -> bool:
            return self._value

        def SetValue(self, value: bool) -> None:
            self._value = bool(value)

    class _Choice(_Window):
        def __init__(self, parent=None, choices: Optional[List[str]] = None, *args, **kwargs) -> None:
            super().__init__(parent)
            self._choices = list(choices or [])
            self._sel = 0 if self._choices else wx_mod.NOT_FOUND

        def GetSelection(self) -> int:
            return self._sel

        def SetSelection(self, idx: int) -> None:
            self._sel = idx

        def GetString(self, idx: int) -> str:
            return self._choices[idx]

        def GetCount(self) -> int:
            return len(self._choices)

    class _ListBox(_Choice):
        def Delete(self, idx: int) -> None:
            del self._choices[idx]
            if not self._choices:
                self._sel = wx_mod.NOT_FOUND
            elif self._sel >= len(self._choices):
                self._sel = len(self._choices) - 1

    class _ListCtrl(_Window):
        def __init__(self, parent=None, *args, **kwargs) -> None:
            super().__init__(parent)
            self.columns: List[str] = []
            self.rows: List[List[str]] = []

        def InsertColumn(self, col: int, heading: str, width: int = 100) -> None:
            self.columns.append(heading)

        def DeleteAllItems(self) -> None:
            self.rows.clear()

        def InsertItem(self, idx: int, label: str) -> int:
            self.rows.append([label] + [""] * max(0, len(self.columns) - 1))
            return len(self.rows) - 1

        def SetItem(self, row: int, col: int, label: str) -> None:
            while len(self.rows[row]) <= col:
                self.rows[row].append("")
            self.rows[row][col] = label

    class _Button(_Window):
        def __init__(self, parent=None, id: int = -1, label: str = "", *args, **kwargs) -> None:
            super().__init__(parent)
            self._id = id
            self._label = label

    class _Sizer:
        def __init__(self, *args, **kwargs) -> None:
            self.items: List[Any] = []

        def Add(self, item, *args, **kwargs) -> None:
            self.items.append(item)

    class _MenuItem:
        _counter = 200

        def __init__(self, item_id: int, label: str) -> None:
            self._id = item_id if item_id > 0 else self._next_id()
            self.label = label

        @classmethod
        def _next_id(cls) -> int:
            cls._counter += 1
            return cls._counter

        def GetId(self) -> int:
            return self._id

    class _Menu:
        def __init__(self) -> None:
            self.items: List[_MenuItem] = []

        def Append(self, item_id: int, label: str, help_str: str = "") -> _MenuItem:
            mi = _MenuItem(item_id, label)
            self.items.append(mi)
            return mi

        def Remove(self, item: _MenuItem) -> None:
            if item in self.items:
                self.items.remove(item)

    class _TextEntryDialog(_Dialog):
        next_modal_result = 5100
        next_value = ""

        def __init__(self, parent=None, message: str = "", caption: str = "", *args, **kwargs) -> None:
            super().__init__(parent, title=caption)
            self._value = self.next_value
            self.modal_result = self.next_modal_result

        def GetValue(self) -> str:
            return self._value

    class _FileDialog(_Dialog):
        next_modal_result = 5101
        next_path = ""

        def __init__(self, parent=None, message: str = "", *args, **kwargs) -> None:
            super().__init__(parent, title=message)
            self.modal_result = self.next_modal_result
            self._path = self.next_path

        def __enter__(self) -> "_FileDialog":
            return self

        def __exit__(self, *args) -> None:
            self.Destroy()

        def GetPath(self) -> str:
            return self._path

    wx_mod.EvtHandler = _EvtHandler  # type: ignore[attr-defined]
    wx_mod.Window = _Window  # type: ignore[attr-defined]
    wx_mod.Dialog = _Dialog  # type: ignore[attr-defined]
    wx_mod.StaticText = _StaticText  # type: ignore[attr-defined]
    wx_mod.TextCtrl = _TextCtrl  # type: ignore[attr-defined]
    wx_mod.SpinCtrl = _SpinCtrl  # type: ignore[attr-defined]
    wx_mod.CheckBox = _CheckBox  # type: ignore[attr-defined]
    wx_mod.Choice = _Choice  # type: ignore[attr-defined]
    wx_mod.ListBox = _ListBox  # type: ignore[attr-defined]
    wx_mod.ListCtrl = _ListCtrl  # type: ignore[attr-defined]
    wx_mod.Button = _Button  # type: ignore[attr-defined]
    wx_mod.Sizer = _Sizer  # type: ignore[attr-defined]
    wx_mod.BoxSizer = _Sizer  # type: ignore[attr-defined]
    wx_mod.FlexGridSizer = _Sizer  # type: ignore[attr-defined]
    wx_mod.MenuItem = _MenuItem  # type: ignore[attr-defined]
    wx_mod.Menu = _Menu  # type: ignore[attr-defined]
    wx_mod.TextEntryDialog = _TextEntryDialog  # type: ignore[attr-defined]
    wx_mod.FileDialog = _FileDialog  # type: ignore[attr-defined]
    wx_mod.CommandEvent = object  # type: ignore[attr-defined]
    wx_mod.KeyEvent = object  # type: ignore[attr-defined]
    wx_mod.CloseEvent = object  # type: ignore[attr-defined]

    wx_mod.EVT_MENU = "EVT_MENU"  # type: ignore[attr-defined]
    wx_mod.EVT_BUTTON = "EVT_BUTTON"  # type: ignore[attr-defined]
    wx_mod.EVT_CHOICE = "EVT_CHOICE"  # type: ignore[attr-defined]
    wx_mod.EVT_CHECKBOX = "EVT_CHECKBOX"  # type: ignore[attr-defined]
    wx_mod.EVT_TEXT = "EVT_TEXT"  # type: ignore[attr-defined]
    wx_mod.EVT_CHAR_HOOK = "EVT_CHAR_HOOK"  # type: ignore[attr-defined]
    wx_mod.EVT_CLOSE = "EVT_CLOSE"  # type: ignore[attr-defined]

    wx_mod.ID_ANY = -1  # type: ignore[attr-defined]
    wx_mod.ID_OK = 5100  # type: ignore[attr-defined]
    wx_mod.ID_CANCEL = 5101  # type: ignore[attr-defined]
    wx_mod.ID_CLOSE = 5102  # type: ignore[attr-defined]
    wx_mod.NOT_FOUND = -1  # type: ignore[attr-defined]

    wx_mod.VERTICAL = 8  # type: ignore[attr-defined]
    wx_mod.HORIZONTAL = 4  # type: ignore[attr-defined]
    wx_mod.EXPAND = 8192  # type: ignore[attr-defined]
    wx_mod.ALL = 240  # type: ignore[attr-defined]
    wx_mod.RIGHT = 32  # type: ignore[attr-defined]
    wx_mod.ALIGN_CENTER_VERTICAL = 2048  # type: ignore[attr-defined]
    wx_mod.DEFAULT_DIALOG_STYLE = 1  # type: ignore[attr-defined]
    wx_mod.RESIZE_BORDER = 2  # type: ignore[attr-defined]
    wx_mod.MINIMIZE_BOX = 4  # type: ignore[attr-defined]
    wx_mod.TE_MULTILINE = 32  # type: ignore[attr-defined]
    wx_mod.LC_REPORT = 32  # type: ignore[attr-defined]
    wx_mod.LC_SINGLE_SEL = 8192  # type: ignore[attr-defined]
    wx_mod.BORDER_SUNKEN = 32768  # type: ignore[attr-defined]
    wx_mod.FD_SAVE = 2  # type: ignore[attr-defined]
    wx_mod.FD_OVERWRITE_PROMPT = 4  # type: ignore[attr-defined]

    wx_mod.WXK_F1 = 340  # type: ignore[attr-defined]
    wx_mod.WXK_F5 = 344  # type: ignore[attr-defined]
    wx_mod.WXK_F6 = 345  # type: ignore[attr-defined]
    wx_mod.WXK_F7 = 346  # type: ignore[attr-defined]
    wx_mod.WXK_F8 = 347  # type: ignore[attr-defined]
    wx_mod.WXK_ESCAPE = 27  # type: ignore[attr-defined]

    wx_mod._call_after_log = []  # type: ignore[attr-defined]

    def _call_after(fn: Callable, *args, **kwargs) -> None:
        wx_mod._call_after_log.append(fn)  # type: ignore[attr-defined]
        fn(*args, **kwargs)

    wx_mod.CallAfter = _call_after  # type: ignore[attr-defined]
    sys.modules.setdefault("wx", wx_mod)

    # 13. gui, gui.guiHelper, gui.settingsDialogs, gui.message
    gui_mod = types.ModuleType("gui")
    gui_helper_mod = types.ModuleType("gui.guiHelper")
    gui_helper_mod.BORDER_FOR_DIALOGS = 10  # type: ignore[attr-defined]

    class _BoxSizerHelper:
        def __init__(self, parent, orientation=None, sizer=None) -> None:
            self.parent = parent
            self.sizer = sizer if sizer is not None else _Sizer()

        def addItem(self, item, *args, **kwargs):
            self.sizer.Add(item)
            return item

        def addLabeledControl(self, label_text: str, wx_ctrl_cls, *args, **kwargs):
            self.sizer.Add(_StaticText(self.parent, label=label_text))
            ctrl = wx_ctrl_cls(self.parent, *args, **kwargs)
            self.sizer.Add(ctrl)
            return ctrl

    gui_helper_mod.BoxSizerHelper = _BoxSizerHelper  # type: ignore[attr-defined]

    sd_mod = types.ModuleType("gui.settingsDialogs")

    class _SettingsPanel(_Window):
        title = ""

        def makeSettings(self, settingsSizer) -> None:
            pass

        def onSave(self) -> None:
            pass

    class _NVDASettingsDialog:
        categoryClasses: List[type] = []

    sd_mod.SettingsPanel = _SettingsPanel  # type: ignore[attr-defined]
    sd_mod.NVDASettingsDialog = _NVDASettingsDialog  # type: ignore[attr-defined]

    msg_mod = types.ModuleType("gui.message")
    msg_mod.DialogType = types.SimpleNamespace(STANDARD=0, WARNING=1, ERROR=2)  # type: ignore[attr-defined]
    msg_mod.DefaultButtonSet = types.SimpleNamespace(YES_NO=1, OK_CANCEL=2)  # type: ignore[attr-defined]
    msg_mod.ReturnCode = types.SimpleNamespace(OK=1, CANCEL=2, YES=3, NO=4)  # type: ignore[attr-defined]

    class _MessageDialog:
        next_return_code = msg_mod.ReturnCode.YES

        def __init__(self, *args, **kwargs) -> None:
            pass

        def ShowModal(self) -> int:
            return self.next_return_code

        def Destroy(self) -> None:
            pass

    msg_mod.MessageDialog = _MessageDialog  # type: ignore[attr-defined]

    class _SysTrayIcon(_EvtHandler):
        def __init__(self) -> None:
            super().__init__()
            self.toolsMenu = _Menu()

    class _MainFrame:
        def __init__(self) -> None:
            self.sysTrayIcon = _SysTrayIcon()
            self.pre_popup_calls = 0
            self.post_popup_calls = 0
            self.settings_popup_calls: List[Any] = []

        def prePopup(self) -> None:
            self.pre_popup_calls += 1

        def postPopup(self) -> None:
            self.post_popup_calls += 1

        def popupSettingsDialog(self, dlg_cls, panel_cls=None) -> None:
            self.settings_popup_calls.append((dlg_cls, panel_cls))

    gui_mod.mainFrame = _MainFrame()  # type: ignore[attr-defined]
    gui_mod.guiHelper = gui_helper_mod  # type: ignore[attr-defined]
    gui_mod.settingsDialogs = sd_mod  # type: ignore[attr-defined]
    gui_mod.message = msg_mod  # type: ignore[attr-defined]

    sys.modules.setdefault("gui", gui_mod)
    sys.modules.setdefault("gui.guiHelper", gui_helper_mod)
    sys.modules.setdefault("gui.settingsDialogs", sd_mod)
    sys.modules.setdefault("gui.message", msg_mod)


_install_nvda_stubs()


@pytest.fixture
def isolated_nvda_env(tmp_path: Path):
    """Provide an isolated NVDA configPath and clean global stub state per test."""
    import NVDAState
    import config
    import globalVars
    import gui
    import nvwave
    import ui
    import utils.security
    import wx

    old_path = globalVars.appArgs.configPath
    old_disk = NVDAState._allow_disk
    old_sec = utils.security._secure_desktop

    globalVars.appArgs.configPath = str(tmp_path)
    NVDAState._allow_disk = True
    utils.security._secure_desktop = False
    config.conf.clear()
    config.conf.spec.clear()
    config.post_configProfileSwitch.handlers.clear()
    config.configSections.registered.clear()
    ui.messages.clear()
    nvwave.WavePlayer.instances.clear()
    wx._call_after_log.clear()
    gui.mainFrame.sysTrayIcon.toolsMenu.items.clear()
    gui.mainFrame.sysTrayIcon._bindings.clear()
    gui.settingsDialogs.NVDASettingsDialog.categoryClasses.clear()

    yield tmp_path

    globalVars.appArgs.configPath = old_path
    NVDAState._allow_disk = old_disk
    utils.security._secure_desktop = old_sec
