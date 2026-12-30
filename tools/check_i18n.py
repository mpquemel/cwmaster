#!/usr/bin/env python3
"""Comprehensive i18n and documentation checker for CW Master Pro NVDA add-on.

Verifies across all 17 target languages:
(a) 100% of POT msgids are present and non-empty in every nvda.po (no fuzzy)
(b) No untranslated msgstr identical to msgid outside 'en' and legitimate
    technical/brand/cognate exceptions
(c) All Python format placeholders ({...}) and printf placeholders (%...) are
    preserved identically between msgid and msgstr
(d) Plural-Forms header is coherent with the language and compiled .mo (if
    present) loads cleanly with gettext.GNUTranslations
(e) All 17 addon/locale/<lang>/manifest.ini exist and define non-empty
    summary and description
(f) All 17 addon/doc/<lang>/readme.md exist, match English H2 section count,
    and have zero broken internal TOC #anchor links when rendered to HTML
"""

from __future__ import annotations

import argparse
import gettext
import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple

import polib

REPO_ROOT = Path(__file__).resolve().parent.parent
ADDON_DIR = REPO_ROOT / "addon"
POT_PATH = REPO_ROOT / "build" / "nvda.pot"

sys.path.insert(0, str(REPO_ROOT))
from tools import build as cw_build  # noqa: E402

EXPECTED_LANGUAGES: Tuple[str, ...] = (
    "ar",
    "de",
    "en",
    "es",
    "fr",
    "it",
    "ja",
    "ko",
    "nl",
    "pl",
    "pt_BR",
    "pt_PT",
    "ru",
    "sv",
    "tr",
    "zh_CN",
    "zh_TW",
)

EXPECTED_NPLURALS: Dict[str, int] = {
    "ar": 6,
    "de": 2,
    "en": 2,
    "es": 2,
    "fr": 2,
    "it": 2,
    "ja": 1,
    "ko": 1,
    "nl": 2,
    "pl": 3,
    "pt_BR": 2,
    "pt_PT": 2,
    "ru": 3,
    "sv": 2,
    "tr": 2,
    "zh_CN": 1,
    "zh_TW": 1,
}

# Universal technical/brand terms that may legitimately remain unchanged
UNIVERSAL_IDENTICAL_ALLOWED: Set[str] = {
    "CW Master Pro",
    "CW &Master Pro...",
    "WPM",
    "{wpm} WPM.",
    "Koch",
    "Koch L{lesson}",
    "N/A",
    "OK",
    "CW",
}

# Exact genuine cognates in specific languages
# Genuine cognates / same word in the target language (not untranslated).
PER_LANG_IDENTICAL_ALLOWED: Dict[str, Set[str]] = {
    "de": {"Volume (%):", "Alphabet:", "&Volume (%):"},
    "fr": {"Date", "Mode", "Volume (%):", "&Volume (%):"},
    "it": {"Volume (%):", "&Volume (%):", "&Farnsworth WPM:"},
    "nl": {"WPM", "Volume (%):", "&Volume (%):", "&Help (F1)", "Letters (A-Z)"},
    "pl": {"Farnsworth WPM:", "&Farnsworth WPM:"},
    "pt_BR": {"WPM", "Volume (%):", "&Volume (%):"},
    "pt_PT": {"WPM", "Volume (%):", "&Volume (%):"},
    "tr": {"Farnsworth WPM:", "&Farnsworth WPM:"},
    "es": {"WPM"},
    "sv": {"WPM"},
}

BRACE_PLACEHOLDER_RE = re.compile(r"\{[a-zA-Z0-9_]+(?::[^}]+)?\}")
PRINTF_PLACEHOLDER_RE = re.compile(r"%(?:\([a-zA-Z0-9_]+\))?[#0\- +]?(?:\d+|\*)?(?:\.(?:\d+|\*))?[diouxXeEfFgGcrsa]")
H2_RE = re.compile(r"^##\s+(.+)$", flags=re.MULTILINE)
ANCHOR_RE = re.compile(r"\]\(#([^)]+)\)")
HTML_ID_RE = re.compile(r'id="([^"]+)"')
NPLURALS_RE = re.compile(r"nplurals\s*=\s*(\d+)\s*;\s*plural\s*=\s*([^;]+);")


def extract_placeholders(text: str) -> Tuple[List[str], List[str]]:
    braces = sorted(BRACE_PLACEHOLDER_RE.findall(text))
    printfs = sorted(PRINTF_PLACEHOLDER_RE.findall(text))
    return braces, printfs


