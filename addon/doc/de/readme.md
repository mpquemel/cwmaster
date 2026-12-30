# CW Master Pro — Barrierefreier Morsecode-Trainer für den Amateurfunk

- **Autor:** Melhym Quemel (`mpquemel@gmail.com`)
- **Version:** 1.0.0
- **Kompatibilität:** NVDA 2026.1 bis 2026.3.3 (64-Bit, Windows, Python 3.13+)
- **Lizenz:** GNU General Public License v2 (GPL v2)
- **Projektseite:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)

---

## Inhaltsverzeichnis

- [1. Was CW Master Pro ist und für wen es gedacht ist](#1-was-cw-master-pro-ist-und-für-wen-es-gedacht-ist)
- [2. Schnellstart](#2-schnellstart)
- [3. Das Fenster der Trainingsstation](#3-das-fenster-der-trainingsstation)
- [4. Trainingsmodi: Geben, Hören und Koch-Methode](#4-trainingsmodi-geben-hören-und-koch-methode)
- [5. PARIS-Timing, ARRL-Farnsworth-Methode und Raised-Cosine-Audio](#5-paris-timing-arrl-farnsworth-methode-und-raised-cosine-audio)
- [6. Bandbedingungen: QRN-Rauschen, QSB-Fading und schlechte Bedingungen](#6-bandbedingungen-qrn-rauschen-qsb-fading-und-schlechte-bedingungen)
- [7. Parametrisierbare Zufalls-Übungsgruppen](#7-parametrisierbare-zufalls-übungsgruppen)
- [8. Übungs-QSOs, Contest-Seriennummern und Stationsrufzeichen](#8-übungs-qsos-contest-seriennummern-und-stationsrufzeichen)
- [9. Morse-Audio als WAV exportieren](#9-morse-audio-als-wav-exportieren)
- [10. Übersicht der Tastenkombinationen](#10-übersicht-der-tastenkombinationen)
- [11. Statistiken und gespeicherte Voreinstellungen](#11-statistiken-und-gespeicherte-voreinstellungen)
- [12. Datenspeicherung und Datenschutz](#12-datenspeicherung-und-datenschutz)
- [13. Fehlerbehebung und häufig gestellte Fragen (FAQ)](#13-fehlerbehebung-und-häufig-gestellte-fragen-faq)
- [14. Lizenz und Danksagung](#14-lizenz-und-danksagung)

---

## 1. Was CW Master Pro ist und für wen es gedacht ist

CW Master Pro ist ein barrierefreier Morsecode-(CW-)Trainer und ein PCM-Audiosynthesizer in reinem Python, der speziell für den Screenreader NVDA entwickelt wurde. Jeder Arbeitsablauf – vom Anhören sauberer Morsezeichen mit Raised-Cosine-Hüllkurve über Blindkopie-Hörübungen mit zeichenweiser Genauigkeitsbewertung und das Durcharbeiten aller 40 Lektionen der Koch-Methode bis hin zum Üben realistischer Amateurfunk-QSOs und dem Exportieren von WAV-Übungsdateien – ist konsequent für eine flüssige Bedienung per Tastatur, Sprachausgabe und Braillezeile ausgelegt.

CW Master Pro richtet sich an:

- **Blinde und sehbehinderte Funkamateure**, die CW von Grund auf erlernen, ihre Gehörlese-Geschwindigkeit steigern oder sich unter realistischem Kurzwellen-Rauschen (QRN) und ionosphärischem Fading (QSB) auf Conteste vorbereiten möchten.
- **Sehende und blinde Morsebegeisterte**, die sich eine schlanke CW-Trainingsstation ohne externe Abhängigkeiten direkt in NVDA wünschen – mit mathematisch exaktem PARIS-Timing und offiziellem ARRL-Farnsworth-Abstand.
- **Ausbilder und Ortsverbände**, die individuelle Übungstexte, zufällige Zeichengruppen und WAV-Dateien mit 44100 Hz zum Offline-Üben erstellen möchten.

### Systemanforderungen

- **Screenreader:** NVDA `2026.1` bis `2026.3.3` (64-Bit, Python 3.13+).
- **Betriebssystem:** Microsoft Windows (64-Bit, passend zu Ihrer NVDA-Installation).
- **Keine externen Abhängigkeiten:** Morse-Encoder, PCM-Audiosynthesizer, Sitzungsverwaltung und WAV-Exporter sind zu 100 % in der Python-Standardbibliothek implementiert. Es sind weder Internetzugang noch zusätzliche Pakete erforderlich.

### Installation

#### Installation über den NVDA-Add-on-Store

1. Öffnen Sie das NVDA-Menü mit `NVDA+N`.
2. Navigieren Sie zu **Werkzeuge** und wählen Sie **Add-on-Store...**.
3. Wechseln Sie zur Registerkarte **Verfügbare Erweiterungen**, suchen Sie nach `cwMaster` oder `CW Master Pro` und wählen Sie **CW Master Pro** aus.
4. Aktivieren Sie **Installieren**, warten Sie, bis der Download abgeschlossen ist, und starten Sie NVDA neu, sobald Sie dazu aufgefordert werden.

#### Installation aus einer `.nvda-addon`-Datei

1. Laden Sie `cwMaster-1.0.0.nvda-addon` in einen geeigneten Ordner herunter.
2. Öffnen Sie die Datei direkt im Windows-Explorer mit der `Eingabetaste`, **oder** öffnen Sie **NVDA-Menü → Werkzeuge → Add-on-Store...**, aktivieren Sie **Aus externer Quelle installieren...** und wählen Sie `cwMaster-1.0.0.nvda-addon` aus.
3. Bestätigen Sie die Installation mit **Ja** und starten Sie NVDA anschließend neu, damit die Erweiterung, der Eintrag im Werkzeuge-Menü, der Einstellungsbereich und der globale Kurzbefehl geladen werden.

---

## 2. Schnellstart

Mit diesen Schritten hören Sie in weniger als einer Minute Ihre erste Morseaussendung:

1. Drücken Sie von überall in Windows `NVDA+Alt+Shift+M`, **oder** öffnen Sie **NVDA-Menü (`NVDA+N`) → Werkzeuge → CW Master Pro...**.
2. Das Fenster **CW Master Pro - Morsecode-Trainingsstation** öffnet sich mit dem Tastaturfokus direkt im Eingabefeld **Zu gebender Text:**.
3. Geben Sie einen Übungstext ein, zum Beispiel `CQ CQ DE W1AW K`, oder drücken Sie `Ctrl+G`, um sofort zufällige Übungsgruppen zu erzeugen.
4. Drücken Sie `F5` (oder aktivieren Sie **Abspielen (F5)**), um das Morse-Audio zu synthetisieren und anzuhören. NVDA sagt `Geben (X.X Sekunden).` an und startet die Wiedergabe.
5. Drücken Sie jederzeit `F6` (oder aktivieren Sie **Stopp (F6)**), um die Wiedergabe sofort abzubrechen.
6. Drücken Sie `F7`, um die Geschwindigkeit um 2 WPM zu senken, oder `F8`, um sie um 2 WPM zu erhöhen. Drücken Sie `Esc` (oder aktivieren Sie **Schließen**), wenn Sie fertig sind – Ihre Einstellungen werden automatisch gespeichert.

---

## 3. Das Fenster der Trainingsstation

Beim Öffnen des Dialogs **CW Master Pro - Morsecode-Trainingsstation** liegt der Fokus auf **Zu gebender Text:**. Sie können mit `Tab` und `Umschalt+Tab` durch alle Steuerelemente navigieren oder mit den üblichen Windows-`Alt`-Zugriffstasten direkt dorthin springen.

### Steuerelemente nach Bereich

| Steuerelement | Bereich / Optionen | Zweck |
|---|---|---|
| `Trainingsmodus:` | `Geben`, `Hören (Gehörlesen)`, `Koch-Methode` | Wählt den aktiven Trainingsablauf. Beim Wechsel zu `Koch-Methode` wird automatisch `Aktuelle Koch-Lektion` als Alphabet ausgewählt. |
| `Text verbergen (Blindkopie)` | Kontrollkästchen (standardmäßig deaktiviert) | Verbirgt im Modus `Hören` oder `Koch` den gegebenen Text im Feld `Zu gebender Text:` (zeigt `[Im Blindkopie-Modus verborgen]` an und sperrt die Bearbeitung), damit Sprachausgabe und Braillezeile die Lösung nicht verraten. |
| `Zu gebender Text:` | Mehrzeiliges Textfeld | Quelltext für die Synthese oder verdeckter Platzhalter im Blindkopie-Modus. Erhält beim Öffnen des Fensters den Anfangsfokus. |
| `Ihr mitgeschriebener Text (Hören / Koch):` | Mehrzeiliges Textfeld | Hier geben Sie bei Hör- und Koch-Übungen ein, was Sie nach Gehör aufgenommen haben. |
| `Antwort prüfen` | Schaltfläche | Vergleicht Ihren mitgeschriebenen Text mit dem gegebenen Text, sagt den Genauigkeitsbericht an, aktualisiert Koch-Bestwerte und protokolliert die Sitzung. |
| `Lektion starten` | Schaltfläche | Wechselt zur Koch-Methode, erzeugt Gruppen für die aktuelle Koch-Lektion, setzt den Fokus auf das Eingabefeld für den mitgeschriebenen Text, sagt die Zeichen der Lektion an und startet die Wiedergabe automatisch. |
| `Nächste Lektion` | Schaltfläche | Geht zur nächsten Koch-Lektion weiter (bis Lektion 40), speichert den Fortschritt und sagt die enthaltenen Zeichen an. |
| `Vorherige Lektion` | Schaltfläche | Geht zur vorherigen Koch-Lektion zurück (bis Lektion 1), speichert den Fortschritt und sagt die enthaltenen Zeichen an. |
| Koch-Statusanzeige | Schreibgeschützter Text | Zeigt `Lektion N/40: <Zeichen> (Bestwert: X %)` für die aktive Koch-Lektion an. |
| `Gruppen:` | `1` bis `100` (Standard `20`) | Anzahl der zufälligen Übungsgruppen, die über **Gruppen erzeugen** oder **Lektion starten** generiert werden. |
| `Größe:` | `1` bis `8` (Standard `5`) | Anzahl der Zeichen innerhalb jeder erzeugten Gruppe. |
| `Alphabet:` | 5 Zeichensätze (Standard `Buchstaben (A-Z)`) | Bestimmt, aus welchem Zeichenvorrat **Gruppen erzeugen** schöpft. |
| `Gruppen erzeugen (Ctrl+G)` | Schaltfläche | Erzeugt zufällige Übungsgruppen gemäß Anzahl, Größe und Alphabet und leert das Feld für Ihren mitgeschriebenen Text. |
| `Übungs-QSO` | Schaltfläche | Erzeugt ein realistisches Amateurfunk-CW-QSO – oder einen Contest-Rapport, wenn `Contest-Seriennummer` aktiviert ist. |
| `Contest-Seriennummer` | Kontrollkästchen (standardmäßig deaktiviert) | Wenn aktiviert, erzeugt **Übungs-QSO** Contest-Austausche mit einer dreistelligen fortlaufenden Seriennummer (`599 001`, `599 002`, ...). |
| `Voreinstellung speichern (Ctrl+S)` | Schaltfläche | Fragt nach einem Namen und speichert den aktuellen Text als wiederverwendbare Voreinstellung. |
| `Voreinstellungen verwalten...` | Schaltfläche | Öffnet den Dialog **CW-Voreinstellungen verwalten** zum Laden oder Löschen gespeicherter Voreinstellungen. |
| `Zeichen-WPM:` | `5` bis `60` (Standard `20`) | Zeichengeschwindigkeit in Wörtern pro Minute (bestimmt die einzelne Punkt- und Strichlänge). |
| `Farnsworth-WPM:` | `5` bis `60` (Standard `12`) | Effektive Gesamtgeschwindigkeit mit ARRL-Farnsworth-Abstand, sofern niedriger als `Zeichen-WPM` eingestellt. |
| `Ton (Hz):` | `300` bis `1200` (Standard `700`) | Tonhöhe des CW-Signals in Hertz. |
| `Lautstärke (%):` | `0` bis `100` (Standard `80`) | Ausgangsamplitude des synthetisierten CW-Audios in Prozent. |
| `QRN / Rauschen (%):` | `0` bis `100` (Standard `0`) | Pegel des atmosphärischen weißen Hintergrundrauschens. |
| `QSB-Fading` | Kontrollkästchen (standardmäßig deaktiviert) | Aktiviert kontinuierliches sinusförmiges ionosphärisches Signalschwund-Fading. |
| `QSB-Periode (s):` | `1` bis `30` (Standard `6`) | Dauer eines vollständigen QSB-Fading-Zyklus in Sekunden. |
| `Schlechte Bedingungen` | Schaltfläche | Umschalter per Klick zwischen simulierten schlechten Kurzwellenbedingungen (`QRN 40 %` + `QSB` ein) und sauberen Bedingungen (`QRN 0 %`, `QSB` aus). |
| `WPM senken (F7)` | Schaltfläche | Verringert `Zeichen-WPM` um `2` (Minimum `5`) und sagt die neue Geschwindigkeit an. |
| `WPM erhöhen (F8)` | Schaltfläche | Erhöht `Zeichen-WPM` um `2` (Maximum `60`) und sagt die neue Geschwindigkeit an. |
| `Abspielen (F5)` | Schaltfläche | Synthetisiert den Text aus `Zu gebender Text:` und gibt ihn über NVDAs `WavePlayer` wieder. |
| `Stopp (F6)` | Schaltfläche | Bricht jede laufende Synthese sofort ab und stoppt die Wiedergabe. |
| `WAV exportieren...` | Schaltfläche | Schreibt das synthetisierte Morse-Audio als Stream in eine 16-Bit-Mono-`.wav`-Datei mit 44100 Hz. |
| `Statistiken...` | Schaltfläche | Öffnet den Dialog **CW Master Pro - Statistiken** mit Gesamtwerten und den letzten 10 Sitzungen. |
| `Einstellungen...` | Schaltfläche | Speichert die aktuellen Einstellungen und öffnet **NVDA-Einstellungen → CW Master Pro**. |
| `Hilfe (F1)` | Schaltfläche | Öffnet dieses Handbuch (`readme.html`) im Standardbrowser. |
| `Schließen` | Schaltfläche | Stoppt die Wiedergabe, speichert alle Einstellungen und schließt das Fenster. |

---

## 4. Trainingsmodi: Geben, Hören und Koch-Methode

CW Master Pro bietet drei strukturierte Trainingsmodi, die unter **Trainingsmodus:** ausgewählt werden.

### Modus Geben

Verwenden Sie **Geben**, um beliebigen selbst eingegebenen Text, eine geladene Voreinstellung oder Texte aus **Gruppen erzeugen** bzw. **Übungs-QSO** anzuhören. Im Modus Geben ist **Zu gebender Text:** immer sichtbar und bearbeitbar. Nach normalem Abschluss der Wiedergabe werden Dauer und Geschwindigkeit in **Statistiken...** protokolliert.

### Modus Hören (Gehörlesen)

Verwenden Sie **Hören (Gehörlesen)**, um Ihr Gehör zu testen und Ihre Aufnahmegenauigkeit zu messen:

1. Wählen Sie unter **Trainingsmodus:** die Option `Hören (Gehörlesen)`.
2. Aktivieren Sie optional **Text verbergen (Blindkopie)**, sodass der gegebene Text im Quellfeld durch `[Im Blindkopie-Modus verborgen]` ersetzt wird und nicht versehentlich von NVDAs Sprachausgabe oder Braillezeile vorgelesen wird.
3. Erzeugen Sie Übungsgruppen (`Ctrl+G`), ein **Übungs-QSO** oder laden Sie eine Voreinstellung. Bei aktivierter Blindkopie springt der Fokus automatisch zu **Ihr mitgeschriebener Text (Hören / Koch):**.
4. Drücken Sie `F5` zum Abspielen. Der Hören-Modus stellt eine kurze Vorlaufpause von 350 ms voran, damit NVDAs Sprachansage nicht das erste Morsezeichen überdeckt.
5. Tippen Sie das Gehörte in **Ihr mitgeschriebener Text (Hören / Koch):** ein (Groß-/Kleinschreibung und Leerzeichen beeinflussen die Bewertung nicht).
6. Aktivieren Sie **Antwort prüfen**. CW Master Pro gleicht Ihre Eingabe per Sequenzabgleich mit dem gegebenen Text ab (sodass ein einzelner ausgelassener Buchstabe nicht alle nachfolgenden Zeichen als Fehler wertet, während zusätzlich eingefügte Zeichen korrekt abgezogen werden) und sagt an: `Sie haben X von Y Zeichen richtig mitgeschrieben, Z Prozent.`. Das Ergebnis wird in **Statistiken...** gespeichert.

### Koch-Methode (40 aufeinander aufbauende Lektionen)

Die **Koch-Methode** vermittelt Morsecode von Anfang an bei voller Zeichengeschwindigkeit (typischerweise `20 WPM`), damit Sie die Zeichen am Klangrhythmus erkennen, statt Punkte und Striche mitzuzählen.

- **40 fortschreitende Lektionen (G4FON-/LCWO-Reihenfolge):** Lektion 1 beginnt mit 2 Zeichen (`K M`). Jede weitere Lektion fügt 1 neues Zeichen hinzu, bis Lektion 40 alle 41 Zeichen umfasst:

```
Lektion 1:   K M
Reihenfolge: K M R S U A P T L O W I . N J E F 0 Y ,
             V G 5 / Q 9 Z H 3 8 B ? 4 2 7 C 1 D 6 X =
```

- **Eine Lektion starten:** Aktivieren Sie **Lektion starten**. CW Master Pro stoppt jede laufende Wiedergabe, wechselt zu `Koch-Methode` und `Aktuelle Koch-Lektion`, erzeugt Gruppen mit Ihren aktuellen Werten für **Gruppen:** und **Größe:**, leert und fokussiert **Ihr mitgeschriebener Text (Hören / Koch):**, sagt `Lektion N: <Zeichen>` an und startet nach einer Vorlaufpause von 350 ms automatisch die Wiedergabe.
- **90-%-Aufstiegskriterium:** Nachdem Sie Ihre Aufnahme eingetippt haben, aktivieren Sie **Antwort prüfen**. Bei einer Genauigkeit von **90 % oder höher** sagt NVDA `Lektion N bestanden! Sie können zu Lektion N+1 weitergehen.` an (oder `Abschlusslektion 40 gemeistert!` bei Lektion 40). Liegt der Wert unter 90 %, ermutigt NVDA Sie mit `Erreichen Sie 90 Prozent, um weiterzukommen.`.
- **Manuelle Lektionsnavigation:** Ein Wechsel erfolgt niemals ungefragt im Hintergrund. Verwenden Sie **Nächste Lektion** und **Vorherige Lektion**, wann immer Sie weitergehen oder eine frühere Lektion wiederholen möchten. Ihre aktuelle Lektion sowie der Bestwert für jede Lektion werden automatisch in `koch_progress.json` gespeichert.

---

## 5. PARIS-Timing, ARRL-Farnsworth-Methode und Raised-Cosine-Audio

### Exakter PARIS-Timing-Standard

CW Master Pro setzt den internationalen **PARIS**-Timing-Standard um, bei dem das Referenzwort `PARIS ` exakt **50 Punkte-Einheiten** entspricht (31 Einheiten aus Tönen und Zeichen-Innenabständen plus 19 Einheiten aus Buchstaben- und Wortabständen):

- **Punkt (Dit):** `1200 / Zeichen-WPM` Millisekunden (zum Beispiel `60 ms` bei `20 WPM`).
- **Strich (Dah):** `3` Punkte-Einheiten (`180 ms` bei `20 WPM`).
- **Abstand innerhalb eines Zeichens** (zwischen Punkten und Strichen desselben Zeichens): `1` Punkte-Einheit.
- **Zeichenabstand** (zwischen Zeichen desselben Wortes): `3` Punkte-Einheiten.
- **Wortabstand** (zwischen Wörtern): `7` Punkte-Einheiten.

### Offizielle ARRL-Farnsworth-Methode (W1NJM)

Wenn **Farnsworth-WPM** niedriger als **Zeichen-WPM** eingestellt ist, wird jedes einzelne Zeichen weiterhin im knackigen Rhythmus von **Zeichen-WPM** gegeben, während die stillen Pausen zwischen Zeichen und Wörtern proportional gedehnt werden, sodass die effektive Wortgeschwindigkeit exakt **Farnsworth-WPM** entspricht:

- **Zusätzliches Pausenbudget pro PARIS-Wort:** `Ta = (60000 / Farnsworth-WPM) - (37200 / Zeichen-WPM)` Millisekunden.
- **Gedehnter Zeichenabstand:** `3 * Ta / 19` ms.
- **Gedehnter Wortabstand:** `7 * Ta / 19` ms.

**Rechenbeispiel (`20/10` WPM):** Bei `Zeichen-WPM = 20` und `Farnsworth-WPM = 10` dauert jeder Punkt `60 ms` (Zeichenrhythmus von 20 WPM), `Ta = 6000 - 1860 = 4140 ms`, die Zeichenabstände dehnen sich auf `653,7 ms` und die Wortabstände auf `1525,3 ms` – das ergibt exakt **10 WPM** effektive Geschwindigkeit. Ist `Farnsworth-WPM` größer oder gleich `Zeichen-WPM`, wird das reguläre PARIS-Timing bei `Zeichen-WPM` verwendet.

### Knackfreie Raised-Cosine-Hüllkurve

Hart ein- und ausgeschaltete Sinustöne erzeugen unangenehme hörbare Tastklicks am Anfang und Ende jedes Punkts und Strichs. CW Master Pro formt jeden Ton mit einer weichen **Raised-Cosine**-Flanke (`cos^2` / Hann-Halbfenster) von 5 ms Ein- und Ausschwingzeit, die bei hohen Geschwindigkeiten automatisch begrenzt wird, sodass jeder Ton sauber bei Nullamplitude beginnt und endet.

### Unterstützte Morsezeichen, Prosigns und Sonderzeichen

CW Master Pro implementiert die vollständige internationale Morsetabelle **ITU-R M.1677-1**:

- **Buchstaben und Ziffern:** `A–Z` und `0–9`.
- **18 Standard-Satzzeichen:** `. , ? ' ! / ( ) & : ; = + - _ " $ @`.
- **9 eingeklammerte Prosigns**, die als zusammenhängende Zeichenfolge ohne Zwischenraum gegeben werden: `<AR>`, `<SK>`, `<VA>`, `<BT>`, `<KN>`, `<AS>`, `<BK>`, `<SOS>` und `<HH>`.
- **13 lateinische CW-Sonderzeichen:** `À`, `Å`, `Ä`, `Æ`, `Ç`, `Ć`, `É`, `È`, `Ñ`, `Ö`, `Ø`, `Ü` und `ß`. Weitere lateinische Akzentbuchstaben werden automatisch auf ihren ASCII-Grundbuchstaben abgebildet; nicht unterstützte Symbole werden sauber übersprungen.

---

## 6. Bandbedingungen: QRN-Rauschen, QSB-Fading und schlechte Bedingungen

Reale Amateurfunk-Kurzwellenbänder sind selten vollkommen ruhig. Mit CW Master Pro können Sie Ihr Gehör für den praktischen Funkbetrieb schulen:

- **QRN / Rauschen (%) (`0–100 %`):** Mischt realistisches kontinuierliches weißes atmosphärisches Rauschen sowohl in die Töne als auch in die Pausen über einen vorskalierbaren Zufallspool mit unregelmäßigen Schrittweiten, sodass keinerlei sich wiederholende Schleifen hörbar werden. Stellen Sie `0 %` für sauberes Studioaudio ein.
- **QSB-Fading & QSB-Periode (s) (`1–30` s, Standard `6` s):** Wendet ein weiches sinusförmiges ionosphärisches Fading über die gesamte Aussendung an, das die Signalamplitude über die eingestellte Zyklusdauer sanft zwischen `10 %` und `100 %` schwanken lässt.
- **Schnellschalter Schlechte Bedingungen:** Aktivieren Sie **Schlechte Bedingungen**, um sofort auf anspruchsvolle Kurzwellenbedingungen (**40 % QRN** plus **QSB-Fading ein**) umzuschalten. Aktivieren Sie **Schlechte Bedingungen** ein zweites Mal, um wieder saubere Bandbedingungen (**QRN 0 %**, **QSB aus**) herzustellen.

---

## 7. Parametrisierbare Zufalls-Übungsgruppen

Mit dem Gruppengenerator erstellen Sie beliebig viele Zufallsübungen passend zu Ihrem aktuellen Lernziel:

- **Gruppen:** Wählen Sie zwischen `1` und `100` Gruppen (Standard `20`).
- **Größe:** Wählen Sie zwischen `1` und `8` Zeichen pro Gruppe (Standard `5`).
- **Alphabet:** Wählen Sie aus fünf Zeichensätzen:
  - `Buchstaben (A-Z)` — Großbuchstaben des lateinischen Alphabets.
  - `Ziffern (0-9)` — ausschließlich Ziffern, ideal für RST-Rapporte und Seriennummern.
  - `Buchstaben und Ziffern` — alphanumerische Mischung für das Rufzeichentraining.
  - `Buchstaben, Ziffern und Satzzeichen` — `A–Z`, `0–9` sowie `.,?/=+-@`.
  - `Aktuelle Koch-Lektion` — beschränkt Gruppen strikt auf die Zeichen Ihrer aktiven Koch-Lektion (wird im Trainingsmodus `Koch-Methode` automatisch erzwungen).

Drücken Sie `Ctrl+G` oder aktivieren Sie **Gruppen erzeugen (Ctrl+G)**, um eine neue Übung zu generieren. NVDA sagt `N Gruppen mit je M Zeichen erzeugt.` an.

---

## 8. Übungs-QSOs, Contest-Seriennummern und Stationsrufzeichen

CW Master Pro erzeugt auf Knopfdruck realistische Amateurfunk-QSOs:

- **Standard-Übungs-QSO:** Lassen Sie **Contest-Seriennummer** deaktiviert und aktivieren Sie **Übungs-QSO**. CW Master Pro erzeugt realistische Funkverbindungen mit `CQ`, `CQ DX`, DX-Rufzeichen, RST-Rapporten (`599`, `589`, `579`, `559`), Operatornamen, QTH-Städten, Transceivern, `73` und Prosigns (`<KN>`, `<BT>`, `<AR>`, `<SK>`). NVDA sagt `Übungs-QSO mit <Rufzeichen> erzeugt.` an.
- **Contest-QSO mit fortlaufender Seriennummer:** Aktivieren Sie **Contest-Seriennummer** und anschließend **Übungs-QSO**, um Contest-Rapporte mit einer dreistelligen, mit führenden Nullen aufgefüllten Seriennummer zu erzeugen (zum Beispiel `TEST DE W1AW 599 001 001 BK`). Jedes Contest-QSO erhöht und speichert die nächste Seriennummer automatisch (`001`, `002`, `003`, ...), und NVDA sagt `Contest-QSO mit Seriennummer NNN erzeugt.` an.
- **Stationsrufzeichen (optional):** Öffnen Sie **NVDA-Menü → Einstellungen → Einstellungen... → CW Master Pro** (oder aktivieren Sie **Einstellungen...** im Trainerfenster) und tragen Sie Ihr Rufzeichen unter **Stationsrufzeichen (optional):** ein (Hinweis: `z. B. W1AW`). Standardmäßig ist dieses Feld **leer**, und Übungs-QSOs verwenden den neutralen Platzhalter `TEST`, bis Sie Ihr eigenes Rufzeichen hinterlegen.

### Übersicht der NVDA-Einstellungen

Alle Standardwerte lassen sich auch unter **NVDA-Einstellungen → CW Master Pro** konfigurieren:

| Einstellung | Standard | Bereich / Optionen |
|---|---|---|
| `Stationsrufzeichen (optional):` | Leer (`""`) | Bis zu 16 alphanumerische Großbuchstaben / `/` / `-` |
| `Zeichen-WPM:` | `20` | `5` bis `60` |
| `Farnsworth-WPM:` | `12` | `5` bis `60` |
| `Tonhöhe (Hz):` | `700` | `300` bis `1200` |
| `Lautstärke (%):` | `80` | `0` bis `100` |
| `QRN / Rauschen (%):` | `0` | `0` bis `100` |
| `QSB-Fading aktivieren` | Deaktiviert | Aktiviert / Deaktiviert |
| `QSB-Fading-Periode (Sekunden):` | `6` | `1` bis `30` |
| `Standard-Gruppenanzahl:` | `20` | `1` bis `100` |
| `Standard-Gruppengröße:` | `5` | `1` bis `8` |
| `Standard-Zeichensatz:` | `Buchstaben (A-Z)` | 5 Zeichensätze |
| `Nächste Contest-Seriennummer:` | `1` | `1` bis `99999` |
| `Gegebenen Text im Hörmodus verbergen (Blindkopie)` | Deaktiviert | Aktiviert / Deaktiviert |

---

## 9. Morse-Audio als WAV exportieren

Sie können jeden eingegebenen, erzeugten oder aus einer Voreinstellung geladenen Text als Standard-Audiodatei für das Üben auf dem Smartphone, MP3-Player oder in einem Audioeditor speichern:

1. Geben Sie Ihren Übungstext ein oder erzeugen Sie ihn und stellen Sie Geschwindigkeit, Tonhöhe, Lautstärke, QRN und QSB wie gewünscht ein.
2. Aktivieren Sie **WAV exportieren...**, wählen Sie einen Zielpfad und Dateinamen und bestätigen Sie.
3. NVDA sagt `WAV-Datei wird exportiert...` an, während CW Master Pro die Datei in einem Hintergrund-Thread erzeugt, und meldet bei Abschluss `WAV-Datei erfolgreich exportiert.`.

### Audiospezifikation und Sicherheit

- **Format:** Standard-RIFF-WAVE, `44100 Hz`, Mono (1 Kanal), 16-Bit-PCM mit Vorzeichen (`s16le`).
- **Streaming und atomares Schreiben:** Das Audio wird blockweise in eine temporäre Datei gestreamt und erst nach vollständigem Abschluss atomar umbenannt. Dadurch benötigen selbst lange Übungen kaum Arbeitsspeicher, und ein Schließen des Dialogs bricht den Export sauber ab, ohne eine beschädigte Datei zu hinterlassen.
- **Schutz auf dem sicheren Desktop:** Der WAV-Dateiexport ist auf dem sicheren Desktop von Windows automatisch deaktiviert.

---

## 10. Übersicht der Tastenkombinationen

### Globale NVDA-Kurzbefehle

| Tastenkombination | Aktion | Hinweise |
|---|---|---|
| `NVDA+Alt+Shift+M` | Öffnet das Morsecode-Trainer-Fenster von CW Master Pro | Konfliktfrei geprüft in NVDA `2026.3.3`. Ist das Fenster bereits geöffnet, wird es in den Vordergrund geholt und fokussiert. |
| *(Standardmäßig nicht belegt)* | Öffnet die Einstellungen von CW Master Pro | Weisen Sie eine eigene Tastenkombination unter **NVDA-Menü → Einstellungen → Tastenbefehle... → CW Master Pro** zu. |

### Tastenkombinationen im Trainerfenster

Alle Fenster-Tastenkombinationen funktionieren unabhängig davon, welches Steuerelement in **CW Master Pro - Morsecode-Trainingsstation** gerade den Fokus hat:

| Tastenkombination | Aktion |
|---|---|
| `F5` | Aktuellen Text abspielen / geben |
| `F6` | Audiowiedergabe sofort stoppen |
| `F7` | WPM senken — verringert Zeichen-WPM um `2` |
| `F8` | WPM erhöhen — erhöht Zeichen-WPM um `2` |
| `Ctrl+G` | Zufällige Übungsgruppen erzeugen |
| `Ctrl+S` | Aktuellen Text als benannte Voreinstellung speichern |
| `F1` | Hilfedokumentation (`readme.html`) öffnen |
| `Esc` | Wiedergabe stoppen, Einstellungen speichern und Fenster schließen |

---

## 11. Statistiken und gespeicherte Voreinstellungen

### Sitzungsstatistiken

Aktivieren Sie **Statistiken...**, um **CW Master Pro - Statistiken** zu öffnen:

- **Zusammenfassungszeile:** Zeigt `Sitzungen gesamt`, `Durchschnittliche Genauigkeit`, `Beste Geschwindigkeit` (WPM) und `Gesamte Übungszeit` (Sekunden) über alle aufgezeichneten Sitzungen hinweg an (intern werden bis zu 500 Sitzungen aufbewahrt).
- **Letzte Sitzungen (letzte 10):** Barrierefreie Tabelle der 10 jüngsten Sitzungen (neueste zuerst) mit den Spalten **Datum**, **Modus** (einschließlich `Koch L<N>` für Koch-Übungen), **WPM** (`Zeichen/Farnsworth`), **Genauigkeit** (`richtig/gesamt (Prozent %)` oder `k. A.` bei Geben-Sitzungen) und **Dauer**.
- **Verlauf löschen:** Löscht alle aufgezeichneten Statistiken nach einem barrierefreien Ja/Nein-Bestätigungsdialog.

### Gespeicherte Textvoreinstellungen

- **Voreinstellung speichern:** Drücken Sie `Ctrl+S` oder aktivieren Sie **Voreinstellung speichern (Ctrl+S)**, geben Sie einen aussagekräftigen Namen ein (zum Beispiel `CQ DX Ruf` oder `Mein Rufzeichen`) und drücken Sie die `Eingabetaste`.
- **Voreinstellung laden oder löschen:** Aktivieren Sie **Voreinstellungen verwalten...**, um **CW-Voreinstellungen verwalten** zu öffnen. Wählen Sie einen Eintrag unter **Gespeicherte Voreinstellungen:** aus und aktivieren Sie **Laden**, um ihn in den Trainer zu übernehmen, oder **Löschen** (mit Ja/Nein-Bestätigung), um ihn dauerhaft zu entfernen.

---

## 12. Datenspeicherung und Datenschutz

### Speicherorte Ihrer Daten

Alle Benutzereinstellungen und Trainingsdaten verbleiben im Konfigurationsverzeichnis von NVDA (`<configPath>`: `%APPDATA%\nvda\` bei installiertem NVDA oder `<portabler NVDA-Ordner>\userConfig\` bei portablen Versionen):

| Speicherort | Inhalt |
|---|---|
| `config.conf["cwmaster"]` | Skalare Benutzereinstellungen (registriert über `config.configSections` ab NVDA `2026.3+` und `config.conf.spec` unter NVDA `2026.1`–`2026.2`). |
| `<configPath>\cwmaster\config.json` | Atomare JSON-Sicherung bzw. Ausweichdatei Ihrer skalaren Einstellungen. |
| `<configPath>\cwmaster\koch_progress.json` | Aktuelle Koch-Lektionsnummer (`1–40`) und beste Genauigkeit pro Lektion. |
| `<configPath>\cwmaster\stats.json` | Verlauf der Trainingssitzungen (bis zu 500 Einträge). |
| `<configPath>\cwMaster_presets.json` | Gespeicherte benannte CW-Textvoreinstellungen. |

### Datenschutz, Sicherheit und Deinstallation

- **100 % offline:** CW Master Pro führt keinerlei Netzwerkanfragen durch und sendet keinerlei Telemetrie.
- **Schreibschutz- und Sicherer-Desktop-Schutz:** Schreibvorgänge auf die Festplatte beachten `NVDAState.shouldWriteToDisk()`, und WAV-Export sowie das Öffnen der Hilfe im externen Browser sind auf dem sicheren Windows-Desktop automatisch deaktiviert.
- **Erhalt der Daten bei Deinstallation:** Beim Deinstallieren von CW Master Pro wird der Konfigurationsabschnitt sauber abgemeldet; Ihre Voreinstellungen, Ihr Koch-Fortschritt und Ihre Statistikdateien werden **niemals** stillschweigend gelöscht.

---

## 13. Fehlerbehebung und häufig gestellte Fragen (FAQ)

### Ich drücke Abspielen (F5) und höre nichts

1. Prüfen Sie **Lautstärke (%)** im Trainerfenster (muss größer als `0` sein, Standard `80`).
2. Prüfen Sie **Ton (Hz)** (versuchen Sie `700 Hz`, mitten im optimalen menschlichen Hörbereich).
3. Vergewissern Sie sich, dass Ihr Text gültige Morsezeichen enthält (`A–Z`, `0–9`, unterstützte Satzzeichen oder Prosigns). Andernfalls sagt NVDA `Keine sendbaren Morsezeichen gefunden.` an.
4. Überprüfen Sie das in NVDA gewählte Audioausgabegerät und den Windows-Lautstärkemixer – CW Master Pro gibt Audio über NVDAs `WavePlayer` (`AudioPurpose.SOUNDS`) aus.

### Das Audio bricht ab, überlappt oder startet kein zweites Mal

CW Master Pro verhindert sich überlappende Aussendungen: Wenn bereits eine Wiedergabe läuft und Sie `F5` drücken, sagt NVDA `Die Wiedergabe läuft bereits. Drücken Sie F6 zum Stoppen.` an. Drücken Sie zuerst `F6`, um die Wiedergabe sofort abzubrechen, und anschließend erneut `F5`.

### Warum wird der Text in „Zu gebender Text:“ nicht vorgelesen oder zeigt „[Im Blindkopie-Modus verborgen]“ an?

Sie haben **Text verbergen (Blindkopie)** aktiviert, während Sie sich im Modus **Hören (Gehörlesen)** oder **Koch-Methode** befinden. Dadurch wird die Lösung absichtlich ausgeblendet, damit Sie rein nach Gehör mitschreiben können. Deaktivieren Sie **Text verbergen (Blindkopie)** oder wechseln Sie in den Modus **Geben**, wenn Sie den Quelltext direkt lesen oder bearbeiten möchten.

### Wie funktioniert CW Master Pro mit NVDA 2026.1 bis 2026.3.3?

CW Master Pro 1.0.0 wurde gezielt für 64-Bit-NVDA `2026.1`–`2026.3.3` (Python 3.13+) entwickelt. Die Erweiterung nutzt unter NVDA `2026.3+` automatisch `config.configSections`, fällt unter NVDA `2026.1`/`2026.2` sauber auf `config.conf.spec` zurück, verwendet moderne `gui.message.MessageDialog`-Bestätigungen und den konfliktfreien globalen Kurzbefehl `NVDA+Alt+Shift+M`.

### Warum ändert sich die Farnsworth-Geschwindigkeit nicht, wenn ich Farnsworth-WPM höher als Zeichen-WPM einstelle?

Definitionsgemäß verlängert der Farnsworth-Abstand die Pausen zwischen Zeichen und Wörtern nur dann, wenn `Farnsworth-WPM` **niedriger** als `Zeichen-WPM` ist. Ist `Farnsworth-WPM` gleich hoch oder höher als `Zeichen-WPM`, wird das reguläre PARIS-Timing bei `Zeichen-WPM` verwendet.

### Warum kann ich auf dem Sperrbildschirm oder bei einer UAC-Abfrage keine WAV-Dateien exportieren oder die Hilfe öffnen?

Aus Sicherheitsgründen schränkt NVDA externe Dateidialoge und Browserstarts auf dem sicheren Windows-Desktop ein. Kehren Sie zu Ihrer normalen Desktop-Sitzung zurück, um WAV-Dateien zu exportieren oder die Hilfe im Browser anzuzeigen.

---

## 14. Lizenz und Danksagung

- **Autor:** Melhym Quemel (`mpquemel@gmail.com`)
- **Version:** 1.0.0
- **Projektseite:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)
- **Umgesetzte Standards und Methoden:** Internationaler Morsecode nach ITU-R M.1677-1, offizielles ARRL-Farnsworth-Timing (W1NJM) sowie die klassische 40-Lektionen-Zeichenfolge nach G4FON / LCWO für die Koch-Methode.
- **Lizenz:** CW Master Pro ist freie Software unter der **GNU General Public License Version 2 (GPL v2)**. Weitere Informationen finden Sie in der mit der Erweiterung ausgelieferten Datei `LICENSE` oder unter [https://www.gnu.org/licenses/gpl-2.0.html](https://www.gnu.org/licenses/gpl-2.0.html).
