# -*- coding: UTF-8 -*-
"""Build customizations for the CW Master Pro NVDA add-on (AddonTemplate layout)."""

from site_scons.site_tools.NVDATool.typings import (
    AddonInfo,
    BrailleTables,
    SpeechDictionaries,
    SymbolDictionaries,
)
from site_scons.site_tools.NVDATool.utils import _

addon_info = AddonInfo(
    addon_name="cwMaster",
    # Translators: Summary/title for this add-on to be shown on installation and add-on information found in add-on store
    addon_summary=_("CW Master Pro - Accessible Morse Code Trainer for Amateur Radio"),
    # Translators: Long description to be shown for this add-on on add-on information from add-on store
    addon_description=_(
        "Accessible Morse Code (CW) trainer and PCM audio generator for NVDA and amateur radio operators. "
        "Features exact PARIS timing and official ARRL Farnsworth spacing, raised-cosine click-free sine "
        "wave synthesis with configurable pitch (300-1200 Hz) and volume, realistic atmospheric QRN noise "
        "and ionospheric QSB fading simulation, Receive listening mode with character-by-character accuracy "
        "scoring and blind copy masking, progressive 40-lesson Koch method training with persistent progress, "
        "parametrizable random groups, standard and contest QSO generation with sequential serial numbers, "
        "named text presets, session statistics, streaming WAV audio export, and localization in 17 languages."
    ),
    addon_version="1.0.0",
    # Translators: What's new content for the add-on version to be shown in the add-on store
    addon_changelog=_(
        "Initial 1.0.0 production release for NVDA 2026.1+ (64-bit, Python 3.13+).\n"
        "- Full ITU-R M.1677-1 Morse table including punctuation, prosigns, and Latin CW characters.\n"
        "- High-speed pure-Python PCM synthesizer with raised-cosine envelope, ARRL Farnsworth, QRN, and QSB.\n"
        "- Receive listening mode with blind copy option and character-by-character accuracy grading.\n"
        "- Progressive 40-lesson Koch method trainer with persisted lesson progress and best scores.\n"
        "- Random groups, standard and contest QSO generator with sequential serials, presets, and statistics.\n"
        "- Streaming WAV export with instant cancellation and accessible NVDA Settings panel.\n"
        "- Safe global shortcut NVDA+Alt+Shift+M verified free of NVDA 2026.3.3 conflicts."
    ),
    addon_author="Melhym Quemel <mpquemel@gmail.com>",
    addon_url="https://github.com/mpquemel/cwmaster",
    addon_sourceURL="https://github.com/mpquemel/cwmaster",
    addon_docFileName="readme.html",
    addon_minimumNVDAVersion="2026.1",
    addon_lastTestedNVDAVersion="2026.3.3",
    addon_updateChannel=None,
    addon_license="GPL 2",
    addon_licenseURL="https://www.gnu.org/licenses/gpl-2.0.html",
)

pythonSources: list[str] = [
    "addon/installTasks.py",
    "addon/globalPlugins/cwMaster/*.py",
    "addon/globalPlugins/cwMaster/core/*.py",
    "addon/globalPlugins/cwMaster/interface/*.py",
]

i18nSources: list[str] = pythonSources + ["buildVars.py"]

excludedFiles: list[str] = [
    "**/__pycache__/*",
    "**/*.pyc",
    "**/*.pyo",
    "**/*.pot",
    "**/*.tmp",
    "**/.DS_Store",
]

baseLanguage: str = "en"

markdownExtensions: list[str] = [
    "markdown.extensions.tables",
    "markdown.extensions.toc",
    "markdown.extensions.nl2br",
    "markdown.extensions.extra",
]

brailleTables: BrailleTables = {}
symbolDictionaries: SymbolDictionaries = {}
speechDictionaries: SpeechDictionaries = {}