def parse_locale_manifest(path: Path) -> Dict[str, str]:
    """Parse summary, description, and optional changelog from locale manifest.ini."""
    text = path.read_text(encoding="utf-8")
    result: Dict[str, str] = {}
    for key in ("summary", "description", "changelog"):
        m_triple = re.search(rf'^{key}\s*=\s*"""(.*?)"""', text, flags=re.MULTILINE | re.DOTALL)
        if m_triple:
            result[key] = m_triple.group(1).strip()
            continue
        m_single = re.search(rf'^{key}\s*=\s*"((?:\\.|[^"\\])*)"', text, flags=re.MULTILINE)
        if m_single:
            result[key] = m_single.group(1).replace('\\"', '"').strip()
    return result


def check_all(*, require_built: bool = False) -> Tuple[bool, List[Dict[str, object]], List[str]]:
    errors: List[str] = []
    rows: List[Dict[str, object]] = []

    if not POT_PATH.is_file():
        errors.append(f"POT file not found: {POT_PATH}")
        return False, rows, errors

    pot = polib.pofile(str(POT_PATH))
    pot_entries = [e for e in pot if e.msgid]
    pot_map = {(e.msgctxt or "", e.msgid): e for e in pot_entries}
    total_pot = len(pot_map)

    en_md_path = ADDON_DIR / "doc" / "en" / "readme.md"
    if not en_md_path.is_file():
        errors.append(f"English manual missing: {en_md_path}")
        return False, rows, errors
    en_h2_count = len(H2_RE.findall(en_md_path.read_text(encoding="utf-8")))

    for lang in EXPECTED_LANGUAGES:
        lang_errors: List[str] = []
        po_path = ADDON_DIR / "locale" / lang / "LC_MESSAGES" / "nvda.po"
        mo_path = ADDON_DIR / "locale" / lang / "LC_MESSAGES" / "nvda.mo"
        man_path = ADDON_DIR / "locale" / lang / "manifest.ini"
        md_path = ADDON_DIR / "doc" / lang / "readme.md"
        html_path = ADDON_DIR / "doc" / lang / "readme.html"

        translated_count = 0
        fuzzy_count = 0
        placeholder_errs = 0
        unexpected_identical: List[str] = []
        nplurals_val = 0
        plural_ok = False
        mo_ok = False
        manifest_ok = False
        h2_count = 0
        broken_anchors = 0
        html_ok = html_path.is_file()

        # (a)-(d) PO & MO checks
        if not po_path.is_file():
            lang_errors.append(f"Missing PO file: {po_path}")
        else:
            po = polib.pofile(str(po_path))
            po_map = {(e.msgctxt or "", e.msgid): e for e in po if e.msgid}

            missing_ids = [key[1] for key in pot_map if key not in po_map]
            if missing_ids:
                lang_errors.append(f"{len(missing_ids)} missing msgids in {lang}")

            allowed_same = UNIVERSAL_IDENTICAL_ALLOWED | PER_LANG_IDENTICAL_ALLOWED.get(lang, set())

            for key, pot_entry in pot_map.items():
                po_entry = po_map.get(key)
                if po_entry is None:
                    continue
                if "fuzzy" in po_entry.flags:
                    fuzzy_count += 1
                    lang_errors.append(f"Fuzzy entry in {lang}: {po_entry.msgid!r}")
                if not po_entry.msgstr.strip():
                    lang_errors.append(f"Empty msgstr in {lang}: {po_entry.msgid!r}")
                    continue
                translated_count += 1

                if lang != "en" and po_entry.msgstr == po_entry.msgid and po_entry.msgid not in allowed_same:
                    unexpected_identical.append(po_entry.msgid)

                src_ph = extract_placeholders(pot_entry.msgid)
                dst_ph = extract_placeholders(po_entry.msgstr)
                if src_ph != dst_ph:
                    placeholder_errs += 1
                    lang_errors.append(
                        f"Placeholder mismatch in {lang} for {pot_entry.msgid!r}: expected {src_ph}, got {dst_ph}"
                    )

            if unexpected_identical:
                lang_errors.append(
                    f"{len(unexpected_identical)} untranslated identical strings in {lang}: {unexpected_identical[:5]}"
                )

            # Plural-Forms check
            pf = po.metadata.get("Plural-Forms", "")
            m_pf = NPLURALS_RE.search(pf)
            expected_np = EXPECTED_NPLURALS[lang]
            if not m_pf:
                lang_errors.append(f"Missing/invalid Plural-Forms in {lang}: {pf!r}")
            else:
                nplurals_val = int(m_pf.group(1))
                if nplurals_val != expected_np:
                    lang_errors.append(
                        f"Plural-Forms nplurals mismatch in {lang}: got {nplurals_val}, expected {expected_np}"
                    )
                else:
                    plural_ok = True

            # Verify Language header
            if po.metadata.get("Language", "") != lang:
                lang_errors.append(
                    f"Language header mismatch in {lang}: got {po.metadata.get('Language')!r}"
                )

        if mo_path.is_file():
            try:
                with open(mo_path, "rb") as fh:
                    gettext.GNUTranslations(fh)
                mo_ok = True
            except Exception as exc:
                lang_errors.append(f"GNUTranslations failed on {mo_path}: {exc}")
        elif require_built:
            lang_errors.append(f"Missing compiled MO file: {mo_path}")

        # (e) manifest.ini check
        if not man_path.is_file():
            lang_errors.append(f"Missing locale manifest: {man_path}")
        else:
            parsed_man = parse_locale_manifest(man_path)
            if not parsed_man.get("summary") or not parsed_man.get("description"):
                lang_errors.append(f"Locale manifest missing summary or description: {man_path}")
            else:
                manifest_ok = True

        # (f) readme.md & readme.html check
        if not md_path.is_file():
            lang_errors.append(f"Missing manual: {md_path}")
        else:
            md_text = md_path.read_text(encoding="utf-8")
            h2_count = len(H2_RE.findall(md_text))
            if h2_count != en_h2_count:
                lang_errors.append(
                    f"H2 section count mismatch in {lang}: got {h2_count}, expected {en_h2_count}"
                )
            rendered = cw_build.markdown_to_html(md_text, lang)
            ids = set(HTML_ID_RE.findall(rendered))
            anchors = ANCHOR_RE.findall(md_text)
            missing_anchors = [a for a in anchors if a not in ids]
            broken_anchors = len(missing_anchors)
            if missing_anchors:
                lang_errors.append(f"Broken TOC anchors in {lang}: {missing_anchors}")
            if lang == "ar" and 'dir="rtl"' not in rendered:
                lang_errors.append("Arabic HTML missing dir='rtl'")

        if require_built and not html_ok:
            lang_errors.append(f"Missing rendered HTML manual: {html_path}")

        rows.append(
            {
                "lang": lang,
                "translated": translated_count,
                "total": total_pot,
                "fuzzy": fuzzy_count,
                "identical_warn": len(unexpected_identical),
                "ph_errors": placeholder_errs,
                "nplurals": nplurals_val,
                "plural_ok": plural_ok,
                "mo_ok": mo_ok,
                "manifest_ok": manifest_ok,
                "h2_count": h2_count,
                "broken_anchors": broken_anchors,
                "html_ok": html_ok,
                "ok": len(lang_errors) == 0,
            }
        )
        errors.extend(lang_errors)

    return len(errors) == 0, rows, errors


