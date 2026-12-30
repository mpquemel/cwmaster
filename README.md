# CW Master Pro — Accessible Morse Code Trainer for NVDA

**Version 1.0.0** · Author: **Melhym Quemel** — [mpquemel@gmail.com](mailto:mpquemel@gmail.com)

An accessible Morse Code (CW) trainer and PCM audio synthesizer for the
[NVDA screen reader](https://www.nvaccess.org/), built for blind and visually impaired
amateur radio operators learning CW, building head-copy speed, or preparing for contests.

## Key Features

- **Pure-Python PCM synthesizer**: 100 % Python standard library — no external packages and no native binaries. 16-bit mono 44100 Hz audio with a click-free raised-cosine envelope, configurable pitch (300–1200 Hz) and volume.
- **Exact PARIS timing and official ARRL Farnsworth spacing**: International PARIS standard (dot = 1200 / WPM ms) and the ARRL (W1NJM) Farnsworth formula, so a 20/10 setting really sounds like 10 WPM.
- **Realistic HF band conditions**: continuous white QRN noise (0–100 %) and sinusoidal QSB fading (period 1–30 s), plus a one-click **Poor Conditions** toggle (QRN 40 % + QSB on).
- **Three training modes**: **Transmit** (listen to any text you type), **Receive** (copy by ear and get character-by-character accuracy, with an optional blind-copy mask), and the **Koch method** (40 progressive lessons from `K M` upward, 90 % to advance, progress saved).
- **Koch method trainer**: progressive 40-lesson G4FON / LCWO sequence, per-lesson best scores persisted, previous / next lesson navigation.
- **Parametrizable random groups**: 1–100 groups, 1–8 characters, five alphabets (letters, numbers, alphanumeric, punctuation, current Koch lesson).
- **Practice QSOs and contest serials**: realistic CW exchanges (CQ, RST reports, names, QTH, 73, prosigns) and contest exchanges with a zero-padded sequential serial (`599 001`, `599 002`, ...).
- **Text presets and session statistics**: named presets with load / delete, and a statistics dialog showing totals plus the last 10 sessions.
- **Streaming WAV export**: standard RIFF 44100 Hz mono 16-bit audio written in chunks with atomic rename and instant cancellation.
- **Full ITU-R M.1677-1 Morse table**: A–Z, 0–9, 18 punctuation marks, 9 prosigns (`<AR> <SK> <VA> <BT> <KN> <AS> <BK> <SOS> <HH>`) and 13 Latin accented CW characters.
- **Accessible NVDA Settings panel** plus a standalone trainer window: keyboard-first navigation, spoken feedback at every step, and the conflict-free global shortcut `NVDA+Alt+Shift+M`.
- **17 languages**: full interface (`locale/<lang>/LC_MESSAGES/nvda.mo` + `manifest.ini`) and user manual (`addon/doc/<lang>/readme.html`) in `ar, de, en, es, fr, it, ja, ko, nl, pl, pt_BR, pt_PT, ru, sv, tr, zh_CN, zh_TW`.

## Installation

1. Download `cwMaster-1.0.0.nvda-addon` from the [Releases](../../releases) page (or install from the NVDA Add-on Store).
2. Open the `.nvda-addon` file, or install via **NVDA menu → Tools → Add-on Store → Install from external source**.
3. Restart NVDA when prompted.
4. Open the trainer with `NVDA+Alt+Shift+M`, or via **NVDA menu → Tools → CW Master Pro...**.

## Requirements

- NVDA 2026.1 or later (tested through 2026.3.3, 64-bit, Python 3.13+)
- Windows 10 or later

## Documentation

Full user manuals are located in `addon/doc/<lang>/readme.md` (and built HTML in
`addon/doc/<lang>/readme.html`), starting with English at
[addon/doc/en/readme.md](addon/doc/en/readme.md).

## Building & Testing

```bash
# Run automated unit tests
python3 -m pytest tests/

# Build .nvda-addon package (compiles .po -> .mo, renders docs, creates dist/cwMaster-1.0.0.nvda-addon)
python3 tools/build.py

# Check i18n and documentation across all 17 languages
python3 tools/check_i18n.py --require-built

# Or with SCons (when installed)
scons
```

## License

GPL v2 — same license as NVDA. See [LICENSE](LICENSE).
