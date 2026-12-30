# CW Master Pro — Toegankelijke morsecodetrainer voor amateurradio

- **Auteur:** Melhym Quemel (`mpquemel@gmail.com`)
- **Versie:** 1.0.0
- **Compatibiliteit:** NVDA 2026.1 tot 2026.3.3 (64-bits, Windows, Python 3.13+)
- **Licentie:** GNU General Public License v2 (GPL v2)
- **Projectpagina:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)

---

## Inhoudsopgave

- [1. Wat CW Master Pro is en voor wie het bedoeld is](#1-wat-cw-master-pro-is-en-voor-wie-het-bedoeld-is)
- [2. Snelstartgids](#2-snelstartgids)
- [3. Het venster van het trainingsstation](#3-het-venster-van-het-trainingsstation)
- [4. Trainingsmodi: Zenden, Ontvangen en Koch-methode](#4-trainingsmodi-zenden-ontvangen-en-koch-methode)
- [5. PARIS-timing, ARRL-Farnsworth-methode en raised-cosine-audio](#5-paris-timing-arrl-farnsworth-methode-en-raised-cosine-audio)
- [6. Bandcondities: QRN-ruis, QSB-fading en slechte condities](#6-bandcondities-qrn-ruis-qsb-fading-en-slechte-condities)
- [7. Instelbare willekeurige oefengroepen](#7-instelbare-willekeurige-oefengroepen)
- [8. Oefen-QSO's, contest-volgnummers en stationsroepnaam](#8-oefen-qsos-contest-volgnummers-en-stationsroepnaam)
- [9. Morse-audio exporteren naar WAV](#9-morse-audio-exporteren-naar-wav)
- [10. Overzicht van sneltoetsen](#10-overzicht-van-sneltoetsen)
- [11. Statistieken en opgeslagen voorinstellingen](#11-statistieken-en-opgeslagen-voorinstellingen)
- [12. Gegevensopslag en privacy](#12-gegevensopslag-en-privacy)
- [13. Probleemoplossing en veelgestelde vragen](#13-probleemoplossing-en-veelgestelde-vragen)
- [14. Licentie en dankwoord](#14-licentie-en-dankwoord)

---

## 1. Wat CW Master Pro is en voor wie het bedoeld is

CW Master Pro is een toegankelijke morsecode-(CW-)trainer en PCM-audiosynthesizer in puur Python, speciaal ontwikkeld voor de schermlezer NVDA. Elke werkwijze — van luisteren naar zuivere morsecode met een raised-cosine-omhullende tot blind opnemen met nauwkeurigheidsbeoordeling teken voor teken, het doorlopen van alle 40 lessen van de Koch-methode, het oefenen van realistische amateurradio-QSO's en het exporteren van WAV-oefenbestanden — is ontworpen voor een vlotte bediening met toetsenbord, spraak en braille.

CW Master Pro is bedoeld voor:

- **Blinde en slechtziende radioamateurs** die vanaf nul CW leren, hun opneemsnelheid op gehoor willen opbouwen of zich willen voorbereiden op contests met realistische HF-bandruis (QRN) en ionosferische fading (QSB).
- **Ziende en blinde morseliefhebbers** die een lichtgewicht CW-station zonder externe afhankelijkheden binnen NVDA zoeken, met wiskundig exacte PARIS-timing en officiële ARRL-Farnsworth-spatiëring.
- **Instructeurs en clubtrainers** die eigen oefenteksten, willekeurige tekengroepen en 44100 Hz WAV-bestanden willen aanmaken om offline te oefenen.

### Systeemvereisten

- **Schermlezer:** NVDA `2026.1` tot en met `2026.3.3` (64-bits, Python 3.13+).
- **Besturingssysteem:** Microsoft Windows (64-bits, overeenkomend met uw NVDA-installatie).
- **Geen externe afhankelijkheden:** de morse-encoder, PCM-audiosynthesizer, sessiebeheerder en WAV-exporteur zijn voor 100% geschreven met de standaardbibliotheek van Python. Internettoegang en extra pakketten zijn niet nodig.

### Installatie

#### Installeren vanuit de NVDA Add-on Store

1. Open het NVDA-menu door op `NVDA+N` te drukken.
2. Navigeer naar **Extra** en kies **Add-on Store...**.
3. Ga naar het tabblad **Beschikbare add-ons**, zoek naar `cwMaster` of `CW Master Pro` en selecteer **CW Master Pro**.
4. Activeer **Installeren**, wacht tot het downloaden is voltooid en herstart NVDA wanneer daarom wordt gevraagd.

#### Installeren vanuit een `.nvda-addon`-bestand

1. Download `cwMaster-1.0.0.nvda-addon` naar een handige map.
2. Open het bestand direct vanuit Verkenner met `Enter`, **of** open **NVDA-menu → Extra → Add-on Store...**, activeer **Installeren vanuit externe bron...** en selecteer `cwMaster-1.0.0.nvda-addon`.
3. Bevestig de installatie met **Ja** en herstart daarna NVDA zodat de add-on, het menu-item onder Extra, het instellingenpaneel en de sneltoets worden geladen.

---

## 2. Snelstartgids

Volg deze stappen om binnen een minuut uw eerste morse-uitzending te horen:

1. Druk overal in Windows op `NVDA+Alt+Shift+M`, **of** open **NVDA-menu (`NVDA+N`) → Extra → CW Master Pro...**.
2. Het venster **CW Master Pro - Morsecode-trainingsstation** wordt geopend met de toetsenbordfocus direct in het tekstvak **Te zenden tekst:**.
3. Typ een oefenzin, bijvoorbeeld `CQ CQ DE W1AW K`, of druk op `Ctrl+G` om meteen willekeurige oefengroepen te genereren.
4. Druk op `F5` (of activeer **Afspelen (F5)**) om de morse-audio te synthetiseren en af te spelen. NVDA meldt `Zenden (X.X seconden).` en start het afspelen.
5. Druk op elk gewenst moment op `F6` (of activeer **Stoppen (F6)**) om het afspelen onmiddellijk te stoppen.
6. Druk op `F7` om de snelheid met 2 WPM te verlagen of op `F8` om deze met 2 WPM te verhogen, en druk op `Esc` (of activeer **Sluiten**) wanneer u klaar bent — uw voorkeuren worden automatisch opgeslagen.

---

## 3. Het venster van het trainingsstation

Wanneer het dialoogvenster **CW Master Pro - Morsecode-trainingsstation** opent, staat de focus op **Te zenden tekst:**. U kunt met `Tab` en `Shift+Tab` door alle besturingselementen navigeren of rechtstreeks springen met de standaard Windows-`Alt`-toegangstoetsen.

### Besturingselementen per sectie

| Besturingselement | Bereik / Opties | Doel |
|---|---|---|
| `Trainingsmodus:` | `Zenden`, `Ontvangen (op gehoor opnemen)`, `Koch-methode` | Kiest de actieve trainingsmethode. Overschakelen naar `Koch-methode` selecteert automatisch `Huidige Koch-les` als alfabet. |
| `Tekst verbergen (blind opnemen)` | Selectievakje (standaard uitgevinkt) | Verbergt de gezonden tekst in `Te zenden tekst:` (toont `[Verborgen in modus blind opnemen]` en blokkeert bewerken) in de modi `Ontvangen` en `Koch`, zodat spraak en braille het antwoord niet verklappen. |
| `Te zenden tekst:` | Tekstvak met meerdere regels | Brontekst om te synthetiseren, of verborgen tijdelijke aanduiding tijdens blind opnemen. Ontvangt de beginfocus bij het openen van het venster. |
| `Uw opgenomen tekst (Ontvangen / Koch):` | Tekstvak met meerdere regels | Hier typt u wat u op gehoor opneemt tijdens Ontvangen- en Koch-oefeningen. |
| `Antwoord controleren` | Knop | Vergelijkt uw opgenomen tekst met de gezonden tekst, meldt het nauwkeurigheidsrapport, werkt Koch-topscores bij en registreert de sessie. |
| `Les starten` | Knop | Schakelt naar de Koch-methode, genereert groepen voor de huidige Koch-les, verplaatst de focus naar het vak voor opgenomen tekst, meldt de tekens van de les en start automatisch met afspelen. |
| `Volgende les` | Knop | Gaat naar de volgende Koch-les (tot les 40), slaat de voortgang op en meldt de bijbehorende tekens. |
| `Vorige les` | Knop | Gaat terug naar de vorige Koch-les (tot les 1), slaat de voortgang op en meldt de bijbehorende tekens. |
| Koch-statuslabel | Alleen-lezen tekst | Toont `Les N/40: <tekens> (Beste: X%)` voor de actieve Koch-les. |
| `Groepen:` | `1` tot `100` (standaard `20`) | Aantal willekeurige oefengroepen dat wordt aangemaakt door **Groepen genereren** of **Les starten**. |
| `Grootte:` | `1` tot `8` (standaard `5`) | Aantal tekens binnen elke gegenereerde groep. |
| `Alfabet:` | 5 tekensets (standaard `Letters (A-Z)`) | Bepaalt uit welke tekens **Groepen genereren** kiest. |
| `Groepen genereren (Ctrl+G)` | Knop | Genereert willekeurige oefengroepen op basis van aantal, grootte en alfabet en wist uw vak voor opgenomen tekst. |
| `Oefen-QSO` | Knop | Genereert een realistisch amateurradio-CW-QSO — of een contestuitwisseling als `Contest-volgnummer` is aangevinkt. |
| `Contest-volgnummer` | Selectievakje (standaard uitgevinkt) | Indien aangevinkt genereert **Oefen-QSO** contestuitwisselingen met een oplopend driecijferig volgnummer (`599 001`, `599 002`, ...). |
| `Voorinstelling opslaan (Ctrl+S)` | Knop | Vraagt om een naam en slaat de huidige tekst op als herbruikbare voorinstelling. |
| `Voorinstellingen beheren...` | Knop | Opent het dialoogvenster **CW-voorinstellingen beheren** om opgeslagen voorinstellingen te laden of te verwijderen. |
| `Teken-WPM:` | `5` tot `60` (standaard `20`) | Tekensnelheid in woorden per minuut (bepaalt de individuele punt- en streeplengte). |
| `Farnsworth-WPM:` | `5` tot `60` (standaard `12`) | Effectieve totale woordsnelheid met ARRL-Farnsworth-spatiëring wanneer lager ingesteld dan `Teken-WPM`. |
| `Toon (Hz):` | `300` tot `1200` (standaard `700`) | Toonhoogte van het CW-audiosignaal in hertz. |
| `Volume (%):` | `0` tot `100` (standaard `80`) | Uitgangsamplitude in procenten van de gesynthetiseerde CW-audio. |
| `QRN / Ruis (%):` | `0` tot `100` (standaard `0`) | Niveau van de atmosferische witte achtergrondruis. |
| `QSB-fading` | Selectievakje (standaard uitgevinkt) | Schakelt continue sinusvormige ionosferische signaalfading in. |
| `QSB-periode (s):` | `1` tot `30` (standaard `6`) | Duur van een volledige QSB-fadingcyclus in seconden. |
| `Slechte condities` | Knop | Schakelt met één klik tussen gesimuleerde slechte HF-condities (`QRN 40%` + `QSB` aan) en schone condities (`QRN 0%`, `QSB` uit). |
| `WPM omlaag (F7)` | Knop | Verlaagt `Teken-WPM` met `2` (minimum `5`) en meldt de nieuwe snelheid. |
| `WPM omhoog (F8)` | Knop | Verhoogt `Teken-WPM` met `2` (maximum `60`) en meldt de nieuwe snelheid. |
| `Afspelen (F5)` | Knop | Synthetiseert de tekst in `Te zenden tekst:` en speelt deze af via NVDA's `WavePlayer`. |
| `Stoppen (F6)` | Knop | Annuleert elke actieve synthese onmiddellijk en stopt het afspelen. |
| `WAV exporteren...` | Knop | Schrijft de gesynthetiseerde morse-audio streamend naar een 16-bits mono 44100 Hz `.wav`-bestand. |
| `Statistieken...` | Knop | Opent het venster **CW Master Pro - Statistieken** met totalen en de laatste 10 sessies. |
| `Instellingen...` | Knop | Slaat de huidige instellingen op en opent **NVDA-instellingen → CW Master Pro**. |
| `Help (F1)` | Knop | Opent deze handleiding (`readme.html`) in uw standaardbrowser. |
| `Sluiten` | Knop | Stopt het afspelen, slaat alle voorkeuren op en sluit het venster. |

---

## 4. Trainingsmodi: Zenden, Ontvangen en Koch-methode

CW Master Pro biedt drie gestructureerde trainingsmodi, te kiezen onder **Trainingsmodus:**.

### Modus Zenden

Gebruik **Zenden** om te luisteren naar zelf ingevoerde tekst, een geladen voorinstelling of tekst uit **Groepen genereren** of **Oefen-QSO**. In de modus Zenden is **Te zenden tekst:** altijd zichtbaar en bewerkbaar. Wanneer het afspelen normaal eindigt, worden sessieduur en snelheid vastgelegd in **Statistieken...**.

### Modus Ontvangen (op gehoor opnemen)

Gebruik **Ontvangen (op gehoor opnemen)** om uw gehoor te testen en uw opneemnauwkeurigheid te meten:

1. Selecteer `Ontvangen (op gehoor opnemen)` in **Trainingsmodus:**.
2. Vink desgewenst **Tekst verbergen (blind opnemen)** aan zodat de gezonden tekst in het bronvak wordt vervangen door `[Verborgen in modus blind opnemen]` en niet per ongeluk door NVDA-spraak of braille wordt voorgelezen.
3. Genereer oefengroepen (`Ctrl+G`), een **Oefen-QSO** of laad een voorinstelling. Wanneer blind opnemen actief is, verplaatst de focus automatisch naar **Uw opgenomen tekst (Ontvangen / Koch):**.
4. Druk op `F5` om af te spelen. De ontvangstmodus voegt een korte aanlooppauze van 350 ms toe zodat de spraakaankondiging van NVDA niet over het eerste morseteken heen valt.
5. Typ wat u hoort in **Uw opgenomen tekst (Ontvangen / Koch):** (hoofdletters/kleine letters en spaties hebben geen invloed op de score).
6. Activeer **Antwoord controleren**. CW Master Pro lijnt uw tekst met sequentievergelijking uit tegen de gezonden tekst (zodat het missen van één teken niet alle volgende tekens fout rekent, terwijl extra ingevoegde tekens wel correct worden meegeteld) en meldt: `U hebt X van de Y tekens goed opgenomen, Z procent.`. Het resultaat wordt opgeslagen in **Statistieken...**.

### Koch-methode (40 progressieve lessen)

De **Koch-methode** leert u morsecode vanaf dag één op volle tekensnelheid (doorgaans `20 WPM`), zodat u het klankritme van tekens herkent in plaats van punten en strepen te tellen.

- **40 progressieve lessen (G4FON-/LCWO-volgorde):** Les 1 begint met 2 tekens (`K M`). Elke volgende les voegt 1 nieuw teken toe totdat Les 40 alle 41 tekens omvat:

```
Les 1:    K M
Volgorde: K M R S U A P T L O W I . N J E F 0 Y ,
          V G 5 / Q 9 Z H 3 8 B ? 4 2 7 C 1 D 6 X =
```

- **Een les starten:** Activeer **Les starten**. CW Master Pro stopt eventuele actieve audio, schakelt over naar `Koch-methode` en `Huidige Koch-les`, genereert groepen met uw huidige waarden voor **Groepen:** en **Grootte:**, wist en focust **Uw opgenomen tekst (Ontvangen / Koch):**, meldt `Les N: <tekens>` en start automatisch met afspelen na een aanloop van 350 ms.
- **90%-doorgangscriterium:** Nadat u uw opname hebt ingetypt, activeert u **Antwoord controleren**. Bij een nauwkeurigheid van **90% of hoger** meldt NVDA `Les N behaald! U kunt doorgaan naar les N+1.` (of `Laatste les 40 beheerst!` bij Les 40). Onder 90% moedigt NVDA u aan met `Behaal 90 procent om verder te gaan.`.
- **Handmatige lesnavigatie:** De overstap naar een volgende les wordt nooit ongevraagd opgedrongen. Gebruik **Volgende les** en **Vorige les** wanneer u wilt doorgaan of een eerdere les wilt herhalen. Uw huidige les en hoogste score voor elke les worden automatisch bewaard in `koch_progress.json`.

---

## 5. PARIS-timing, ARRL-Farnsworth-methode en raised-cosine-audio

### Exacte PARIS-timingstandaard

CW Master Pro implementeert de internationale **PARIS**-timingstandaard, waarbij het referentiewoord `PARIS ` precies **50 punteenheden** duurt (31 eenheden voor tonen en ruimtes binnen tekens plus 19 eenheden voor ruimtes tussen tekens en tussen woorden):

- **Punt (dit):** `1200 / Teken-WPM` milliseconden (bijvoorbeeld `60 ms` bij `20 WPM`).
- **Streep (dah):** `3` punteenheden (`180 ms` bij `20 WPM`).
- **Ruimte binnen een teken** (tussen punten en strepen van hetzelfde teken): `1` punteenheid.
- **Tekenruimte** (tussen tekens van hetzelfde woord): `3` punteenheden.
- **Woordruimte** (tussen woorden): `7` punteenheden.

### Officiële ARRL-Farnsworth-methode (W1NJM)

Wanneer **Farnsworth-WPM** lager is ingesteld dan **Teken-WPM**, wordt elk afzonderlijk teken nog steeds gezonden in het heldere ritme van **Teken-WPM**, terwijl de stiltes tussen tekens en tussen woorden evenredig worden verlengd zodat de totale effectieve woordsnelheid exact gelijk is aan **Farnsworth-WPM**:

- **Extra pauzebudget per PARIS-woord:** `Ta = (60000 / Farnsworth-WPM) - (37200 / Teken-WPM)` milliseconden.
- **Verlengde tekenruimte:** `3 * Ta / 19` ms.
- **Verlengde woordruimte:** `7 * Ta / 19` ms.

**Rekenvoorbeeld (`20/10` WPM):** Bij `Teken-WPM = 20` en `Farnsworth-WPM = 10` duurt elke punt `60 ms` (tekenritme van 20 WPM), is `Ta = 6000 - 1860 = 4140 ms`, worden tekenruimtes verlengd tot `653,7 ms` en woordruimtes tot `1525,3 ms` — exact **10 WPM** effectieve snelheid. Wanneer `Farnsworth-WPM` gelijk is aan of hoger dan `Teken-WPM`, wordt de standaard PARIS-spatiëring op `Teken-WPM` gebruikt.

### Klikvrije raised-cosine-omhullende

Abrupt geschakelde sinusgolven veroorzaken scherpe hoorbare klikken ("key clicks") aan het begin en einde van elke punt en streep. CW Master Pro vormt elke toon met een vloeiende **raised-cosine**-flank (`cos^2` / halve Hann-vensterfunctie) van 5 ms op- en uitsterftijd, automatisch begrensd bij hoge snelheden, zodat elke toon soepel bij amplitude nul begint en eindigt.

### Ondersteunde morsetekens, prosigns en accenten

CW Master Pro bevat de volledige internationale morsetabel **ITU-R M.1677-1**:

- **Letters en cijfers:** `A–Z` en `0–9`.
- **18 standaardleestekens:** `. , ? ' ! / ( ) & : ; = + - _ " $ @`.
- **9 prosigns tussen punthaken**, gezonden als aaneengesloten sequenties zonder tussenruimte: `<AR>`, `<SK>`, `<VA>`, `<BT>`, `<KN>`, `<AS>`, `<BK>`, `<SOS>` en `<HH>`.
- **13 Latijnse CW-tekens met accenten:** `À`, `Å`, `Ä`, `Æ`, `Ç`, `Ć`, `É`, `È`, `Ñ`, `Ö`, `Ø`, `Ü` en `ß`. Overige Latijnse letters met accenten worden automatisch omgezet naar hun ASCII-basisletter; niet-ondersteunde symbolen worden netjes overgeslagen.

---

## 6. Bandcondities: QRN-ruis, QSB-fading en slechte condities

Echte kortegolfbanden in de amateurradio zijn zelden stil. Met CW Master Pro kunt u uw gehoor trainen voor realistische verbindingen:

- **QRN / Ruis (%) (`0–100%`):** Mengt realistische continue witte atmosferische ruis door zowel tonen als stiltes via een vooraf geschaalde willekeurige buffer met onregelmatige stapgroottes, zodat er nooit hoorbare herhalingen optreden. Kies `0%` voor zuivere studio-audio.
- **QSB-fading & QSB-periode (s) (`1–30` s, standaard `6` s):** Past vloeiende sinusvormige ionosferische fading toe over de hele uitzending, waarbij de signaalamplitude gedurende de ingestelde cyclusduur geleidelijk schommelt tussen `10%` en `100%`.
- **Snelschakelaar Slechte condities:** Activeer **Slechte condities** om direct over te schakelen op uitdagende HF-condities (**40% QRN** plus **QSB-fading aan**). Activeer **Slechte condities** nogmaals om schone bandcondities (**QRN 0%**, **QSB uit**) te herstellen.

---

## 7. Instelbare willekeurige oefengroepen

Gebruik de groepengenerator om eindeloos willekeurige oefeningen af te stemmen op uw huidige leerdoel:

- **Groepen:** Kies van `1` tot `100` groepen (standaard `20`).
- **Grootte:** Kies van `1` tot `8` tekens per groep (standaard `5`).
- **Alfabet:** Kies uit vijf tekensets:
  - `Letters (A-Z)` — hoofdletters van het alfabet.
  - `Cijfers (0-9)` — alleen cijfers, ideaal voor RST-rapporten en volgnummers.
  - `Letters en cijfers` — alfanumerieke mix voor het trainen van roepnamen.
  - `Letters, cijfers en leestekens` — `A–Z`, `0–9` plus `.,?/=+-@`.
  - `Huidige Koch-les` — beperkt groepen strikt tot de tekens van uw actieve Koch-les (automatisch afgedwongen wanneer `Trainingsmodus` op `Koch-methode` staat).

Druk op `Ctrl+G` of activeer **Groepen genereren (Ctrl+G)** voor een nieuwe oefening. NVDA meldt `N groepen van M tekens gegenereerd.`.

---

## 8. Oefen-QSO's, contest-volgnummers en stationsroepnaam

CW Master Pro kan met één knop realistische amateurradioverbindingen genereren:

- **Standaard oefen-QSO:** Laat **Contest-volgnummer** uitgevinkt en activeer **Oefen-QSO**. CW Master Pro genereert realistische uitwisselingen met `CQ`, `CQ DX`, DX-roepnamen, RST-rapporten (`599`, `589`, `579`, `559`), namen van operators, QTH-steden, transceivers, `73` en prosigns (`<KN>`, `<BT>`, `<AR>`, `<SK>`). NVDA meldt `Oefen-QSO gegenereerd met <roepnaam>.`.
- **Contest-QSO met oplopende volgnummers:** Vink **Contest-volgnummer** aan en activeer **Oefen-QSO** om contestuitwisselingen te genereren met een driecijferig volgnummer met voorloopnullen (bijvoorbeeld `TEST DE W1AW 599 001 001 BK`). Elk contest-QSO verhoogt en bewaart automatisch het volgende volgnummer (`001`, `002`, `003`, ...) en NVDA meldt `Contest-QSO gegenereerd met volgnummer NNN.`.
- **Stationsroepnaam (optioneel):** Open **NVDA-menu → Voorkeuren → Instellingen... → CW Master Pro** (of activeer **Instellingen...** in het trainervenster) en vul uw roepnaam in bij **Stationsroepnaam (optioneel):** (hint: `bijv. W1AW`). Standaard is dit veld **leeg** en gebruiken oefen-QSO's de neutrale tijdelijke roepnaam `TEST` totdat u uw eigen roepnaam opgeeft.

### Overzicht van het paneel NVDA-instellingen

Alle standaardwaarden kunnen ook worden ingesteld onder **NVDA-instellingen → CW Master Pro**:

| Instelling | Standaard | Bereik / Opties |
|---|---|---|
| `Stationsroepnaam (optioneel):` | Leeg (`""`) | Tot 16 alfanumerieke hoofdletters / `/` / `-` |
| `Teken-WPM:` | `20` | `5` tot `60` |
| `Farnsworth-WPM:` | `12` | `5` tot `60` |
| `Toonhoogte (Hz):` | `700` | `300` tot `1200` |
| `Volume (%):` | `80` | `0` tot `100` |
| `QRN / Ruis (%):` | `0` | `0` tot `100` |
| `QSB-fading inschakelen` | Uitgevinkt | Aangevinkt / Uitgevinkt |
| `QSB-fadingperiode (seconden):` | `6` | `1` tot `30` |
| `Standaard aantal groepen:` | `20` | `1` tot `100` |
| `Standaard groepsgrootte:` | `5` | `1` tot `8` |
| `Standaard tekenset:` | `Letters (A-Z)` | 5 tekensets |
| `Volgend contest-volgnummer:` | `1` | `1` tot `99999` |
| `Gezonden tekst verbergen in ontvangstmodus (blind opnemen)` | Uitgevinkt | Aangevinkt / Uitgevinkt |

---

## 9. Morse-audio exporteren naar WAV

U kunt elke ingevoerde, gegenereerde of geladen tekst opslaan als standaard audiobestand om te oefenen op een telefoon, mp3-speler of in een audiobewerker:

1. Voer uw oefentekst in of genereer deze en stel snelheid, toon, volume, QRN en QSB naar wens in.
2. Activeer **WAV exporteren...**, kies een bestandsnaam en locatie en bevestig.
3. NVDA meldt `WAV-bestand exporteren...` terwijl CW Master Pro het bestand op een achtergrondthread rendert, en meldt `WAV-bestand succesvol geëxporteerd.` zodra het klaar is.

### Audiospecificatie en veiligheid

- **Indeling:** Standaard RIFF WAVE, `44100 Hz`, mono (1 kanaal), 16-bits signed PCM (`s16le`).
- **Streamend en atomisch schrijven:** De audio wordt blok voor blok naar een tijdelijk bestand gestreamd en bij voltooiing atomisch hernoemd, zodat zelfs lange oefeningen minimaal geheugen gebruiken en sluiten van het venster de export netjes annuleert zonder beschadigde bestanden achter te laten.
- **Beveiliging op het beveiligde bureaublad:** Export naar WAV-bestanden wordt op het beveiligde bureaublad van Windows automatisch uitgeschakeld.

---

## 10. Overzicht van sneltoetsen

### Globale NVDA-sneltoetsen

| Sneltoets | Actie | Opmerkingen |
|---|---|---|
| `NVDA+Alt+Shift+M` | Opent het venster van de CW Master Pro-morsetrainer | Conflictvrij geverifieerd in NVDA `2026.3.3`. Als het venster al geopend is, wordt het naar voren gehaald en gefocust. |
| *(Standaard niet toegewezen)* | Opent de instellingen van CW Master Pro | Wijs een eigen sneltoets toe via **NVDA-menu → Voorkeuren → Invoerhandelingen... → CW Master Pro**. |

### Sneltoetsen in het trainervenster

Alle venstersneltoetsen werken ongeacht welk besturingselement de focus heeft in **CW Master Pro - Morsecode-trainingsstation**:

| Sneltoets | Actie |
|---|---|
| `F5` | Huidige tekst afspelen / zenden |
| `F6` | Audio afspelen onmiddellijk stoppen |
| `F7` | WPM omlaag — verlaagt Teken-WPM met `2` |
| `F8` | WPM omhoog — verhoogt Teken-WPM met `2` |
| `Ctrl+G` | Willekeurige oefengroepen genereren |
| `Ctrl+S` | Huidige tekst opslaan als benoemde voorinstelling |
| `F1` | Helpdocumentatie (`readme.html`) openen |
| `Esc` | Afspelen stoppen, instellingen opslaan en venster sluiten |

---

## 11. Statistieken en opgeslagen voorinstellingen

### Sessiestatistieken

Activeer **Statistieken...** om **CW Master Pro - Statistieken** te openen:

- **Samenvattingsregel:** Toont `Totaal aantal sessies`, `Gemiddelde nauwkeurigheid`, `Beste snelheid` (WPM) en `Totale oefentijd` (seconden) over alle vastgelegde sessies (intern worden tot 500 sessies bewaard).
- **Recente sessies (laatste 10):** Toegankelijke tabel met de 10 meest recente sessies (nieuwste bovenaan) met de kolommen **Datum**, **Modus** (inclusief `Koch L<N>` voor Koch-oefeningen), **WPM** (`Teken/Farnsworth`), **Nauwkeurigheid** (`goed/totaal (pct%)` of `n.v.t.` voor Zenden-sessies) en **Duur**.
- **Geschiedenis wissen:** Verwijdert alle vastgelegde statistieken na een toegankelijke Ja/Nee-bevestiging.

### Opgeslagen tekstvoorinstellingen

- **Een voorinstelling opslaan:** Druk op `Ctrl+S` of activeer **Voorinstelling opslaan (Ctrl+S)**, typ een duidelijke naam (bijvoorbeeld `CQ DX-aanroep` of `Mijn roepnaam`) en druk op `Enter`.
- **Een voorinstelling laden of verwijderen:** Activeer **Voorinstellingen beheren...** om **CW-voorinstellingen beheren** te openen. Selecteer een item in **Opgeslagen voorinstellingen:** en activeer **Laden** om deze in de trainer te plaatsen, of **Verwijderen** (met Ja/Nee-bevestiging) om deze definitief te wissen.

---

## 12. Gegevensopslag en privacy

### Waar uw gegevens worden opgeslagen

Alle gebruikersinstellingen en trainingsgegevens blijven binnen de configuratiemap van NVDA (`<configPath>`: `%APPDATA%\nvda\` bij een geïnstalleerde NVDA, of `<NVDA draagbare map>\userConfig\` bij een draagbare versie):

| Locatie | Inhoud |
|---|---|
| `config.conf["cwmaster"]` | Scalaire gebruikersvoorkeuren (geregistreerd via `config.configSections` op NVDA `2026.3+` en `config.conf.spec` op NVDA `2026.1`–`2026.2`). |
| `<configPath>\cwmaster\config.json` | Atomische JSON-back-up/terugvalkopie van uw scalaire voorkeuren. |
| `<configPath>\cwmaster\koch_progress.json` | Huidig Koch-lesnummer (`1–40`) en beste nauwkeurigheidsscore per les. |
| `<configPath>\cwmaster\stats.json` | Geschiedenis van trainingssessies (tot 500 vermeldingen). |
| `<configPath>\cwMaster_presets.json` | Opgeslagen benoemde CW-tekstvoorinstellingen. |

### Privacy, veiligheid en verwijderen

- **100% offline:** CW Master Pro maakt geen enkele netwerkverbinding en verzendt geen telemetrie.
- **Alleen-lezen en beveiligd bureaublad:** Schrijfbewerkingen naar schijf respecteren `NVDAState.shouldWriteToDisk()`, en WAV-export en het openen van de hulp in een externe browser worden automatisch uitgeschakeld op het beveiligde bureaublad van Windows.
- **Gegevens blijven behouden bij verwijderen:** Bij het verwijderen van CW Master Pro wordt de configuratiesectie netjes afgemeld en worden uw voorinstellingen, Koch-voortgang en statistiekbestanden **nooit** stilzwijgend verwijderd.

---

## 13. Probleemoplossing en veelgestelde vragen

### Ik druk op Afspelen (F5) en hoor niets

1. Controleer **Volume (%)** in het trainervenster (moet groter zijn dan `0`, standaard `80`).
2. Controleer **Toon (Hz)** (probeer `700 Hz`, precies midden in het menselijk gehoorbereik).
3. Controleer of uw tekst geldige morsetekens bevat (`A–Z`, `0–9`, ondersteunde leestekens of prosigns). Zo niet, dan meldt NVDA `Geen zendbare morsetekens gevonden.`.
4. Controleer het geselecteerde audio-uitvoerapparaat van NVDA en de Windows-volumemixer — CW Master Pro speelt audio af via NVDA's `WavePlayer` (`AudioPurpose.SOUNDS`).

### Audio stopt vroegtijdig, overlapt of start geen tweede keer

CW Master Pro voorkomt overlappende uitzendingen: als er al audio wordt afgespeeld en u drukt op `F5`, meldt NVDA `Het afspelen is al bezig. Druk op F6 om te stoppen.`. Druk eerst op `F6` om het afspelen direct te stoppen en druk daarna nogmaals op `F5`.

### Waarom wordt de tekst in "Te zenden tekst:" niet voorgelezen of toont het "[Verborgen in modus blind opnemen]"?

U hebt **Tekst verbergen (blind opnemen)** aangevinkt terwijl u in de modus **Ontvangen (op gehoor opnemen)** of **Koch-methode** werkt. Hiermee wordt het antwoord opzettelijk verborgen zodat u uitsluitend op gehoor kunt opnemen. Vink **Tekst verbergen (blind opnemen)** uit of schakel over naar de modus **Zenden** wanneer u de brontekst rechtstreeks wilt lezen of bewerken.

### Hoe werkt CW Master Pro met NVDA 2026.1 tot 2026.3.3?

CW Master Pro 1.0.0 is specifiek gebouwd voor 64-bits NVDA `2026.1`–`2026.3.3` (Python 3.13+). De add-on gebruikt automatisch `config.configSections` op NVDA `2026.3+`, valt netjes terug op `config.conf.spec` op NVDA `2026.1`/`2026.2`, maakt gebruik van moderne bevestigingsvensters via `gui.message.MessageDialog` en gebruikt de conflictvrije globale sneltoets `NVDA+Alt+Shift+M`.

### Waarom verandert de Farnsworth-snelheid niet als ik Farnsworth-WPM hoger instel dan Teken-WPM?

Per definitie vertraagt Farnsworth-spatiëring de pauzes tussen tekens en woorden alleen wanneer `Farnsworth-WPM` **lager** is dan `Teken-WPM`. Als `Farnsworth-WPM` gelijk is aan of hoger dan `Teken-WPM`, wordt standaard PARIS-timing bij `Teken-WPM` gebruikt.

### Waarom kan ik geen WAV-bestanden exporteren of Help openen op het vergrendelingsscherm of bij een UAC-melding?

Om veiligheidsredenen beperkt NVDA externe bestandsdialogen en het starten van browsers op het beveiligde bureaublad van Windows. Keer terug naar uw normale bureaubladsessie om WAV-bestanden te exporteren of de handleiding in uw browser te openen.

---

## 14. Licentie en dankwoord

- **Auteur:** Melhym Quemel (`mpquemel@gmail.com`)
- **Versie:** 1.0.0
- **Projectpagina:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)
- **Geïmplementeerde standaarden en methoden:** Internationale morsecode volgens ITU-R M.1677-1, officiële ARRL-Farnsworth-timing (W1NJM) en de klassieke Koch-volgorde van 40 lessen volgens G4FON / LCWO.
- **Licentie:** CW Master Pro is vrije software, verspreid onder de **GNU General Public License versie 2 (GPL v2)**. Zie het bestand `LICENSE` bij de add-on of bezoek [https://www.gnu.org/licenses/gpl-2.0.html](https://www.gnu.org/licenses/gpl-2.0.html).
