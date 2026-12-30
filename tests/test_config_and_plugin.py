"""Unit tests for ConfigManager, installTasks, GlobalPlugin, GUI dialogs, i18n, and build."""

from __future__ import annotations

import ast
import re
import threading
import time
import types
import zipfile
from pathlib import Path

import pytest

from globalPlugins.cwMaster.core.config import (
    CONFIG_DEFAULTS,
    CONFIG_SECTION,
    CONFIG_SPEC,
    AppConfig,
    ConfigManager,
)
from globalPlugins.cwMaster.core.session import KochManager, PresetManager, StatsManager


class TestConfigPersistenceAndClamping:
    """Verify AppConfig validation, config.conf persistence, and JSON fallback."""

    def test_defaults_and_clamping_bounds(self):
        cfg = AppConfig()
        assert cfg.wpm_char == 20
        assert cfg.wpm_farnsworth == 12
        assert cfg.frequency == 700
        assert cfg.noise_level == 0
        assert cfg.qsb_enabled is False
        assert cfg.volume == 80
        assert cfg.mode == "transmit"
        assert cfg.group_size == 5
        assert cfg.group_count == 20
        assert cfg.callsign == ""

        clamped = AppConfig(
            wpm_char=999,
            wpm_farnsworth=-5,
            frequency=50,
            noise_level=250,
            qsb_period_sec=0.1,
            volume=-10,
            mode="invalid_mode",
            group_size=99,
            group_count=0,
            charset="unknown",
            callsign="  w1aw/p!  ",
            contest_serial=0,
            koch_lesson=99,
        )
        assert clamped.wpm_char == 60
        assert clamped.wpm_farnsworth == 5
        assert clamped.frequency == 300
        assert clamped.noise_level == 100
        assert clamped.qsb_period_sec == 1.0
        assert clamped.volume == 0
        assert clamped.mode == "transmit"
        assert clamped.group_size == 8
        assert clamped.group_count == 1
        assert clamped.charset == "letters"
        assert clamped.callsign == "W1AW/P"
        assert clamped.contest_serial == 1
        assert clamped.koch_lesson == 40

    def test_config_manager_persists_to_nvda_conf_and_json_fallback(self, isolated_nvda_env: Path):
        import config

        cm = ConfigManager(str(isolated_nvda_env))
        assert CONFIG_SECTION in config.conf
        assert CONFIG_SECTION in config.conf.spec

        notified = []
        cm.add_change_listener(lambda c: notified.append(c))

        updated = AppConfig(
            wpm_char=28,
            wpm_farnsworth=18,
            frequency=650,
            noise_level=35,
            qsb_enabled=True,
            qsb_period_sec=8.0,
            volume=75,
            mode="receive",
            group_size=4,
            group_count=15,
            charset="alphanumeric",
            callsign="K1ABC",
            contest_serial=42,
            include_contest_serial=True,
            mask_receive_text=True,
            koch_lesson=7,
        )
        assert cm.save_config(updated) is True
        assert len(notified) == 1
        assert config.conf[CONFIG_SECTION]["wpm_char"] == 28
        assert config.conf[CONFIG_SECTION]["callsign"] == "K1ABC"

        # Simulate reloading into a fresh session with empty config.conf -> hydrates from JSON fallback
        config.conf.clear()
        cm2 = ConfigManager(str(isolated_nvda_env))
        reloaded = cm2.get_config()
        assert reloaded.wpm_char == 28
        assert reloaded.wpm_farnsworth == 18
        assert reloaded.frequency == 650
        assert reloaded.noise_level == 35
        assert reloaded.qsb_enabled is True
        assert reloaded.callsign == "K1ABC"
        assert reloaded.koch_lesson == 7

    def test_config_manager_fallback_when_nvda_conf_unavailable(self, isolated_nvda_env: Path, monkeypatch):
        import globalPlugins.cwMaster.core.config as cfg_mod

        monkeypatch.setattr(cfg_mod, "_get_nvda_config_module", lambda: None)
        cm = ConfigManager(str(isolated_nvda_env))
        assert cm.save_config(AppConfig(wpm_char=32, frequency=800)) is True

        cm2 = ConfigManager(str(isolated_nvda_env))
        got = cm2.get_config()
        assert got.wpm_char == 32
        assert got.frequency == 800


