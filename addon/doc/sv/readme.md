# CW Master Pro — Tillgänglig morsekodstränare för amatörradio

- **Författare:** Melhym Quemel (`mpquemel@gmail.com`)
- **Version:** 1.0.0
- **Kompatibilitet:** NVDA 2026.1 till 2026.3.3 (64-bitars, Windows, Python 3.13+)
- **Licens:** GNU General Public License v2 (GPL v2)
- **Projektsida:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)

---

## Innehållsförteckning

- [1. Vad CW Master Pro är och vem det är till för](#1-vad-cw-master-pro-är-och-vem-det-är-till-för)
- [2. Snabbstart](#2-snabbstart)
- [3. Fönstret för träningsstationen](#3-fönstret-för-träningsstationen)
- [4. Träningslägen: Sändning, Mottagning och Koch-metoden](#4-träningslägen-sändning-mottagning-och-koch-metoden)
- [5. PARIS-tajming, ARRL-Farnsworth-metoden och raised-cosine-ljud](#5-paris-tajming-arrl-farnsworth-metoden-och-raised-cosine-ljud)
- [6. Bandförhållanden: QRN-brus, QSB-fading och dåliga förhållanden](#6-bandförhållanden-qrn-brus-qsb-fading-och-dåliga-förhållanden)
- [7. Inställbara slumpvisa övningsgrupper](#7-inställbara-slumpvisa-övningsgrupper)
- [8. Övnings-QSO, tävlingslöpnummer och stationens anropssignal](#8-övnings-qso-tävlingslöpnummer-och-stationens-anropssignal)
- [9. Exportera morseljud till WAV](#9-exportera-morseljud-till-wav)
- [10. Översikt över kortkommandon](#10-översikt-över-kortkommandon)
- [11. Statistik och sparade förinställningar](#11-statistik-och-sparade-förinställningar)
- [12. Datalagring och integritet](#12-datalagring-och-integritet)
- [13. Felsökning och vanliga frågor (FAQ)](#13-felsökning-och-vanliga-frågor-faq)
- [14. Licens och erkännanden](#14-licens-och-erkännanden)

---

## 1. Vad CW Master Pro är och vem det är till för

CW Master Pro är en tillgänglig morsekods-(CW-)tränare och PCM-ljudsynthesizer i ren Python, särskilt framtagen för skärmläsaren NVDA. Varje arbetsflöde — från att lyssna på ren morsekod med raised-cosine-envelopp, till blindmottagningsövningar med tecken-för-tecken-bedömning, till att arbeta sig igenom alla 40 lektioner enligt Koch-metoden, öva realistiska amatörradio-QSO och exportera WAV-övningsfiler — är utformat för smidig användning med tangentbord, tal och punktskrift.

CW Master Pro är utformat för:

- **Blinda och synskadade radioamatörer** som lär sig CW från grunden, bygger upp sin hörselmottagningshastighet eller förbereder sig för tester under realistiskt HF-bandbrus (QRN) och jonosfärisk fading (QSB).
- **Seende och blinda morseentusiaster** som vill ha en lättviktig CW-station utan externa beroenden direkt i NVDA, med matematiskt exakt PARIS-tajming och officiella ARRL-Farnsworth-mellanrum.
- **Instruktörer och klubbutbildare** som vill skapa egna övningstexter, slumpvisa teckengrupper och WAV-filer i 44100 Hz för offline-lyssning.

### Systemkrav

- **Skärmläsare:** NVDA `2026.1` till och med `2026.3.3` (64-bitars, Python 3.13+).
- **Operativsystem:** Microsoft Windows (64-bitars, motsvarande din NVDA-installation).
- **Inga externa beroenden:** Morsekodaren, PCM-ljudsynthesizern, sessionshanteraren och WAV-exportören är skrivna till 100 % i Pythons standardbibliotek. Varken internetanslutning eller extra paket krävs.

### Installation

#### Installera från NVDA:s tilläggsbutik

1. Öppna NVDA-menyn genom att trycka på `NVDA+N`.
2. Gå till **Verktyg** och välj **Tilläggsbutik...**.
3. Växla till fliken **Tillgängliga tillägg**, sök efter `cwMaster` eller `CW Master Pro` och välj **CW Master Pro**.
4. Aktivera **Installera**, vänta tills hämtningen är klar och starta om NVDA när du uppmanas till det.

#### Installera från en `.nvda-addon`-fil

1. Hämta `cwMaster-1.0.0.nvda-addon` till en lämplig mapp.
2. Öppna filen direkt från Utforskaren med `Retur`, **eller** öppna **NVDA-menyn → Verktyg → Tilläggsbutik...**, aktivera **Installera från extern källa...** och välj `cwMaster-1.0.0.nvda-addon`.
3. Bekräfta installationen genom att välja **Ja** och starta sedan om NVDA så att tillägget, menyalternativet under Verktyg, inställningspanelen och kortkommandot läses in.

---

## 2. Snabbstart

Följ de här stegen för att höra din första morsesändning på under en minut:

1. Tryck på `NVDA+Alt+Shift+M` var som helst i Windows, **eller** öppna **NVDA-menyn (`NVDA+N`) → Verktyg → CW Master Pro...**.
2. Fönstret **CW Master Pro - Träningsstation för morsekod** öppnas med tangentbordsfokus direkt i textrutan **Text att sända:**.
3. Skriv in en övningsfras, till exempel `CQ CQ DE W1AW K`, eller tryck på `Ctrl+G` för att direkt generera slumpvisa övningsgrupper.
4. Tryck på `F5` (eller aktivera **Spela upp (F5)**) för att syntetisera och höra morseljudet. NVDA meddelar `Sänder (X.X sekunder).` och startar uppspelningen.
5. Tryck på `F6` (eller aktivera **Stoppa (F6)**) när som helst för att omedelbart avbryta uppspelningen.
6. Tryck på `F7` för att sänka hastigheten med 2 WPM eller `F8` för att höja hastigheten med 2 WPM, och tryck på `Esc` (eller aktivera **Stäng**) när du är klar — dina inställningar sparas automatiskt.

---

## 3. Fönstret för träningsstationen

När dialogrutan **CW Master Pro - Träningsstation för morsekod** öppnas hamnar fokus i **Text att sända:**. Du kan navigera mellan alla kontroller med `Tabb` och `Skift+Tabb`, eller hoppa direkt med vanliga `Alt`-åtkomsttangenter i Windows.

### Kontroller per avsnitt

| Kontroll | Intervall / Alternativ | Syfte |
|---|---|---|
| `Träningsläge:` | `Sändning`, `Mottagning (hörselmottagning)`, `Koch-metoden` | Väljer aktivt träningsflöde. Byte till `Koch-metoden` väljer automatiskt `Aktuell Koch-lektion` som alfabet. |
| `Dölj text (blindmottagning)` | Kryssruta (avmarkerad som standard) | Döljer den sända texten i `Text att sända:` (visar `[Dold i läget blindmottagning]` och låser redigering) i lägena `Mottagning` och `Koch`, så att tal och punktskrift inte avslöjar svaret. |
| `Text att sända:` | Flerradig textruta | Källtext som ska syntetiseras, eller dold platshållare vid blindmottagning. Får startfokus när fönstret öppnas. |
| `Din mottagna text (Mottagning / Koch):` | Flerradig textruta | Här skriver du det du hör på örat under övningar i Mottagning och Koch. |
| `Kontrollera svar` | Knapp | Jämför din mottagna text mot den sända texten, meddelar träffsäkerhetsrapporten, uppdaterar Koch-toppresultat och loggar sessionen. |
| `Starta lektion` | Knapp | Växlar till Koch-metoden, genererar grupper för aktuell Koch-lektion, flyttar fokus till rutan för mottagen text, läser upp lektionens tecken och startar uppspelningen automatiskt. |
| `Nästa lektion` | Knapp | Går vidare till nästa Koch-lektion (upp till lektion 40), sparar framstegen och meddelar dess tecken. |
| `Föregående lektion` | Knapp | Backar till föregående Koch-lektion (ned till lektion 1), sparar framstegen och meddelar dess tecken. |
| Koch-statusetikett | Skrivskyddad text | Visar `Lektion N/40: <tecken> (Bästa: X %)` för den aktiva Koch-lektionen. |
| `Grupper:` | `1` till `100` (standard `20`) | Antal slumpvisa övningsgrupper som genereras av **Generera grupper** eller **Starta lektion**. |
| `Storlek:` | `1` till `8` (standard `5`) | Antal tecken i varje genererad grupp. |
| `Alfabet:` | 5 teckenuppsättningar (standard `Bokstäver (A-Z)`) | Väljer vilka tecken **Generera grupper** hämtar från. |
| `Generera grupper (Ctrl+G)` | Knapp | Genererar slumpvisa övningsgrupper med valt antal, storlek och alfabet samt rensar rutan för mottagen text. |
| `Övnings-QSO` | Knapp | Genererar ett realistiskt CW-QSO för amatörradio — eller en tävlingsutväxling om `Tävlingslöpnummer` är markerat. |
| `Tävlingslöpnummer` | Kryssruta (avmarkerad som standard) | När den är markerad genererar **Övnings-QSO** tävlingsutväxlingar med ett tresiffrigt löpande serienummer (`599 001`, `599 002`, ...). |
| `Spara förinställning (Ctrl+S)` | Knapp | Frågar efter ett namn och sparar aktuell text som en återanvändbar förinställning. |
| `Hantera förinställningar...` | Knapp | Öppnar dialogrutan **Hantera CW-förinställningar** för att läsa in eller ta bort sparade förinställningar. |
| `Tecken-WPM:` | `5` till `60` (standard `20`) | Teckenhastighet i ord per minut (styr längden på enskilda punkter och streck). |
| `Farnsworth-WPM:` | `5` till `60` (standard `12`) | Effektiv total ordhastighet med ARRL-Farnsworth-mellanrum när värdet sätts lägre än `Tecken-WPM`. |
| `Ton (Hz):` | `300` till `1200` (standard `700`) | CW-ljudets tonhöjd i hertz. |
| `Volym (%):` | `0` till `100` (standard `80`) | Utgångsamplitud i procent för det syntetiserade CW-ljudet. |
| `QRN / Brus (%):` | `0` till `100` (standard `0`) | Nivå på atmosfäriskt vitt bakgrundsbrus. |
| `QSB-fading` | Kryssruta (avmarkerad som standard) | Aktiverar kontinuerlig sinusformad jonosfärisk signalfading. |
| `QSB-period (s):` | `1` till `30` (standard `6`) | Längd på en hel QSB-fadingcykel i sekunder. |
| `Dåliga förhållanden` | Knapp | Växlar med ett klick mellan simulerade dåliga HF-förhållanden (`QRN 40 %` + `QSB` på) och rena förhållanden (`QRN 0 %`, `QSB` av). |
| `Sänk WPM (F7)` | Knapp | Sänker `Tecken-WPM` med `2` (minimum `5`) och meddelar den nya hastigheten. |
| `Höj WPM (F8)` | Knapp | Höjer `Tecken-WPM` med `2` (maximum `60`) och meddelar den nya hastigheten. |
| `Spela upp (F5)` | Knapp | Syntetiserar och spelar upp texten i `Text att sända:` via NVDA:s `WavePlayer`. |
| `Stoppa (F6)` | Knapp | Avbryter omedelbart pågående syntes och stoppar uppspelningen. |
| `Exportera WAV...` | Knapp | Strömmar det syntetiserade morseljudet till en 16-bitars mono `.wav`-fil i 44100 Hz. |
| `Statistik...` | Knapp | Öppnar dialogrutan **CW Master Pro - Statistik** med sammanlagda totaler och de 10 senaste sessionerna. |
| `Inställningar...` | Knapp | Sparar aktuella inställningar och öppnar **NVDA:s inställningar → CW Master Pro**. |
| `Hjälp (F1)` | Knapp | Öppnar den här handboken (`readme.html`) i din standardwebbläsare. |
| `Stäng` | Knapp | Stoppar uppspelningen, sparar alla inställningar och stänger fönstret. |

---

## 4. Träningslägen: Sändning, Mottagning och Koch-metoden

CW Master Pro erbjuder tre strukturerade träningslägen som väljs i **Träningsläge:**.

### Sändningsläge

Använd **Sändning** för att lyssna på valfri text du skriver in, läser in från en förinställning eller genererar med **Generera grupper** eller **Övnings-QSO**. I sändningsläge är **Text att sända:** alltid synlig och redigerbar. När uppspelningen avslutas normalt loggas sessionens varaktighet och hastighet i **Statistik...**.

### Mottagningsläge (hörselmottagning)

Använd **Mottagning (hörselmottagning)** för att testa örat och mäta din mottagningssäkerhet:

1. Välj `Mottagning (hörselmottagning)` under **Träningsläge:**.
2. Markera eventuellt **Dölj text (blindmottagning)** så att den sända texten ersätts med `[Dold i läget blindmottagning]` i källrutan och inte av misstag läses upp av NVDA:s tal eller punktskrift.
3. Generera övningsgrupper (`Ctrl+G`), skapa ett **Övnings-QSO** eller läs in en förinställning. När blindmottagning är aktiverad flyttas fokus automatiskt till **Din mottagna text (Mottagning / Koch):**.
4. Tryck på `F5` för att spela upp. Mottagningsläget lägger till en kort inledande paus på 350 ms så att NVDA:s talmeddelande inte överlappar det första morsetecknet.
5. Skriv in det du hör i **Din mottagna text (Mottagning / Koch):** (skiftläge och blanksteg påverkar inte poängsättningen).
6. Aktivera **Kontrollera svar**. CW Master Pro justerar din text mot den sända texten med sekvensmatchning (så att en enda missad bokstav inte gör att alla efterföljande bokstäver blir fel, samtidigt som extra infogade tecken räknas som avdrag) och meddelar: `Du mottog X av Y tecken rätt, Z procent.`. Resultatet sparas i **Statistik...**.

### Koch-metoden (40 progressiva lektioner)

**Koch-metoden** lär ut morsekod i full teckenhastighet (vanligen `20 WPM`) från första dagen, så att du känner igen tecknens ljudrytm i stället för att räkna punkter och streck.

- **40 progressiva lektioner (G4FON-/LCWO-ordning):** Lektion 1 börjar med 2 tecken (`K M`). Varje efterföljande lektion lägger till 1 nytt tecken tills lektion 40 omfattar alla 41 tecken:

```
Lektion 1: K M
Ordning:   K M R S U A P T L O W I . N J E F 0 Y ,
           V G 5 / Q 9 Z H 3 8 B ? 4 2 7 C 1 D 6 X =
```

- **Starta en lektion:** Aktivera **Starta lektion**. CW Master Pro stoppar eventuellt aktivt ljud, växlar till `Koch-metoden` och `Aktuell Koch-lektion`, genererar grupper med dina aktuella värden för **Grupper:** och **Storlek:**, rensar och fokuserar **Din mottagna text (Mottagning / Koch):**, meddelar `Lektion N: <tecken>` och startar uppspelningen automatiskt efter en inledande paus på 350 ms.
- **90-procentskrav för avancemang:** När du har skrivit in det du uppfattade aktiverar du **Kontrollera svar**. Om träffsäkerheten är **90 % eller högre** meddelar NVDA `Lektion N avklarad! Du kan gå vidare till lektion N+1.` (eller `Sista lektionen 40 bemästrad!` på lektion 40). Under 90 % uppmuntrar NVDA dig med `Nå 90 procent för att gå vidare.`.
- **Manuell lektionsnavigering:** Byte av lektion sker aldrig utan din medverkan. Använd **Nästa lektion** och **Föregående lektion** när du är redo att gå vidare eller repetera en tidigare lektion. Din aktuella lektion och ditt bästa resultat för varje lektion sparas automatiskt i `koch_progress.json`.

---

## 5. PARIS-tajming, ARRL-Farnsworth-metoden och raised-cosine-ljud

### Exakt PARIS-tajmingstandard

CW Master Pro implementerar den internationella **PARIS**-tajmingstandarden, där referensordet `PARIS ` motsvarar exakt **50 punktenheter** (31 enheter toner och mellanrum inom tecken plus 19 enheter mellanrum mellan tecken och mellan ord):

- **Punkt (dit):** `1200 / Tecken-WPM` millisekunder (till exempel `60 ms` vid `20 WPM`).
- **Streck (dah):** `3` punktenheter (`180 ms` vid `20 WPM`).
- **Mellanrum inom tecken** (mellan punkter och streck i samma tecken): `1` punktenhet.
- **Teckenmellanrum** (mellan tecken i samma ord): `3` punktenheter.
- **Ordmellanrum** (mellan ord): `7` punktenheter.

### Officiella ARRL-Farnsworth-metoden (W1NJM)

När **Farnsworth-WPM** sätts lägre än **Tecken-WPM** sänds varje enskilt tecken fortfarande i den skarpa rytmen för **Tecken-WPM**, medan tystnaden mellan tecken och mellan ord förlängs proportionellt så att den effektiva ordhastigheten blir exakt **Farnsworth-WPM**:

- **Extra pausutrymme per PARIS-ord:** `Ta = (60000 / Farnsworth-WPM) - (37200 / Tecken-WPM)` millisekunder.
- **Förlängt teckenmellanrum:** `3 * Ta / 19` ms.
- **Förlängt ordmellanrum:** `7 * Ta / 19` ms.

**Räkneexempel (`20/10` WPM):** Med `Tecken-WPM = 20` och `Farnsworth-WPM = 10` är varje punkt `60 ms` (teckenrytm på 20 WPM), `Ta = 6000 - 1860 = 4140 ms`, teckenmellanrummen förlängs till `653,7 ms` och ordmellanrummen till `1525,3 ms` — vilket ger exakt **10 WPM** i effektiv hastighet. När `Farnsworth-WPM` är lika med eller högre än `Tecken-WPM` används standardmässig PARIS-tajming vid `Tecken-WPM`.

### Klickfri raised-cosine-envelopp

Hårt till- och frånslagna sinusvågor skapar skarpa hörbara klick (”nyckelklick”) i början och slutet av varje punkt och streck. CW Master Pro formar varje ton med en mjuk **raised-cosine**-ramp (`cos^2` / halvt Hann-fönster) på 5 ms för uppgång och avklingning, som automatiskt begränsas vid höga WPM så att varje ton börjar och slutar mjukt vid nollamplitud.

### Morsetecken, prosigns och accenter som stöds

CW Master Pro implementerar hela den internationella morsetabellen **ITU-R M.1677-1**:

- **Bokstäver och siffror:** `A–Z` och `0–9`.
- **18 standardskiljetecken:** `. , ? ' ! / ( ) & : ; = + - _ " $ @`.
- **9 prosigns inom vinkelparenteser**, sända sammanhängande utan teckenmellanrum: `<AR>`, `<SK>`, `<VA>`, `<BT>`, `<KN>`, `<AS>`, `<BK>`, `<SOS>` och `<HH>`.
- **13 latinska CW-tecken med diakritiska tecken:** `À`, `Å`, `Ä`, `Æ`, `Ç`, `Ć`, `É`, `È`, `Ñ`, `Ö`, `Ø`, `Ü` och `ß`. Övriga latinska accenttecken mappas automatiskt till sin ASCII-grundbokstav; symboler som inte stöds hoppas över snyggt.

---

## 6. Bandförhållanden: QRN-brus, QSB-fading och dåliga förhållanden

Verkliga kortvågsband i amatörradio är sällan helt tysta. Med CW Master Pro kan du öva upp örat för verklig trafik:

- **QRN / Brus (%) (`0–100 %`):** Blandar in realistiskt kontinuerligt vitt atmosfäriskt brus i både toner och pauser med en förskalad slumppool och oregelbundna steg, så att du aldrig hör upprepade loopar. Välj `0 %` för helt rent studioljud.
- **QSB-fading och QSB-period (s) (`1–30` s, standard `6` s):** Lägger på mjuk sinusformad jonosfärisk fading över hela sändningen och låter signalamplituden variera jämnt mellan `10 %` och `100 %` under den inställda periodtiden.
- **Snabbknappen Dåliga förhållanden:** Aktivera **Dåliga förhållanden** för att omedelbart växla till krävande HF-förhållanden (**40 % QRN** plus **QSB-fading på**). Aktivera **Dåliga förhållanden** en andra gång för att återställa rena bandförhållanden (**QRN 0 %**, **QSB av**).

---

## 7. Inställbara slumpvisa övningsgrupper

Använd gruppgeneratorn för att skapa obegränsat med slumpvisa övningar anpassade till ditt mål:

- **Grupper:** Välj mellan `1` och `100` grupper (standard `20`).
- **Storlek:** Välj mellan `1` och `8` tecken per grupp (standard `5`).
- **Alfabet:** Välj bland fem teckenuppsättningar:
  - `Bokstäver (A-Z)` — versaler i det latinska alfabetet.
  - `Siffror (0-9)` — enbart siffror, perfekt för RST-rapporter och löpnummer.
  - `Bokstäver och siffror` — alfanumerisk blandning för anropssignalträning.
  - `Bokstäver, siffror och skiljetecken` — `A–Z`, `0–9` samt `.,?/=+-@`.
  - `Aktuell Koch-lektion` — begränsar grupperna strikt till tecknen i din aktiva Koch-lektion (tillämpas automatiskt när `Träningsläge` är `Koch-metoden`).

Tryck på `Ctrl+G` eller aktivera **Generera grupper (Ctrl+G)** för att skapa en ny övning. NVDA meddelar `Genererade N grupper med M tecken.`.

---

## 8. Övnings-QSO, tävlingslöpnummer och stationens anropssignal

CW Master Pro kan generera realistiska amatörradiokontakter med en enda knapptryckning:

- **Standardövnings-QSO:** Lämna **Tävlingslöpnummer** avmarkerad och aktivera **Övnings-QSO**. CW Master Pro genererar realistiska QSO med `CQ`, `CQ DX`, DX-anropssignaler, RST-rapporter (`599`, `589`, `579`, `559`), operatörsnamn, QTH-städer, riggar, `73` och prosigns (`<KN>`, `<BT>`, `<AR>`, `<SK>`). NVDA meddelar `Övnings-QSO genererat med <anropssignal>.`.
- **Tävlings-QSO med löpnummer:** Markera **Tävlingslöpnummer** och aktivera **Övnings-QSO** för att generera tävlingsutväxlingar med ett nollutfyllt tresiffrigt löpnummer (till exempel `TEST DE W1AW 599 001 001 BK`). Varje tävlings-QSO räknar automatiskt upp och sparar nästa löpnummer (`001`, `002`, `003`, ...) och NVDA meddelar `Tävlings-QSO genererat med löpnummer NNN.`.
- **Stationens anropssignal (valfritt):** Öppna **NVDA-menyn → Inställningar → Inställningar... → CW Master Pro** (eller aktivera **Inställningar...** i träningsfönstret) och fyll i din signal i **Stationens anropssignal (valfritt):** (ledtext: `t.ex. W1AW`). Som standard är fältet **tomt**, och övnings-QSO använder den neutrala platshållaren `TEST` tills du anger din egen anropssignal.

### Översikt över panelen i NVDA:s inställningar

Alla standardvärden kan också ställas in i **NVDA:s inställningar → CW Master Pro**:

| Inställning | Standard | Intervall / Alternativ |
|---|---|---|
| `Stationens anropssignal (valfritt):` | Tomt (`""`) | Upp till 16 versala alfanumeriska tecken / `/` / `-` |
| `Tecken-WPM:` | `20` | `5` till `60` |
| `Farnsworth-WPM:` | `12` | `5` till `60` |
| `Tonhöjd (Hz):` | `700` | `300` till `1200` |
| `Volym (%):` | `80` | `0` till `100` |
| `QRN / Brus (%):` | `0` | `0` till `100` |
| `Aktivera QSB-fading` | Avmarkerad | Markerad / Avmarkerad |
| `QSB-fadingperiod (sekunder):` | `6` | `1` till `30` |
| `Standardantal grupper:` | `20` | `1` till `100` |
| `Standardstorlek på grupper:` | `5` | `1` till `8` |
| `Standardteckenuppsättning:` | `Bokstäver (A-Z)` | 5 teckenuppsättningar |
| `Nästa tävlingslöpnummer:` | `1` | `1` till `99999` |
| `Dölj sänd text i mottagningsläge (blindmottagning)` | Avmarkerad | Markerad / Avmarkerad |

---

## 9. Exportera morseljud till WAV

Du kan spara valfri inskriven, genererad eller inläst text som en vanlig ljudfil för övning på mobiltelefon, MP3-spelare eller i en ljudredigerare:

1. Skriv in eller generera din övningstext och ställ in hastighet, ton, volym, QRN och QSB efter önskemål.
2. Aktivera **Exportera WAV...**, välj filnamn och målplats och bekräfta.
3. NVDA meddelar `Exporterar WAV-fil...` medan CW Master Pro renderar i en bakgrundstråd och meddelar `WAV-filen har exporterats.` när filen är klar.

### Ljudspecifikation och säkerhet

- **Format:** Standard RIFF WAVE, `44100 Hz`, mono (1 kanal), 16-bitars PCM med tecken (`s16le`).
- **Strömmande och atomisk skrivning:** Ljudet strömmas block för block till en temporär fil som byter namn atomiskt när exporten är klar. Även långa övningar använder minimalt med minne, och om du stänger dialogrutan avbryts exporten snyggt utan att lämna en skadad fil.
- **Skydd på det säkra skrivbordet:** WAV-filexport inaktiveras automatiskt på Windows säkra skrivbord.

---

## 10. Översikt över kortkommandon

### Globala NVDA-kortkommandon

| Kortkommando | Åtgärd | Anmärkningar |
|---|---|---|
| `NVDA+Alt+Shift+M` | Öppnar fönstret för morsekodstränaren CW Master Pro | Verifierat konfliktfritt i NVDA `2026.3.3`. Om fönstret redan är öppet lyfts det fram och får fokus. |
| *(Ej tilldelat som standard)* | Öppnar inställningarna för CW Master Pro | Tilldela valfritt kortkommando i **NVDA-menyn → Inställningar → Inmatningsgester... → CW Master Pro**. |

### Kortkommandon i träningsfönstret

Alla fönsterkortkommandon fungerar oavsett vilken kontroll som har fokus i **CW Master Pro - Träningsstation för morsekod**:

| Kortkommando | Åtgärd |
|---|---|
| `F5` | Spela upp / sänd aktuell text |
| `F6` | Stoppa ljuduppspelningen omedelbart |
| `F7` | Sänk WPM — minskar Tecken-WPM med `2` |
| `F8` | Höj WPM — ökar Tecken-WPM med `2` |
| `Ctrl+G` | Generera slumpvisa övningsgrupper |
| `Ctrl+S` | Spara aktuell text som en namngiven förinställning |
| `F1` | Öppna hjälpdokumentationen (`readme.html`) |
| `Esc` | Stoppa uppspelningen, spara inställningarna och stäng fönstret |

---

## 11. Statistik och sparade förinställningar

### Sessionsstatistik

Aktivera **Statistik...** för att öppna **CW Master Pro - Statistik**:

- **Sammanfattningsrad:** Visar `Totalt antal sessioner`, `Genomsnittlig träffsäkerhet`, `Bästa hastighet` (WPM) och `Total övningstid` (sekunder) över alla sparade sessioner (internt sparas upp till 500 sessioner).
- **Senaste sessioner (senaste 10):** Tillgänglig tabell över de 10 senaste sessionerna (senaste överst) med kolumnerna **Datum**, **Läge** (inklusive `Koch L<N>` för Koch-övningar), **WPM** (`Tecken/Farnsworth`), **Träffsäkerhet** (`rätt/totalt (procent %)` eller `Ej tillämpligt` för sändningssessioner) och **Varaktighet**.
- **Rensa historik:** Raderar all sparad statistik efter en tillgänglig Ja/Nej-bekräftelse.

### Sparade textförinställningar

- **Spara en förinställning:** Tryck på `Ctrl+S` eller aktivera **Spara förinställning (Ctrl+S)**, skriv ett beskrivande namn (till exempel `CQ DX-anrop` eller `Min anropssignal`) och tryck på `Retur`.
- **Läsa in eller ta bort en förinställning:** Aktivera **Hantera förinställningar...** för att öppna **Hantera CW-förinställningar**. Välj en post under **Sparade förinställningar:** och aktivera **Läs in** för att föra över den till tränaren, eller **Ta bort** (med Ja/Nej-bekräftelse) för att radera den permanent.

---

## 12. Datalagring och integritet

### Var dina data lagras

Alla användarinställningar och träningsdata stannar i NVDA:s egen konfigurationsmapp (`<configPath>`: `%APPDATA%\nvda\` vid installerad NVDA, eller `<portabel NVDA-mapp>\userConfig\` för portabla kopior):

| Plats | Innehåll |
|---|---|
| `config.conf["cwmaster"]` | Skalära användarinställningar (registrerade via `config.configSections` i NVDA `2026.3+` och `config.conf.spec` i NVDA `2026.1`–`2026.2`). |
| `<configPath>\cwmaster\config.json` | Atomisk JSON-säkerhetskopia/reserv av dina skalära inställningar. |
| `<configPath>\cwmaster\koch_progress.json` | Aktuellt Koch-lektionsnummer (`1–40`) och bästa träffsäkerhetsresultat per lektion. |
| `<configPath>\cwmaster\stats.json` | Historik över träningssessioner (upp till 500 poster). |
| `<configPath>\cwMaster_presets.json` | Sparade namngivna CW-textförinställningar. |

### Integritet, säkerhet och avinstallation

- **100 % offline:** CW Master Pro gör inga nätverksanrop och skickar ingen telemetri.
- **Skrivskydd och säkert skrivbord:** Diskskrivningar respekterar `NVDAState.shouldWriteToDisk()`, och WAV-export samt öppning av hjälp i extern webbläsare inaktiveras automatiskt på Windows säkra skrivbord.
- **Data bevaras vid avinstallation:** Vid avinstallation av CW Master Pro avregistreras konfigurationsavsnittet snyggt och dina förinställningar, Koch-framsteg och statistikfiler tas **aldrig** bort i tysthet.

---

## 13. Felsökning och vanliga frågor (FAQ)

### Jag trycker på Spela upp (F5) men hör ingenting

1. Kontrollera **Volym (%)** i träningsfönstret (måste vara större än `0`, standard `80`).
2. Kontrollera **Ton (Hz)** (prova `700 Hz`, mitt i det mänskliga hörselområdet).
3. Kontrollera att texten innehåller giltiga morsetecken (`A–Z`, `0–9`, skiljetecken som stöds eller prosigns). Annars meddelar NVDA `Inga sändbara morsetecken hittades.`.
4. Kontrollera vald ljudutgångsenhet i NVDA och Windows volymmixer — CW Master Pro spelar upp ljud genom NVDA:s `WavePlayer` (`AudioPurpose.SOUNDS`).

### Ljudet avbryts tidigt, överlappar eller startar inte en andra gång

CW Master Pro förhindrar överlappande sändningar: om ljud redan spelas upp när du trycker på `F5` meddelar NVDA `Uppspelning pågår redan. Tryck på F6 för att stoppa.`. Tryck först på `F6` för att stoppa uppspelningen direkt och tryck sedan på `F5` igen.

### Varför läses inte texten i ”Text att sända:” upp, eller visar ”[Dold i läget blindmottagning]”?

Du har **Dölj text (blindmottagning)** markerad samtidigt som du är i läget **Mottagning (hörselmottagning)** eller **Koch-metoden**. Detta döljer medvetet facit så att du kan öva rent på hörsel. Avmarkera **Dölj text (blindmottagning)** eller växla till läget **Sändning** när du vill läsa eller redigera källtexten direkt.

### Hur fungerar CW Master Pro med NVDA 2026.1 till 2026.3.3?

CW Master Pro 1.0.0 är särskilt framtaget för 64-bitars NVDA `2026.1`–`2026.3.3` (Python 3.13+). Tillägget använder automatiskt `config.configSections` i NVDA `2026.3+`, faller snyggt tillbaka på `config.conf.spec` i NVDA `2026.1`/`2026.2`, använder moderna bekräftelsedialoger via `gui.message.MessageDialog` och använder det konfliktfria globala kortkommandot `NVDA+Alt+Shift+M`.

### Varför ändras inte Farnsworth-hastigheten när jag ställer in Farnsworth-WPM högre än Tecken-WPM?

Per definition förlänger Farnsworth-mellanrum bara pauserna mellan tecken och ord när `Farnsworth-WPM` är **lägre** än `Tecken-WPM`. Om `Farnsworth-WPM` är lika med eller högre än `Tecken-WPM` används vanlig PARIS-tajming vid `Tecken-WPM`.

### Varför kan jag inte exportera WAV-filer eller öppna Hjälp på låsskärmen eller vid en UAC-dialog?

Av säkerhetsskäl begränsar NVDA externa fildialoger och webbläsarstarter på Windows säkra skrivbord. Återgå till din vanliga skrivbordssession för att exportera WAV-filer eller läsa handboken i webbläsaren.

---

## 14. Licens och erkännanden

- **Författare:** Melhym Quemel (`mpquemel@gmail.com`)
- **Version:** 1.0.0
- **Projektsida:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)
- **Implementerade standarder och metoder:** Internationell morsekod enligt ITU-R M.1677-1, officiell ARRL-Farnsworth-tajming (W1NJM) samt den klassiska Koch-sekvensen i 40 lektioner enligt G4FON / LCWO.
- **Licens:** CW Master Pro är fri programvara som distribueras under **GNU General Public License version 2 (GPL v2)**. Se filen `LICENSE` som medföljer tillägget eller besök [https://www.gnu.org/licenses/gpl-2.0.html](https://www.gnu.org/licenses/gpl-2.0.html).
