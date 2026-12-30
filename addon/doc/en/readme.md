# CW Master Pro — Accessible Morse Code Trainer for Amateur Radio

- **Author:** Melhym Quemel (`mpquemel@gmail.com`)
- **Version:** 1.0.0
- **Compatibility:** NVDA 2026.1 to 2026.3.3 (64-bit, Windows, Python 3.13+)
- **License:** GNU General Public License v2 (GPL v2)
- **Project page:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)

---

## Table of Contents

- [1. What CW Master Pro Is and Who It Is For](#1-what-cw-master-pro-is-and-who-it-is-for)
- [2. Quick Start](#2-quick-start)
- [3. The Training Station Window](#3-the-training-station-window)
- [4. Training Modes: Transmit, Receive, and Koch Method](#4-training-modes-transmit-receive-and-koch-method)
- [5. PARIS Timing, ARRL Farnsworth Method, and Raised-Cosine Audio](#5-paris-timing-arrl-farnsworth-method-and-raised-cosine-audio)
- [6. Band Conditions: QRN Noise, QSB Fading, and Poor Conditions](#6-band-conditions-qrn-noise-qsb-fading-and-poor-conditions)
- [7. Parametrizable Random Practice Groups](#7-parametrizable-random-practice-groups)
- [8. Practice QSOs, Contest Serials, and Station Callsign](#8-practice-qsos-contest-serials-and-station-callsign)
- [9. Exporting Morse Audio to WAV](#9-exporting-morse-audio-to-wav)
- [10. Keyboard Shortcuts Reference](#10-keyboard-shortcuts-reference)
- [11. Statistics and Saved Presets](#11-statistics-and-saved-presets)
- [12. Data Storage and Privacy](#12-data-storage-and-privacy)
- [13. Troubleshooting and FAQ](#13-troubleshooting-and-faq)
- [14. License and Credits](#14-license-and-credits)

---

## 1. What CW Master Pro Is and Who It Is For

CW Master Pro is an accessible Morse Code (CW) trainer and pure-Python PCM audio synthesizer designed specifically for the NVDA screen reader. Every workflow—from listening to clean raised-cosine Morse code, to copying blind listening drills with character-by-character scoring, to working through all 40 lessons of the Koch method, to practicing realistic amateur radio QSOs and exporting WAV practice tracks—is built for smooth keyboard, speech, and Braille operation.

CW Master Pro is designed for:

- **Blind and visually impaired amateur radio operators** learning CW from scratch, building head-copy speed, or preparing for contests under realistic HF band noise (QRN) and ionospheric fading (QSB).
- **Sighted and blind Morse enthusiasts** who want a lightweight, zero-dependency CW station inside NVDA with mathematically exact PARIS timing and official ARRL Farnsworth spacing.
- **Instructors and club trainers** who want to generate custom practice texts, random character groups, and 44100 Hz WAV files for offline listening.

### System Requirements

- **Screen reader:** NVDA `2026.1` through `2026.3.3` (64-bit, Python 3.13+).
- **Operating system:** Microsoft Windows (64-bit, matching your NVDA installation).
- **No external dependencies:** The Morse encoder, PCM audio synthesizer, session manager, and WAV exporter are written in 100% pure Python standard library. No internet access or external packages are required.

### Installation

#### Installing from the NVDA Add-on Store

1. Open the NVDA menu by pressing `NVDA+N`.
2. Navigate to **Tools**, then choose **Add-on Store...**.
3. Switch to the **Available add-ons** tab, search for `cwMaster` or `CW Master Pro`, and select **CW Master Pro**.
4. Activate **Install**, wait for the download to complete, and restart NVDA when prompted.

#### Installing from a `.nvda-addon` File

1. Download `cwMaster-1.0.0.nvda-addon` to a convenient folder.
2. Open the file directly from File Explorer by pressing `Enter`, **or** open **NVDA menu → Tools → Add-on Store...**, activate **Install from external source...**, and select `cwMaster-1.0.0.nvda-addon`.
3. Confirm installation by activating **Yes**, then restart NVDA so the plugin, Tools menu entry, Settings panel, and keyboard shortcut are loaded.

---

## 2. Quick Start

Follow these steps to hear your first Morse code transmission in under a minute:

1. Press `NVDA+Alt+Shift+M` from anywhere in Windows, **or** open **NVDA menu (`NVDA+N`) → Tools → CW Master Pro...**.
2. The **CW Master Pro - Morse Code Training Station** window opens with keyboard focus directly in the **Text to transmit:** box.
3. Type a practice phrase, for example `CQ CQ DE W1AW K`, or press `Ctrl+G` to generate random practice groups immediately.
4. Press `F5` (or activate **Play (F5)**) to synthesize and hear the Morse audio. NVDA announces `Transmitting (X.X seconds).` and starts playback.
5. Press `F6` (or activate **Stop (F6)**) at any moment to stop playback immediately.
6. Press `F7` to lower speed by 2 WPM or `F8` to raise speed by 2 WPM, and press `Esc` (or activate **Close**) when finished—your preferences are saved automatically.

---

## 3. The Training Station Window

When the **CW Master Pro - Morse Code Training Station** dialog opens, focus lands on **Text to transmit:**. You can navigate through all controls with `Tab` and `Shift+Tab`, or jump directly using standard Windows `Alt` mnemonics.

### Controls by Section

| Control | Range / Options | Purpose |
|---|---|---|
| `Training mode:` | `Transmit`, `Receive (listening copy)`, `Koch method` | Selects the active training workflow. Switching to `Koch method` automatically selects `Current Koch lesson` as the alphabet. |
| `Mask text (blind copy)` | Checkbox (default unchecked) | Hides the transmitted text in `Text to transmit:` (showing `[Hidden in blind copy mode]` and locking editing) when in `Receive` or `Koch` mode so speech and Braille do not reveal the answer. |
| `Text to transmit:` | Multiline text box | Source text to synthesize, or hidden placeholder during blind copy. Receives initial focus when the window opens. |
| `Your copied text (Receive / Koch):` | Multiline text box | Where you type what you hear by ear during Receive and Koch exercises. |
| `Check Answer` | Button | Grades your copied text against the transmitted text, announces the accuracy report, updates Koch best scores, and logs the session. |
| `Start Lesson` | Button | Switches to Koch mode, generates groups for the current Koch lesson, focuses the copied text box, announces the lesson characters, and starts playback automatically. |
| `Next Lesson` | Button | Advances to the next Koch lesson (up to Lesson 40), saves progress, and announces its characters. |
| `Previous Lesson` | Button | Steps back to the previous Koch lesson (down to Lesson 1), saves progress, and announces its characters. |
| Koch status label | Read-only text | Displays `Lesson N/40: <chars> (Best: X%)` for the active Koch lesson. |
| `Groups:` | `1` to `100` (default `20`) | Number of random practice groups generated by **Generate Groups** or **Start Lesson**. |
| `Size:` | `1` to `8` (default `5`) | Number of characters inside each generated group. |
| `Alphabet:` | 5 character sets (default `Letters (A-Z)`) | Selects which characters **Generate Groups** draws from. |
| `Generate Groups (Ctrl+G)` | Button | Generates random practice groups using the selected count, size, and alphabet, and clears your copied text box. |
| `Practice QSO` | Button | Generates a realistic amateur radio CW QSO—or a contest exchange if `Contest serial` is checked. |
| `Contest serial` | Checkbox (default unchecked) | When checked, **Practice QSO** generates contest exchanges with a 3-digit sequential serial number (`599 001`, `599 002`, ...). |
| `Save Preset (Ctrl+S)` | Button | Prompts for a name and saves the current text as a reusable preset. |
| `Manage Presets...` | Button | Opens the **Manage CW Presets** dialog to load or delete saved presets. |
| `Char WPM:` | `5` to `60` (default `20`) | Character speed in words per minute (determines individual dot/dash length). |
| `Farnsworth WPM:` | `5` to `60` (default `12`) | Effective overall word speed using ARRL Farnsworth spacing when set lower than `Char WPM`. |
| `Tone (Hz):` | `300` to `1200` (default `700`) | CW audio pitch frequency in Hertz. |
| `Volume (%):` | `0` to `100` (default `80`) | Output amplitude percentage of the synthesized CW audio. |
| `QRN / Noise (%):` | `0` to `100` (default `0`) | Atmospheric white noise background level. |
| `QSB fading` | Checkbox (default unchecked) | Enables continuous sinusoidal ionospheric signal fading. |
| `QSB period (s):` | `1` to `30` (default `6`) | Full QSB fade cycle duration in seconds. |
| `Poor Conditions` | Button | One-click toggle between simulated poor HF conditions (`QRN 40%` + `QSB` on) and clean conditions (`QRN 0%`, `QSB` off). |
| `WPM Down (F7)` | Button | Decreases `Char WPM` by `2` (minimum `5`) and announces the new speed. |
| `WPM Up (F8)` | Button | Increases `Char WPM` by `2` (maximum `60`) and announces the new speed. |
| `Play (F5)` | Button | Synthesizes and plays the text in `Text to transmit:` through NVDA's `WavePlayer`. |
| `Stop (F6)` | Button | Immediately cancels any active synthesis and halts playback. |
| `Export WAV...` | Button | Streams the synthesized Morse audio to a 16-bit mono 44100 Hz `.wav` file. |
| `Statistics...` | Button | Opens the **CW Master Pro - Statistics** dialog showing aggregate totals and the last 10 sessions. |
| `Settings...` | Button | Saves current settings and opens **NVDA Settings → CW Master Pro**. |
| `Help (F1)` | Button | Opens this manual (`readme.html`) in your default browser. |
| `Close` | Button | Stops playback, saves all preferences, and closes the window. |

---

## 4. Training Modes: Transmit, Receive, and Koch Method

CW Master Pro provides three structured training modes selectable in **Training mode:**.

### Transmit Mode

Use **Transmit** to listen to any text you enter, load from a preset, or generate with **Generate Groups** or **Practice QSO**. In Transmit mode, **Text to transmit:** is always visible and editable. When playback finishes normally, the session duration and speed are logged in **Statistics...**.

### Receive Mode (Listening Copy)

Use **Receive (listening copy)** to test your ear and measure copying accuracy:

1. Select `Receive (listening copy)` in **Training mode:**.
2. Optionally check **Mask text (blind copy)** so the transmitted text is replaced with `[Hidden in blind copy mode]` in the source box and cannot be read accidentally by NVDA speech or Braille.
3. Generate practice groups (`Ctrl+G`), generate a **Practice QSO**, or load a preset. When blind copy is active, focus moves automatically to **Your copied text (Receive / Koch):**.
4. Press `F5` to play. Receive mode prepends a short 350 ms lead-in so NVDA's speech announcement does not overlap the first Morse character.
5. Type what you hear into **Your copied text (Receive / Koch):** (case and spaces do not affect scoring).
6. Activate **Check Answer**. CW Master Pro aligns your text against the transmitted text using sequence matching (so missing a single letter does not penalize every following letter, while extra inserted characters are properly penalized) and announces: `You copied X of Y characters correctly, Z percent.`. The result is saved to **Statistics...**.

### Koch Method (40 Progressive Lessons)

The **Koch method** teaches Morse code at full character speed (typically `20 WPM`) from day one so you recognize character rhythms by sound rather than counting dots and dashes.

- **40 progressive lessons (G4FON / LCWO sequence):** Lesson 1 starts with 2 characters (`K M`). Each subsequent lesson adds 1 new character until Lesson 40 covers all 41 characters:

```
Lesson 1:  K M
Order:     K M R S U A P T L O W I . N J E F 0 Y ,
           V G 5 / Q 9 Z H 3 8 B ? 4 2 7 C 1 D 6 X =
```

- **Starting a lesson:** Activate **Start Lesson**. CW Master Pro stops any active audio, switches to `Koch method` and `Current Koch lesson`, generates groups using your current **Groups:** and **Size:** values, clears and focuses **Your copied text (Receive / Koch):**, announces `Lesson N: <chars>`, and begins playback automatically after a 350 ms lead-in.
- **90% advancement criterion:** After typing what you copied, activate **Check Answer**. If your accuracy is **90% or higher**, NVDA announces `Lesson N passed! You may advance to lesson N+1.` (or `Final lesson 40 mastered!` on Lesson 40). If below 90%, NVDA encourages you with `Reach 90 percent to advance.`.
- **Manual lesson navigation:** Advancement is never forced behind your back. Use **Next Lesson** and **Previous Lesson** whenever you are ready to move up or review an earlier lesson. Your current lesson and best accuracy score for every lesson are persisted automatically in `koch_progress.json`.

---

## 5. PARIS Timing, ARRL Farnsworth Method, and Raised-Cosine Audio

### Exact PARIS Timing Standard

CW Master Pro implements the international **PARIS** timing standard, where the reference word `PARIS ` equals exactly **50 dot units** (31 units of tones and intra-character spaces plus 19 units of inter-character and word spaces):

- **Dot (dit):** `1200 / Char WPM` milliseconds (for example, `60 ms` at `20 WPM`).
- **Dash (dah):** `3` dot units (`180 ms` at `20 WPM`).
- **Intra-character space** (between dots and dashes of the same character): `1` dot unit.
- **Inter-character space** (between characters of the same word): `3` dot units.
- **Inter-word space** (between words): `7` dot units.

### Official ARRL Farnsworth Method (W1NJM)

When **Farnsworth WPM** is set lower than **Char WPM**, each individual letter is still sent at the crisp rhythm of **Char WPM**, while the silent gaps between characters and between words are stretched proportionally so the overall word rate equals **Farnsworth WPM** exactly:

- **Extra spacing budget per PARIS word:** `Ta = (60000 / Farnsworth WPM) - (37200 / Char WPM)` milliseconds.
- **Stretched inter-character space:** `3 * Ta / 19` ms.
- **Stretched inter-word space:** `7 * Ta / 19` ms.

**Worked example (`20/10` WPM):** With `Char WPM = 20` and `Farnsworth WPM = 10`, each dot is `60 ms` (20 WPM character rhythm), `Ta = 6000 - 1860 = 4140 ms`, inter-character gaps stretch to `653.7 ms`, and inter-word gaps stretch to `1525.3 ms`—delivering an exact **10 WPM** effective speed. When `Farnsworth WPM` is equal to or greater than `Char WPM`, standard PARIS spacing at `Char WPM` is used.

### Raised-Cosine Click-Free Envelope

Hard-switched sine waves create harsh audible clicks ("key clicks") at the start and end of every dot and dash. CW Master Pro shapes every tone with a smooth **raised-cosine** (`cos^2` / Hann half-window) 5 ms attack and decay ramp, automatically clamped at high WPM so every tone starts and ends smoothly at zero amplitude.

### Supported Morse Characters, Prosigns, and Accents

CW Master Pro implements the full **ITU-R M.1677-1** International Morse table:

- **Letters and digits:** `A–Z` and `0–9`.
- **18 standard punctuation marks:** `. , ? ' ! / ( ) & : ; = + - _ " $ @`.
- **9 bracketed prosigns** sent as unbroken sequences without inter-character spacing: `<AR>`, `<SK>`, `<VA>`, `<BT>`, `<KN>`, `<AS>`, `<BK>`, `<SOS>`, and `<HH>`.
- **13 Latin accented CW characters:** `À`, `Å`, `Ä`, `Æ`, `Ç`, `Ć`, `É`, `È`, `Ñ`, `Ö`, `Ø`, `Ü`, and `ß`. Other Latin accented letters fold automatically to their base ASCII letter; unsupported symbols are cleanly skipped.

---

## 6. Band Conditions: QRN Noise, QSB Fading, and Poor Conditions

Real amateur radio HF bands are rarely quiet. CW Master Pro lets you train your ear for real-world copy:

- **QRN / Noise (%) (`0–100%`):** Mixes realistic continuous white atmospheric static into both tones and spaces using a pre-scaled random pool with irregular strides so you never hear repetitive looping artifacts. Set `0%` for clean studio audio.
- **QSB fading & QSB period (s) (`1–30` s, default `6` s):** Applies smooth sinusoidal ionospheric fading across the entire transmission, gently swinging signal amplitude between `10%` and `100%` over the configured cycle period.
- **Poor Conditions quick toggle:** Activate **Poor Conditions** to switch immediately to challenging HF conditions (**40% QRN** plus **QSB fading on**). Activate **Poor Conditions** a second time to restore clean band conditions (**QRN 0%**, **QSB off**).

---

## 7. Parametrizable Random Practice Groups

Use the group generator to create endless random drills tailored to your current goal:

- **Groups:** Choose from `1` to `100` groups (default `20`).
- **Size:** Choose from `1` to `8` characters per group (default `5`).
- **Alphabet:** Choose from five character sets:
  - `Letters (A-Z)` — uppercase English alphabet.
  - `Numbers (0-9)` — digits only, ideal for RST reports and serial numbers.
  - `Letters and numbers` — alphanumeric mix for callsign training.
  - `Letters, numbers, and punctuation` — `A–Z`, `0–9`, plus `.,?/=+-@`.
  - `Current Koch lesson` — restricts groups strictly to your active Koch lesson characters (automatically enforced whenever `Training mode` is `Koch method`).

Press `Ctrl+G` or activate **Generate Groups (Ctrl+G)** to generate a fresh drill. NVDA announces `Generated N groups of M characters.`.

---

## 8. Practice QSOs, Contest Serials, and Station Callsign

CW Master Pro can generate realistic on-air amateur radio exchanges with a single button:

- **Standard Practice QSO:** Leave **Contest serial** unchecked and activate **Practice QSO**. CW Master Pro generates realistic exchanges featuring `CQ`, `CQ DX`, DX callsigns, RST reports (`599`, `589`, `579`, `559`), operator names, QTH cities, rigs, `73`, and prosigns (`<KN>`, `<BT>`, `<AR>`, `<SK>`). NVDA announces `Practice QSO generated with <callsign>.`.
- **Contest QSO with Sequential Serials:** Check **Contest serial** and activate **Practice QSO** to generate contest exchanges containing a zero-padded 3-digit sequential serial number (for example `TEST DE W1AW 599 001 001 BK`). Each contest QSO automatically increments and saves the next serial number (`001`, `002`, `003`, ...), and NVDA announces `Contest QSO generated with serial NNN.`.
- **Station Callsign (Optional):** Open **NVDA menu → Preferences → Settings → CW Master Pro** (or activate **Settings...** in the trainer window) and enter your callsign in **Station callsign (optional):** (hint: `e.g., W1AW`). By default this field is **empty**, and Practice QSOs use the neutral placeholder `TEST` until you enter your own callsign.

### NVDA Settings Panel Reference

All defaults can also be configured in **NVDA Settings → CW Master Pro**:

| Setting | Default | Range / Options |
|---|---|---|
| `Station callsign (optional):` | Blank (`""`) | Up to 16 uppercase alphanumeric / `/` / `-` characters |
| `Character WPM:` | `20` | `5` to `60` |
| `Farnsworth WPM:` | `12` | `5` to `60` |
| `Tone pitch (Hz):` | `700` | `300` to `1200` |
| `Volume (%):` | `80` | `0` to `100` |
| `QRN / Noise (%):` | `0` | `0` to `100` |
| `Enable QSB fading` | Unchecked | Checked / Unchecked |
| `QSB fading period (seconds):` | `6` | `1` to `30` |
| `Default group count:` | `20` | `1` to `100` |
| `Default group size:` | `5` | `1` to `8` |
| `Default character set:` | `Letters (A-Z)` | 5 character sets |
| `Next contest serial number:` | `1` | `1` to `99999` |
| `Mask transmitted text in receive mode (blind copy)` | Unchecked | Checked / Unchecked |

---

## 9. Exporting Morse Audio to WAV

You can save any entered, generated, or preset text as a standard audio file for practice on a phone, MP3 player, or audio editor:

1. Enter or generate your practice text and configure speed, tone, volume, QRN, and QSB as desired.
2. Activate **Export WAV...**, choose a destination filename, and confirm.
3. NVDA announces `Exporting WAV file...` while CW Master Pro renders in a background thread and announces `WAV file exported successfully.` when done.

### Audio Specification and Safety

- **Format:** Standard RIFF WAVE, `44100 Hz`, mono (1 channel), 16-bit signed PCM (`s16le`).
- **Streaming & atomic writes:** Audio is streamed chunk by chunk to a temporary file and atomically renamed upon completion, so even long drills use minimal memory and closing the dialog cancels export cleanly without leaving a corrupt file.
- **Secure desktop protection:** WAV file export is automatically disabled on the Windows secure desktop.

---

## 10. Keyboard Shortcuts Reference

### Global NVDA Shortcuts

| Shortcut | Action | Notes |
|---|---|---|
| `NVDA+Alt+Shift+M` | Open the CW Master Pro Morse Code Trainer window | Verified conflict-free in NVDA `2026.3.3`. If already open, raises and focuses the window. |
| *(Unbound by default)* | Open CW Master Pro settings | Assign any custom shortcut in **NVDA menu → Preferences → Input Gestures → CW Master Pro**. |

### Trainer Window Shortcuts

All window shortcuts work regardless of which control currently has focus inside **CW Master Pro - Morse Code Training Station**:

| Shortcut | Action |
|---|---|
| `F5` | Play / transmit current text |
| `F6` | Stop audio playback immediately |
| `F7` | WPM Down — decrease Character WPM by `2` |
| `F8` | WPM Up — increase Character WPM by `2` |
| `Ctrl+G` | Generate random practice groups |
| `Ctrl+S` | Save current text as a named preset |
| `F1` | Open help documentation (`readme.html`) |
| `Esc` | Stop playback, save settings, and close the window |

---

## 11. Statistics and Saved Presets

### Session Statistics

Activate **Statistics...** to open **CW Master Pro - Statistics**:

- **Aggregate summary line:** Displays `Total sessions`, `Average accuracy`, `Best speed` (WPM), and `Total practice` (seconds) across all recorded sessions (up to 500 sessions retained internally).
- **Recent sessions (last 10):** Accessible report table showing the 10 most recent sessions (newest first) with columns **Date**, **Mode** (including `Koch L<N>` for Koch drills), **WPM** (`Char/Farnsworth`), **Accuracy** (`correct/total (pct%)`, or `N/A` for Transmit sessions), and **Duration**.
- **Clear History:** Erases all recorded statistics after an accessible Yes/No confirmation dialog.

### Saved Text Presets

- **Saving a preset:** Press `Ctrl+S` or activate **Save Preset (Ctrl+S)**, enter a descriptive name (for example `CQ DX Call` or `My Callsign`), and press `Enter`.
- **Loading or deleting a preset:** Activate **Manage Presets...** to open **Manage CW Presets**. Select a preset in **Saved presets:** and activate **Load** to place it in the trainer, or activate **Delete** (with Yes/No confirmation) to remove it permanently.

---

## 12. Data Storage and Privacy

### Where Your Data Is Stored

All user settings and data remain inside NVDA's own configuration directory (`<configPath>`: `%APPDATA%\nvda\` on installed NVDA, or `<NVDA portable folder>\userConfig\` on portable copies):

| Location | Contents |
|---|---|
| `config.conf["cwmaster"]` | Scalar user preferences (registered via `config.configSections` on NVDA `2026.3+` and `config.conf.spec` on NVDA `2026.1`–`2026.2`). |
| `<configPath>\cwmaster\config.json` | Atomic JSON backup/fallback of your scalar preferences. |
| `<configPath>\cwmaster\koch_progress.json` | Current Koch lesson number (`1–40`) and best accuracy score per lesson. |
| `<configPath>\cwmaster\stats.json` | Training session history (up to 500 records). |
| `<configPath>\cwMaster_presets.json` | Saved named CW text presets. |

### Privacy, Security, and Uninstallation

- **100% offline:** CW Master Pro makes zero network requests and sends zero telemetry.
- **Read-only and secure desktop safety:** Disk writes respect `NVDAState.shouldWriteToDisk()`, and WAV export and external browser help are disabled automatically on the Windows secure desktop.
- **Data preserved on uninstall:** Uninstalling CW Master Pro unregisters its configuration section cleanly and **never** silently deletes your presets, Koch progress, or statistics files.

---

## 13. Troubleshooting and FAQ

### I press Play (F5) and hear nothing

1. Check **Volume (%)** in the trainer window (must be greater than `0`, default `80`).
2. Check **Tone (Hz)** (try `700 Hz`, right in the middle of human hearing).
3. Make sure your text contains valid Morse characters (`A–Z`, `0–9`, supported punctuation, or prosigns). If not, NVDA announces `No transmittable Morse characters found.`.
4. Check NVDA's selected audio output device and Windows Volume Mixer—CW Master Pro plays audio through NVDA's `WavePlayer` (`AudioPurpose.SOUNDS`).

### Audio stops early, overlaps, or will not start a second time

CW Master Pro prevents overlapping transmissions: if audio is already playing and you press `F5`, NVDA announces `Playback is already in progress. Press F6 to stop.`. Press `F6` first to cancel playback immediately, then press `F5` again.

### Why is the text in "Text to transmit:" not read aloud or showing "[Hidden in blind copy mode]"?

You have **Mask text (blind copy)** checked while in **Receive (listening copy)** or **Koch method** mode. This intentionally hides the answer so you can copy strictly by ear. Uncheck **Mask text (blind copy)** or switch to **Transmit** mode whenever you want to read or edit the source text directly.

### How does CW Master Pro work with NVDA 2026.1 through 2026.3.3?

CW Master Pro 1.0.0 is built specifically for 64-bit NVDA `2026.1`–`2026.3.3` (Python 3.13+). It uses `config.configSections` automatically on NVDA `2026.3+`, falls back cleanly to `config.conf.spec` on NVDA `2026.1`/`2026.2`, uses modern `gui.message.MessageDialog` confirmations, and uses the conflict-free global shortcut `NVDA+Alt+Shift+M`.

### Why does Farnsworth speed not change when I set Farnsworth WPM higher than Char WPM?

By definition, Farnsworth spacing only slows down the gaps between characters and words when `Farnsworth WPM` is **lower** than `Char WPM`. If `Farnsworth WPM` is equal to or higher than `Char WPM`, standard PARIS timing at `Char WPM` is used.

### Why can I not export WAV files or open Help on the lock screen / UAC prompt?

For security, NVDA restricts external file dialogs and browser launches on the Windows secure desktop. Return to your normal desktop session to export WAV files or view help in your browser.

---

## 14. License and Credits

- **Author:** Melhym Quemel (`mpquemel@gmail.com`)
- **Version:** 1.0.0
- **Project page:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)
- **Standards & methods implemented:** ITU-R M.1677-1 International Morse Code, official ARRL (W1NJM) Farnsworth timing, and the classic 40-lesson G4FON / LCWO Koch character sequence.
- **License:** CW Master Pro is free software distributed under the **GNU General Public License version 2 (GPL v2)**. See the `LICENSE` file bundled with the add-on or visit [https://www.gnu.org/licenses/gpl-2.0.html](https://www.gnu.org/licenses/gpl-2.0.html).