class TestInstallTasksAndPluginLifecycle:
    """Verify installTasks.py and GlobalPlugin lifecycle, gestures, and cleanup."""

    def test_install_tasks_2026_3_and_2026_1_compat_and_data_preservation(self, isolated_nvda_env: Path):
        import config
        import installTasks

        # Create a user preset file to verify onUninstall preserves it
        presets_file = isolated_nvda_env / "cwMaster_presets.json"
        presets_file.write_text('{"MyPreset": "CQ"}', encoding="utf-8")

        installTasks.onInstall()
        assert CONFIG_SECTION in config.configSections.registered
        assert config.configSections.registered[CONFIG_SECTION]["isBaseOnly"] is True

        installTasks.onUninstall()
        assert CONFIG_SECTION not in config.configSections.registered
        # User presets file MUST NOT be deleted silently
        assert presets_file.is_file()

        # NVDA 2026.1 / 2026.2 compatibility when config.configSections does not exist
        saved = config.configSections
        delattr(config, "configSections")
        try:
            installTasks.onInstall()
            installTasks.onUninstall()
        finally:
            config.configSections = saved

    def test_global_plugin_lifecycle_gestures_and_terminate(self, isolated_nvda_env: Path):
        import config
        import gui
        import nvwave
        from gui import settingsDialogs

        from globalPlugins.cwMaster import GlobalPlugin, SCRIPT_CATEGORY
        from globalPlugins.cwMaster.interface.settings import CWMasterSettingsPanel

        plugin = GlobalPlugin()
        try:
            assert CWMasterSettingsPanel in settingsDialogs.NVDASettingsDialog.categoryClasses
            assert len(gui.mainFrame.sysTrayIcon.toolsMenu.items) == 1
            assert len(gui.mainFrame.sysTrayIcon._bindings) == 1
            assert len(config.post_configProfileSwitch.handlers) == 1

            # Verify safe global gesture & no NVDA 2026.3.3 collisions
            gestures = getattr(plugin, "_GlobalPlugin__gestures")
            assert gestures == {"kb:NVDA+alt+shift+m": "openCWTrainer"}
            forbidden = {"kb:nvda+shift+c", "kb:nvda+shift+s", "kb:nvda+shift+b", "kb:nvda+alt+m"}
            for g in gestures:
                assert g.lower() not in forbidden

            # Verify every script_* has description, category, and speakOnDemand=True
            script_names = [m for m in dir(plugin) if m.startswith("script_")]
            assert "script_openCWTrainer" in script_names
            for name in script_names:
                fn = getattr(plugin, name)
                assert getattr(fn, "__doc__", ""), f"{name} missing description"
                assert getattr(fn, "category", None) == SCRIPT_CATEGORY
                assert getattr(fn, "speakOnDemand", False) is True

            # Opening trainer creates dialog & WavePlayer; second call focuses existing dialog
            plugin.open_trainer_dialog()
            assert plugin._dialog is not None
            first_dlg = plugin._dialog
            plugin.open_trainer_dialog()
            assert plugin._dialog is first_dlg
            assert len(nvwave.WavePlayer.instances) == 1
        finally:
            plugin.terminate()

        # Verify complete cleanup on terminate()
        assert plugin._dialog is None
        assert plugin._wave_player is None
        assert nvwave.WavePlayer.instances[0].closed is True
        assert CWMasterSettingsPanel not in settingsDialogs.NVDASettingsDialog.categoryClasses
        assert len(gui.mainFrame.sysTrayIcon.toolsMenu.items) == 0
        assert len(gui.mainFrame.sysTrayIcon._bindings) == 0
        assert len(config.post_configProfileSwitch.handlers) == 0