def format_markdown_table(rows: List[Dict[str, object]]) -> str:
    lines = [
        "| Idioma | PO (trad/POT) | Fuzzy | Placeholders | Plural-Forms | .mo | manifest.ini | readme.md (H2 / âncoras) | readme.html | Status |",
        "|---|---:|---:|---:|---:|:---:|:---:|---:|:---:|:---:|",
    ]
    for r in rows:
        po_col = f"{r['translated']}/{r['total']}"
        ph_col = "OK" if r["ph_errors"] == 0 else f"ERR({r['ph_errors']})"
        pf_col = f"n={r['nplurals']} (OK)" if r["plural_ok"] else f"ERR({r['nplurals']})"
        mo_col = "OK" if r["mo_ok"] else "—"
        man_col = "OK" if r["manifest_ok"] else "ERR"
        md_col = f"{r['h2_count']} H2 / {r['broken_anchors']} quebr."
        html_col = "OK" if r["html_ok"] else "—"
        st_col = "PASS" if r["ok"] else "FAIL"
        lines.append(
            f"| `{r['lang']}` | {po_col} | {r['fuzzy']} | {ph_col} | {pf_col} | {mo_col} | {man_col} | {md_col} | {html_col} | **{st_col}** |"
        )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate CW Master Pro i18n and documentation.")
    parser.add_argument(
        "--require-built",
        action="store_true",
        help="Also require compiled .mo and rendered readme.html files to exist.",
    )
    args = parser.parse_args()

    ok, rows, errors = check_all(require_built=args.require_built)
    print(format_markdown_table(rows))
    if errors:
        print("\nErrors found:")
        for err in errors:
            print(f"- {err}")
        return 1
    print(f"\nAll {len(rows)} languages passed i18n and documentation checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
