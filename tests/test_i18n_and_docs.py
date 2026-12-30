"""Tests for Phase 2 internationalization (17 locales), documentation, and manifest."""

from __future__ import annotations

import gettext
import re
import zipfile
from pathlib import Path

import polib
import pytest

from tools import build as cw_build
from tools import check_i18n

REPO_ROOT = Path(__file__).resolve().parent.parent
ADDON_DIR = REPO_ROOT / "addon"
POT_PATH = REPO_ROOT / "build" / "nvda.pot"
EXPECTED_LANGUAGES = check_i18n.EXPECTED_LANGUAGES


class TestPhase2LocalizationAndDocs:
    """Verify 17-language PO/MO catalogs, locale manifests, docs, and root manifest."""

    def test_pot_extracted_and_all_17_po_files_complete(self):
        pot_path = cw_build.extract_pot(cw_build.load_build_vars())
        assert pot_path == POT_PATH
        pot = polib.pofile(str(pot_path))
        pot_msgids = [e.msgid for e in pot if e.msgid]
        assert len(pot_msgids) == 139

        for lang in EXPECTED_LANGUAGES:
            po_path = ADDON_DIR / "locale" / lang / "LC_MESSAGES" / "nvda.po"
            assert po_path.is_file(), f"Missing PO file for {lang}"
            po = polib.pofile(str(po_path))
            po_map = {e.msgid: e for e in po if e.msgid}
            for msgid in pot_msgids:
                assert msgid in po_map, f"Missing msgid {msgid!r} in {lang}"
                entry = po_map[msgid]
                assert "fuzzy" not in entry.flags, f"Fuzzy entry in {lang}: {msgid!r}"
                assert entry.msgstr.strip(), f"Empty msgstr in {lang}: {msgid!r}"
                assert check_i18n.extract_placeholders(msgid) == check_i18n.extract_placeholders(
                    entry.msgstr
                ), f"Placeholder mismatch in {lang}: {msgid!r}"

    def test_all_17_mo_files_load_and_translate_sample_strings(self):
        compiled = cw_build.compile_locales()
        assert set(EXPECTED_LANGUAGES).issubset(set(compiled))

        sample_tx = "Transmitting ({seconds:.1f} seconds)."
        sample_stop = "Stopped."
        sample_title = "CW Master Pro - Morse Code Training Station"

        for lang in EXPECTED_LANGUAGES:
            mo_path = ADDON_DIR / "locale" / lang / "LC_MESSAGES" / "nvda.mo"
            assert mo_path.is_file(), f"Missing MO file for {lang}"
            with open(mo_path, "rb") as fh:
                trans = gettext.GNUTranslations(fh)
            tr_tx = trans.gettext(sample_tx)
            tr_stop = trans.gettext(sample_stop)
            tr_title = trans.gettext(sample_title)
            assert tr_tx and tr_stop and tr_title
            if lang == "en":
                assert tr_tx == sample_tx
            else:
                assert tr_tx != sample_tx, f"{lang} did not translate {sample_tx!r}"
                assert tr_stop != sample_stop, f"{lang} did not translate {sample_stop!r}"

        # Explicit pt_BR sanity check
        pt_mo = ADDON_DIR / "locale" / "pt_BR" / "LC_MESSAGES" / "nvda.mo"
        with open(pt_mo, "rb") as fh:
            pt_tr = gettext.GNUTranslations(fh)
        assert pt_tr.gettext(sample_tx) != sample_tx
        assert "{seconds:.1f}" in pt_tr.gettext(sample_tx)

    def test_all_17_docs_markdown_and_rendered_html_exist(self):
        rendered = cw_build.compile_docs()
        assert set(EXPECTED_LANGUAGES).issubset(set(rendered))

        en_md = (ADDON_DIR / "doc" / "en" / "readme.md").read_text(encoding="utf-8")
        en_h2 = len(re.findall(r"^##\s+", en_md, flags=re.MULTILINE))
        assert en_h2 >= 14

        for lang in EXPECTED_LANGUAGES:
            md_path = ADDON_DIR / "doc" / lang / "readme.md"
            html_path = ADDON_DIR / "doc" / lang / "readme.html"
            assert md_path.is_file(), f"Missing readme.md for {lang}"
            assert html_path.is_file(), f"Missing readme.html for {lang}"

            md_text = md_path.read_text(encoding="utf-8")
            html_text = html_path.read_text(encoding="utf-8")
            assert len(re.findall(r"^##\s+", md_text, flags=re.MULTILINE)) == en_h2
            assert "<html" in html_text and "<main" in html_text
            if lang == "ar":
                assert 'dir="rtl"' in html_text

    def test_all_17_locale_manifests_exist_and_have_summary_and_description(self):
        for lang in EXPECTED_LANGUAGES:
            man_path = ADDON_DIR / "locale" / lang / "manifest.ini"
            assert man_path.is_file(), f"Missing locale manifest.ini for {lang}"
            parsed = check_i18n.parse_locale_manifest(man_path)
            assert parsed.get("summary"), f"Empty summary in {man_path}"
            assert parsed.get("description"), f"Empty description in {man_path}"

    def test_root_manifest_has_expected_release_metadata(self):
        build_vars = cw_build.load_build_vars()
        manifest_path = cw_build.generate_manifest(build_vars)
        text = manifest_path.read_text(encoding="utf-8")

        assert "name = cwMaster" in text
        assert "version = 1.0.0" in text
        assert "minimumNVDAVersion = 2026.1" in text
        assert "lastTestedNVDAVersion = 2026.3.3" in text
        assert "docFileName = readme.html" in text
        assert "updateChannel = None" in text

        m_changelog = re.search(r'^changelog\s*=\s*"""(.*?)"""', text, flags=re.MULTILINE | re.DOTALL)
        assert m_changelog is not None and m_changelog.group(1).strip()

    def test_check_i18n_script_passes_for_all_17_languages(self):
        ok, rows, errors = check_i18n.check_all(require_built=True)
        assert len(rows) == 17
        assert ok, f"check_i18n failed: {errors}"

    def test_packaged_nvda_addon_contains_all_17_locales_and_docs(self, tmp_path: Path):
        build_vars = cw_build.load_build_vars()
        cw_build.generate_manifest(build_vars)
        cw_build.compile_locales()
        cw_build.compile_docs()
        out_zip = tmp_path / "cwMaster-1.0.0.nvda-addon"
        pkg_path, _sha, _count = cw_build.package_addon(build_vars, output_path=out_zip)

        with zipfile.ZipFile(pkg_path, "r") as zf:
            names = set(zf.namelist())
            assert "manifest.ini" in names
            assert "installTasks.py" in names
            assert "LICENSE" in names
            for lang in EXPECTED_LANGUAGES:
                assert f"doc/{lang}/readme.html" in names
                assert f"doc/{lang}/readme.md" in names
                assert f"locale/{lang}/manifest.ini" in names
                assert f"locale/{lang}/LC_MESSAGES/nvda.mo" in names
                assert f"locale/{lang}/LC_MESSAGES/nvda.po" in names
            assert not any(
                "__pycache__" in n or n.endswith(".pyc") or n.endswith(".pot") or n.startswith("tests/")
                for n in names
            )