class TestTrainerDialogHeadlessBehavior:
    """Verify CWTrainerDialog workflows, state guards, shortcuts, and settings panel."""

    def _make_dialog(self, isolated_nvda_env: Path):
        from globalPlugins.cwMaster.interface.gui import CWTrainerDialog, create_wave_player

        cm = ConfigManager(str(isolated_nvda_env))
        km = KochManager(str(isolated_nvda_env))
        pm = PresetManager(str(isolated_nvda_env))
        sm = StatsManager(str(isolated_nvda_env))
        player = create_wave_player()
        dlg = CWTrainerDialog(None, cm, km, pm, sm, wave_player=player)
        return dlg, cm, km, pm, sm, player

    def test_generate_groups_qso_speed_and_poor_conditions(self, isolated_nvda_env: Path):
        import ui

        dlg, cm, _km, _pm, _sm, _player = self._make_dialog(isolated_nvda_env)
        try:
            assert dlg.text_ctrl.focused is True

            dlg.spin_group_count.SetValue(8)
            dlg.spin_group_size.SetValue(4)
            dlg.on_gen_groups(None)
            groups = dlg.text_ctrl.GetValue().split(" ")
            assert len(groups) == 8
            assert all(len(g) == 4 for g in groups)

            # Quick WPM up/down
            wpm0 = dlg.spin_char_wpm.GetValue()
            dlg.on_wpm_up(None)
            assert dlg.spin_char_wpm.GetValue() == wpm0 + 2
            dlg.on_wpm_down(None)
            assert dlg.spin_char_wpm.GetValue() == wpm0

            # Toggle poor conditions (40% QRN + QSB on -> back to clean)
            dlg.on_toggle_poor_conditions(None)
            assert dlg.spin_noise.GetValue() == 40
            assert dlg.chk_qsb.GetValue() is True
            dlg.on_toggle_poor_conditions(None)
            assert dlg.spin_noise.GetValue() == 0
            assert dlg.chk_qsb.GetValue() is False

            # Contest QSO increments persisted serial number
            dlg.chk_contest_serial.SetValue(True)
            dlg.on_gen_qso(None)
            assert cm.get_config().contest_serial == 2
            assert any("Contest QSO" in m for m in ui.messages)
        finally:
            dlg.shutdown_and_close()

        # Closing persists spin settings
        assert cm.get_config().group_count == 8
        assert cm.get_config().group_size == 4

    def test_receive_blind_copy_and_koch_scoring(self, isolated_nvda_env: Path):
        import ui

        dlg, _cm, km, _pm, sm, _player = self._make_dialog(isolated_nvda_env)
        try:
            # Switch to Receive mode and enable blind copy mask
            dlg.choice_mode.SetSelection(1)  # receive
            dlg.chk_mask.SetValue(True)
            dlg.on_mask_toggled(None)
            dlg._set_source_text("ABCDE FGHIJ KLMNO PQRST")

            # Visible text control must NOT leak the hidden answer
            assert "ABCDE" not in dlg.text_ctrl.GetValue()
            assert dlg._get_source_text() == "ABCDE FGHIJ KLMNO PQRST"

            dlg.answer_ctrl.SetValue("ABCDE FGHIJ KLMNO PQRXX")
            dlg.on_check_answer(None)
            assert any("18 of 20" in m and "90 percent" in m for m in ui.messages)
            assert len(sm.get_recent(10)) == 1

            # Koch next/prev navigation
            dlg.on_koch_next(None)
            assert km.current_lesson == 2
            assert any("Lesson 2: K M R" in m for m in ui.messages)
            dlg.on_koch_prev(None)
            assert km.current_lesson == 1
        finally:
            dlg.shutdown_and_close()

    def test_playback_concurrency_guard_and_true_stop(self, isolated_nvda_env: Path):
        import ui

        dlg, _cm, _km, _pm, _sm, player = self._make_dialog(isolated_nvda_env)
        player.auto_fire_on_done = False  # Simulate ongoing playback
        try:
            # Empty text refused
            dlg.on_play(None)
            assert any("Enter or generate text" in m for m in ui.messages)

            dlg._set_source_text("CQ")
            dlg.on_play(None)
            # Wait briefly for worker thread to feed WavePlayer
            deadline = time.monotonic() + 2.0
            while not player.fed_chunks and time.monotonic() < deadline:
                time.sleep(0.01)
            assert len(player.fed_chunks) == 1
            assert dlg._is_playing is True

            # Attempting a second Play while playing is safely blocked
            ui.messages.clear()
            dlg.on_play(None)
            assert any("already in progress" in m for m in ui.messages)
            assert len(player.fed_chunks) == 1

            # Stop cancels token, sets cancel_event, stops player, and resets state
            old_token = dlg._playback_token
            old_cancel = dlg._cancel_event
            dlg.on_stop(None)
            assert dlg._playback_token > old_token
            assert old_cancel.is_set() is True
            assert dlg._is_playing is False
            assert player.stop_calls >= 1
            assert any("Stopped." in m for m in ui.messages)
        finally:
            dlg.shutdown_and_close()

    def test_export_wav_guards_and_help_fallback_and_char_hook(self, isolated_nvda_env: Path):
        import ui
        import utils.security
        import wx

        dlg, _cm, _km, _pm, _sm, _player = self._make_dialog(isolated_nvda_env)
        try:
            # Empty text refuses WAV export
            dlg.on_export_wav(None)
            assert any("before exporting WAV" in m for m in ui.messages)

            # Secure desktop blocks WAV export and help
            utils.security._secure_desktop = True
            ui.messages.clear()
            dlg._set_source_text("CQ")
            dlg.on_export_wav(None)
            assert any("secure desktop" in m for m in ui.messages)

            ui.messages.clear()
            dlg.on_help(None)
            assert any("secure desktop" in m for m in ui.messages)

            # Non-secure desktop with no rendered docs announces friendly message
            utils.security._secure_desktop = False
            ui.messages.clear()
            dlg.on_help(None)
            assert any("not installed" in m or "Opening" in m or "Help file" in m for m in ui.messages)

            # EVT_CHAR_HOOK dispatches Ctrl+G, Ctrl+S, F5, F6, F1 via wx.CallAfter
            for key_code, ctrl, expected_fn in (
                (ord("G"), True, dlg.on_gen_groups),
                (ord("S"), True, dlg.on_save_preset),
                (wx.WXK_F5, False, dlg.on_play),
                (wx.WXK_F6, False, dlg.on_stop),
                (wx.WXK_F1, False, dlg.on_help),
            ):
                wx._call_after_log.clear()
                fake_evt = types.SimpleNamespace(
                    GetKeyCode=lambda kc=key_code: kc,
                    ControlDown=lambda c=ctrl: c,
                    AltDown=lambda: False,
                    ShiftDown=lambda: False,
                    Skip=lambda: None,
                )
                dlg.on_char_hook(fake_evt)
                assert expected_fn in wx._call_after_log
        finally:
            dlg.shutdown_and_close()

    def test_presets_dialog_load_and_delete_and_stats_dialog(self, isolated_nvda_env: Path):
        import gui.message as gui_msg
        import ui
        import wx
        from globalPlugins.cwMaster.interface.gui import PresetsDialog, StatisticsDialog

        pm = PresetManager(str(isolated_nvda_env))
        pm.save_preset("Alpha", "CQ DE W1AW")
        pm.save_preset("Beta", "73 SK")

        pdlg = PresetsDialog(None, pm)
        assert pdlg.list_box.GetCount() == 2
        pdlg.list_box.SetSelection(0)
        pdlg._on_load(None)
        assert pdlg.selected_name == "Alpha"
        assert pdlg.selected_text == "CQ DE W1AW"

        # Delete second preset
        gui_msg.MessageDialog.next_return_code = gui_msg.ReturnCode.YES
        pdlg.list_box.SetSelection(1)
        pdlg._on_delete(None)
        assert "Beta" not in pm.load_presets()
        assert pdlg.list_box.GetCount() == 1
        pdlg.Destroy()

        # StatisticsDialog populates up to 10 recent sessions and supports Clear
        sm = StatsManager(str(isolated_nvda_env))
        for i in range(12):
            sm.record_session(
                mode="koch",
                wpm_char=20,
                wpm_farnsworth=12,
                duration_sec=5.0,
                accuracy_pct=90.0,
                correct_chars=18,
                total_chars=20,
                lesson=i + 1,
            )
        sdlg = StatisticsDialog(None, sm)
        assert len(sdlg.list_ctrl.rows) == 10
        assert "Total sessions: 12" in sdlg.summary_label.GetLabel()
        sdlg._on_clear(None)
        assert len(sdlg.list_ctrl.rows) == 0
        assert any("cleared" in m.lower() for m in ui.messages)
        sdlg.Destroy()

    def test_koch_start_and_streaming_wav_export_via_dialog(self, isolated_nvda_env: Path):
        import ui
        import wx

        dlg, _cm, _km, _pm, _sm, player = self._make_dialog(isolated_nvda_env)
        try:
            dlg.spin_group_count.SetValue(2)
            dlg.spin_group_size.SetValue(3)
            dlg.on_koch_start(None)
            assert any("Lesson 1: K M" in m for m in ui.messages)
            assert dlg.answer_ctrl.focused is True

            # Wait briefly for playback worker
            deadline = time.monotonic() + 2.0
            while not player.fed_chunks and time.monotonic() < deadline:
                time.sleep(0.01)
            assert len(player.fed_chunks) == 1

            # Trigger streaming WAV export via mocked FileDialog
            out_wav = isolated_nvda_env / "exported.wav"
            wx.FileDialog.next_modal_result = wx.ID_OK
            wx.FileDialog.next_path = str(out_wav)
            ui.messages.clear()
            dlg.on_export_wav(None)

            deadline = time.monotonic() + 3.0
            while dlg._is_exporting and time.monotonic() < deadline:
                time.sleep(0.01)
            assert out_wav.is_file()
            assert out_wav.read_bytes()[:4] == b"RIFF"
            assert any("exported successfully" in m for m in ui.messages)
        finally:
            wx.FileDialog.next_modal_result = wx.ID_CANCEL
            dlg.shutdown_and_close()

    def test_resolve_help_doc_path_prefers_active_language_then_en(self, tmp_path: Path, monkeypatch):
        import languageHandler
        from globalPlugins.cwMaster.interface.gui import resolve_help_doc_path

        # No doc dir yet
        assert resolve_help_doc_path(tmp_path) is None

        # Create English doc only -> falls back to en when language is pt_BR
        en_doc = tmp_path / "doc" / "en" / "readme.html"
        en_doc.parent.mkdir(parents=True)
        en_doc.write_text("<html>en</html>", encoding="utf-8")
        monkeypatch.setattr(languageHandler, "getLanguage", lambda: "pt_BR")
        assert resolve_help_doc_path(tmp_path) == en_doc

        # Create pt_BR doc -> prefers exact language
        pt_doc = tmp_path / "doc" / "pt_BR" / "readme.html"
        pt_doc.parent.mkdir(parents=True)
        pt_doc.write_text("<html>pt_BR</html>", encoding="utf-8")
        assert resolve_help_doc_path(tmp_path) == pt_doc

    def test_settings_panel_load_and_save(self, isolated_nvda_env: Path):
        import wx
        from globalPlugins.cwMaster.interface.settings import (
            CWMasterSettingsPanel,
            RuntimeContext,
            set_runtime_context,
            clear_runtime_context,
        )

        cm = ConfigManager(str(isolated_nvda_env))
        set_runtime_context(
            RuntimeContext(
                config_man=cm,
                koch_man=KochManager(str(isolated_nvda_env)),
                preset_man=PresetManager(str(isolated_nvda_env)),
                stats_man=StatsManager(str(isolated_nvda_env)),
            )
        )
        try:
            panel = CWMasterSettingsPanel()
            panel.makeSettings(wx.BoxSizer())
            panel.callsign_ctrl.SetValue("g3abc")
            panel.spin_wpm_char.SetValue(26)
            panel.spin_volume.SetValue(90)
            panel.chk_qsb.SetValue(True)
            panel.onSave()

            saved = cm.get_config()
            assert saved.callsign == "G3ABC"
            assert saved.wpm_char == 26
            assert saved.volume == 90
            assert saved.qsb_enabled is True
        finally:
            clear_runtime_context()


class TestComplianceI18nAndBuild:
    """Static compliance, i18n hygiene (English only), and build tool verification."""

    def test_core_modules_never_import_wx(self):
        core_dir = Path(__file__).resolve().parent.parent / "addon" / "globalPlugins" / "cwMaster" / "core"
        py_files = list(core_dir.glob("*.py"))
        assert len(py_files) >= 5
        for path in py_files:
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        assert alias.name != "wx" and not alias.name.startswith("wx.")
                elif isinstance(node, ast.ImportFrom) and node.module:
                    assert node.module != "wx" and not node.module.startswith("wx.")

    def test_install_tasks_schema_matches_config_and_avoids_plugin_imports(self):
        import installTasks

        assert set(installTasks.CONFIG_SPEC.keys()) == set(CONFIG_SPEC.keys())
        assert set(installTasks.CONFIG_SPEC.keys()) == set(CONFIG_DEFAULTS.keys())

        src = (Path(__file__).resolve().parent.parent / "addon" / "installTasks.py").read_text(encoding="utf-8")
        assert "globalPlugins" not in src or "# " in src
        tree = ast.parse(src)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    assert "globalPlugins" not in alias.name
            elif isinstance(node, ast.ImportFrom) and node.module:
                assert "globalPlugins" not in node.module

    def test_no_forbidden_apis_prints_bare_except_or_fstring_in_gettext(self):
        repo_root = Path(__file__).resolve().parent.parent
        addon_py = list((repo_root / "addon").rglob("*.py"))
        assert len(addon_py) >= 9

        for path in addon_py:
            text = path.read_text(encoding="utf-8")
            rel = path.relative_to(repo_root).as_posix()
            assert "wx.MessageBox" not in text, f"Forbidden wx.MessageBox in {rel}"
            assert "gui.message.messageBox" not in text, f"Deprecated messageBox in {rel}"
            assert "PY1MEL" not in text, f"Personal callsign hardcoded in {rel}"

            tree = ast.parse(text, filename=rel)
            for node in ast.walk(tree):
                if isinstance(node, ast.ExceptHandler):
                    assert node.type is not None, f"Bare except: in {rel}:{node.lineno}"
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                    assert node.func.id != "print", f"Forbidden print() in {rel}:{node.lineno}"
                    if node.func.id == "_" and node.args:
                        assert not isinstance(
                            node.args[0], ast.JoinedStr
                        ), f"Forbidden f-string inside _() at {rel}:{node.lineno}"

    def test_no_portuguese_strings_or_comments_in_addon_code(self):
        repo_root = Path(__file__).resolve().parent.parent
        addon_py = list((repo_root / "addon").rglob("*.py"))
        pt_markers = re.compile(
            r"\b(treino|transmiss[aã]o|configura[cç][aã]o|caractere|ru[ií]do|"
            r"aleat[oó]ri[oa]s?|salvar|carregar|parado|gerando|nenhum|"
            r"li[cç][aã]o|acertou|indicativo|estat[ií]sticas|exportar|janela)\b",
            flags=re.IGNORECASE,
        )
        for path in addon_py:
            text = path.read_text(encoding="utf-8")
            match = pt_markers.search(text)
            assert match is None, f"Portuguese text {match.group(0)!r} found in {path.name}"

    def test_build_tool_generates_manifest_pot_and_package(self, tmp_path: Path):
        from tools import build as cw_build

        build_vars = cw_build.load_build_vars()
        assert build_vars.addon_info["addon_name"] == "cwMaster"
        assert build_vars.addon_info["addon_version"] == "1.0.0"

        manifest_path = cw_build.generate_manifest(build_vars)
        assert manifest_path.is_file()
        pot_path = cw_build.extract_pot(build_vars)
        assert pot_path.is_file()

        out_pkg = tmp_path / "cwMaster-1.0.0.nvda-addon"
        pkg_path, sha256, count = cw_build.package_addon(build_vars, output_path=out_pkg)
        assert pkg_path.is_file()
        assert len(sha256) == 64
        assert count >= 10

        with zipfile.ZipFile(pkg_path, "r") as zf:
            names = set(zf.namelist())
            assert "manifest.ini" in names
            assert "installTasks.py" in names
            assert "LICENSE" in names
            assert "globalPlugins/cwMaster/__init__.py" in names
            assert "globalPlugins/cwMaster/core/morse.py" in names
            assert "globalPlugins/cwMaster/core/synth.py" in names
            assert "globalPlugins/cwMaster/core/config.py" in names
            assert "globalPlugins/cwMaster/core/session.py" in names
            assert "globalPlugins/cwMaster/interface/gui.py" in names
            assert "globalPlugins/cwMaster/interface/settings.py" in names
            assert "globalPlugins/cwMaster/synth.py" not in names
            assert not any(n.endswith(".pot") or n.endswith(".pyc") for n in names)
