# CW Master Pro — Allenatore accessibile di codice Morse per radioamatori

- **Autore:** Melhym Quemel (`mpquemel@gmail.com`)
- **Versione:** 1.0.0
- **Compatibilità:** NVDA da 2026.1 a 2026.3.3 (64 bit, Windows, Python 3.13+)
- **Licenza:** GNU General Public License v2 (GPL v2)
- **Pagina del progetto:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)

---

## Indice

- [1. Cos'è CW Master Pro e a chi è rivolto](#1-cosè-cw-master-pro-e-a-chi-è-rivolto)
- [2. Avvio rapido](#2-avvio-rapido)
- [3. La finestra della stazione di allenamento](#3-la-finestra-della-stazione-di-allenamento)
- [4. Modalità di allenamento: Trasmissione, Ricezione e Metodo Koch](#4-modalità-di-allenamento-trasmissione-ricezione-e-metodo-koch)
- [5. Temporizzazione PARIS, metodo Farnsworth ARRL e audio a coseno rialzato](#5-temporizzazione-paris-metodo-farnsworth-arrl-e-audio-a-coseno-rialzato)
- [6. Condizioni di banda: rumore QRN, fading QSB e condizioni difficili](#6-condizioni-di-banda-rumore-qrn-fading-qsb-e-condizioni-difficili)
- [7. Gruppi di pratica casuali parametrizzabili](#7-gruppi-di-pratica-casuali-parametrizzabili)
- [8. QSO di pratica, seriali contest e nominativo di stazione](#8-qso-di-pratica-seriali-contest-e-nominativo-di-stazione)
- [9. Esportazione dell'audio Morse in formato WAV](#9-esportazione-dellaudio-morse-in-formato-wav)
- [10. Riferimento delle scorciatoie da tastiera](#10-riferimento-delle-scorciatoie-da-tastiera)
- [11. Statistiche e preimpostazioni salvate](#11-statistiche-e-preimpostazioni-salvate)
- [12. Archiviazione dei dati e privacy](#12-archiviazione-dei-dati-e-privacy)
- [13. Risoluzione dei problemi e domande frequenti (FAQ)](#13-risoluzione-dei-problemi-e-domande-frequenti-faq)
- [14. Licenza e crediti](#14-licenza-e-crediti)

---

## 1. Cos'è CW Master Pro e a chi è rivolto

CW Master Pro è un allenatore accessibile di codice Morse (CW) e un sintetizzatore audio PCM in puro Python progettato specificamente per lo screen reader NVDA. Ogni flusso di lavoro — dall'ascolto di codice Morse pulito con inviluppo a coseno rialzato, agli esercizi di copia alla cieca con valutazione della precisione carattere per carattere, al completamento di tutte le 40 lezioni del Metodo Koch, fino alla pratica di QSO radioamatoriali realistici e all'esportazione di tracce WAV per lo studio offline — è studiato per garantire un utilizzo fluido con tastiera, sintesi vocale e display Braille.

CW Master Pro è pensato per:

- **Radioamatori non vedenti e ipovedenti** che imparano il CW da zero, sviluppano la velocità di decodifica a orecchio o si preparano ai contest in presenza di rumore atmosferico HF realistico (QRN) ed evanescenza ionosferica (fading QSB).
- **Appassionati di codice Morse vedenti e non vedenti** che desiderano una stazione CW leggera e senza dipendenze esterne direttamente all'interno di NVDA, con temporizzazione PARIS matematicamente esatta e spaziatura Farnsworth ufficiale ARRL.
- **Istruttori e formatori di sezione** che desiderano generare testi di esercitazione personalizzati, gruppi casuali di caratteri e file WAV a 44100 Hz per l'ascolto offline.

### Requisiti di sistema

- **Screen reader:** NVDA dalla versione `2026.1` alla `2026.3.3` (64 bit, Python 3.13+).
- **Sistema operativo:** Microsoft Windows (64 bit, corrispondente alla propria installazione di NVDA).
- **Nessuna dipendenza esterna:** il codificatore Morse, il sintetizzatore audio PCM, il gestore delle sessioni e l'esportatore WAV sono scritti interamente con la libreria standard di Python. Non sono richiesti accesso a Internet né pacchetti aggiuntivi.

### Installazione

#### Installazione dallo Store dei componenti aggiuntivi di NVDA

1. Aprire il menu di NVDA premendo `NVDA+N`.
2. Spostarsi su **Strumenti**, quindi scegliere **Store dei componenti aggiuntivi...**.
3. Passare alla scheda **Componenti aggiuntivi disponibili**, cercare `cwMaster` o `CW Master Pro` e selezionare **CW Master Pro**.
4. Attivare **Installa**, attendere il completamento del download e riavviare NVDA quando richiesto.

#### Installazione da un file `.nvda-addon`

1. Scaricare `cwMaster-1.0.0.nvda-addon` in una cartella comoda.
2. Aprire il file direttamente da Esplora file premendo `Invio`, **oppure** aprire **Menu di NVDA → Strumenti → Store dei componenti aggiuntivi...**, attivare **Installa da sorgente esterna...** e selezionare `cwMaster-1.0.0.nvda-addon`.
3. Confermare l'installazione attivando **Sì**, quindi riavviare NVDA affinché vengano caricati il componente aggiuntivo, la voce nel menu Strumenti, il pannello nelle Impostazioni e la scorciatoia da tastiera.

---

## 2. Avvio rapido

Seguire questi passaggi per ascoltare la prima trasmissione in codice Morse in meno di un minuto:

1. Premere `NVDA+Alt+Shift+M` da qualsiasi punto di Windows, **oppure** aprire **Menu di NVDA (`NVDA+N`) → Strumenti → CW Master Pro...**.
2. Si apre la finestra **CW Master Pro - Stazione di allenamento al codice Morse** con il focus della tastiera direttamente nel campo **Testo da trasmettere:**.
3. Digitare una frase di prova, ad esempio `CQ CQ DE W1AW K`, oppure premere `Ctrl+G` per generare subito gruppi di pratica casuali.
4. Premere `F5` (oppure attivare **Riproduci (F5)**) per sintetizzare e ascoltare l'audio Morse. NVDA annuncia `Trasmissione in corso (X.X secondi).` e avvia la riproduzione.
5. Premere `F6` (oppure attivare **Ferma (F6)**) in qualsiasi momento per interrompere subito la riproduzione.
6. Premere `F7` per ridurre la velocità di 2 WPM oppure `F8` per aumentarla di 2 WPM; al termine premere `Esc` (oppure attivare **Chiudi**) — le preferenze vengono salvate automaticamente.

---

## 3. La finestra della stazione di allenamento

All'apertura della finestra **CW Master Pro - Stazione di allenamento al codice Morse**, il focus si posiziona su **Testo da trasmettere:**. È possibile spostarsi tra tutti i controlli con `Tab` e `Maiusc+Tab`, oppure passare direttamente a un controllo usando le scorciatoie `Alt` standard di Windows.

### Controlli per sezione

| Controllo | Intervallo / Opzioni | Scopo |
|---|---|---|
| `Modalità di allenamento:` | `Trasmissione`, `Ricezione (copia a orecchio)`, `Metodo Koch` | Seleziona il flusso di allenamento attivo. Passando a `Metodo Koch` viene selezionato automaticamente `Lezione Koch corrente` come alfabeto. |
| `Nascondi testo (copia alla cieca)` | Casella di controllo (disattivata per impostazione predefinita) | Nasconde il testo trasmesso in `Testo da trasmettere:` (mostrando `[Nascosto in modalità copia alla cieca]` e bloccando la modifica) nelle modalità `Ricezione` e `Koch`, affinché voce e Braille non rivelino la risposta. |
| `Testo da trasmettere:` | Campo di testo multiriga | Testo sorgente da sintetizzare oppure segnaposto nascosto durante la copia alla cieca. Riceve il focus iniziale all'apertura della finestra. |
| `Testo copiato (Ricezione / Koch):` | Campo di testo multiriga | Campo in cui digitare ciò che si ascolta a orecchio negli esercizi di Ricezione e Koch. |
| `Verifica risposta` | Pulsante | Confronta il testo copiato con il testo trasmesso, annuncia il resoconto di precisione, aggiorna i migliori punteggi Koch e registra la sessione. |
| `Avvia lezione` | Pulsante | Passa al Metodo Koch, genera i gruppi per la lezione Koch corrente, sposta il focus sul campo del testo copiato, annuncia i caratteri della lezione e avvia automaticamente la riproduzione. |
| `Lezione successiva` | Pulsante | Avanza alla lezione Koch successiva (fino alla Lezione 40), salva i progressi e annuncia i relativi caratteri. |
| `Lezione precedente` | Pulsante | Torna alla lezione Koch precedente (fino alla Lezione 1), salva i progressi e annuncia i relativi caratteri. |
| Etichetta di stato Koch | Testo in sola lettura | Mostra `Lezione N/40: <caratteri> (Migliore: X%)` per la lezione Koch attiva. |
| `Gruppi:` | Da `1` a `100` (predefinito `20`) | Numero di gruppi casuali generati da **Genera gruppi** o **Avvia lezione**. |
| `Dimensione:` | Da `1` a `8` (predefinito `5`) | Numero di caratteri all'interno di ciascun gruppo generato. |
| `Alfabeto:` | 5 set di caratteri (predefinito `Lettere (A-Z)`) | Seleziona l'insieme di caratteri da cui **Genera gruppi** estrae i simboli. |
| `Genera gruppi (Ctrl+G)` | Pulsante | Genera gruppi di pratica casuali usando numero, dimensione e alfabeto selezionati e svuota il campo del testo copiato. |
| `QSO di pratica` | Pulsante | Genera un QSO radioamatoriale in CW realistico, oppure uno scambio da contest se `Seriale contest` è selezionata. |
| `Seriale contest` | Casella di controllo (disattivata per impostazione predefinita) | Se attivata, **QSO di pratica** genera scambi da contest con numero seriale progressivo a 3 cifre (`599 001`, `599 002`, ...). |
| `Salva preimpostazione (Ctrl+S)` | Pulsante | Richiede un nome e salva il testo corrente come preimpostazione riutilizzabile. |
| `Gestisci preimpostazioni...` | Pulsante | Apre la finestra **Gestisci preimpostazioni CW** per caricare o eliminare le preimpostazioni salvate. |
| `WPM caratteri:` | Da `5` a `60` (predefinito `20`) | Velocità dei singoli caratteri in parole al minuto (determina la durata di punti e linee). |
| `WPM Farnsworth:` | Da `5` a `60` (predefinito `12`) | Velocità effettiva complessiva tramite spaziatura Farnsworth ARRL quando impostata su un valore inferiore a `WPM caratteri`. |
| `Tono (Hz):` | Da `300` a `1200` (predefinito `700`) | Frequenza della nota audio CW in Hertz. |
| `Volume (%):` | Da `0` a `100` (predefinito `80`) | Percentuale di ampiezza in uscita dell'audio CW sintetizzato. |
| `QRN / Rumore (%):` | Da `0` a `100` (predefinito `0`) | Livello del rumore bianco atmosferico di fondo. |
| `Fading QSB` | Casella di controllo (disattivata per impostazione predefinita) | Attiva l'evanescenza sinusoidale continua del segnale di tipo ionosferico. |
| `Periodo QSB (s):` | Da `1` a `30` (predefinito `6`) | Durata in secondi di un ciclo completo di fading QSB. |
| `Condizioni difficili` | Pulsante | Commuta con un solo comando tra condizioni HF simulate difficili (`QRN 40%` + `QSB` attivo) e condizioni pulite (`QRN 0%`, `QSB` disattivato). |
| `Diminuisci WPM (F7)` | Pulsante | Riduce `WPM caratteri` di `2` (minimo `5`) e annuncia la nuova velocità. |
| `Aumenta WPM (F8)` | Pulsante | Aumenta `WPM caratteri` di `2` (massimo `60`) e annuncia la nuova velocità. |
| `Riproduci (F5)` | Pulsante | Sintetizza e riproduce il testo presente in `Testo da trasmettere:` attraverso il `WavePlayer` di NVDA. |
| `Ferma (F6)` | Pulsante | Annulla immediatamente qualsiasi sintesi attiva e interrompe la riproduzione. |
| `Esporta WAV...` | Pulsante | Scrive in streaming l'audio Morse sintetizzato in un file `.wav` mono a 16 bit e 44100 Hz. |
| `Statistiche...` | Pulsante | Apre la finestra **CW Master Pro - Statistiche** con i totali complessivi e le ultime 10 sessioni. |
| `Impostazioni...` | Pulsante | Salva le impostazioni correnti e apre **Impostazioni di NVDA → CW Master Pro**. |
| `Aiuto (F1)` | Pulsante | Apre questo manuale (`readme.html`) nel browser predefinito. |
| `Chiudi` | Pulsante | Interrompe la riproduzione, salva tutte le preferenze e chiude la finestra. |

---

## 4. Modalità di allenamento: Trasmissione, Ricezione e Metodo Koch

CW Master Pro offre tre modalità di allenamento strutturate selezionabili in **Modalità di allenamento:**.

### Modalità Trasmissione

Usare **Trasmissione** per ascoltare qualsiasi testo digitato, caricato da una preimpostazione oppure generato con **Genera gruppi** o **QSO di pratica**. In modalità Trasmissione il campo **Testo da trasmettere:** è sempre visibile e modificabile. Quando la riproduzione termina regolarmente, durata e velocità vengono registrate in **Statistiche...**.

### Modalità Ricezione (copia a orecchio)

Usare **Ricezione (copia a orecchio)** per allenare l'orecchio e misurare la precisione di decodifica:

1. Selezionare `Ricezione (copia a orecchio)` in **Modalità di allenamento:**.
2. Facoltativamente, attivare **Nascondi testo (copia alla cieca)** affinché il testo trasmesso venga sostituito con `[Nascosto in modalità copia alla cieca]` nel campo sorgente e non possa essere letto accidentalmente dalla sintesi vocale o dal display Braille di NVDA.
3. Generare gruppi di pratica (`Ctrl+G`), un **QSO di pratica** oppure caricare una preimpostazione. Quando la copia alla cieca è attiva, il focus passa automaticamente a **Testo copiato (Ricezione / Koch):**.
4. Premere `F5` per avviare l'ascolto. La modalità Ricezione antepone una breve pausa iniziale di 350 ms affinché l'annuncio vocale di NVDA non si sovrapponga al primo carattere Morse.
5. Digitare quanto ascoltato in **Testo copiato (Ricezione / Koch):** (maiuscole/minuscole e spazi non influenzano il punteggio).
6. Attivare **Verifica risposta**. CW Master Pro allinea il testo copiato a quello trasmesso mediante confronto di sequenze (così omettere una singola lettera non penalizza tutte quelle successive, mentre eventuali caratteri aggiunti vengono correttamente penalizzati) e annuncia: `Hai copiato correttamente X caratteri su Y, Z percento.`. Il risultato viene salvato in **Statistiche...**.

### Metodo Koch (40 lezioni progressive)

Il **Metodo Koch** insegna il codice Morse fin dal primo giorno alla piena velocità dei caratteri (tipicamente `20 WPM`), in modo da riconoscere il ritmo sonoro di ogni simbolo anziché contare punti e linee.

- **40 lezioni progressive (sequenza G4FON / LCWO):** la Lezione 1 parte da 2 caratteri (`K M`). Ogni lezione successiva aggiunge 1 nuovo carattere finché la Lezione 40 copre tutti i 41 caratteri:

```
Lezione 1: K M
Ordine:    K M R S U A P T L O W I . N J E F 0 Y ,
           V G 5 / Q 9 Z H 3 8 B ? 4 2 7 C 1 D 6 X =
```

- **Avvio di una lezione:** attivare **Avvia lezione**. CW Master Pro interrompe qualsiasi audio attivo, passa a `Metodo Koch` e `Lezione Koch corrente`, genera i gruppi con i valori correnti di **Gruppi:** e **Dimensione:**, svuota e seleziona **Testo copiato (Ricezione / Koch):**, annuncia `Lezione N: <caratteri>` e avvia automaticamente la riproduzione dopo un margine iniziale di 350 ms.
- **Criterio di avanzamento del 90%:** dopo aver digitato ciò che si è copiato, attivare **Verifica risposta**. Se la precisione è **pari o superiore al 90%**, NVDA annuncia `Lezione N superata! Puoi passare alla lezione N+1.` (oppure `Ultima lezione 40 completata!` alla Lezione 40). Al di sotto del 90%, NVDA incoraggia l'utente con `Raggiungi il 90 percento per avanzare.`.
- **Navigazione manuale tra le lezioni:** l'avanzamento non viene mai imposto automaticamente. Usare **Lezione successiva** e **Lezione precedente** quando si desidera procedere o ripassare una lezione precedente. La lezione corrente e il miglior punteggio di precisione di ogni lezione vengono salvati automaticamente in `koch_progress.json`.

---

## 5. Temporizzazione PARIS, metodo Farnsworth ARRL e audio a coseno rialzato

### Standard di temporizzazione PARIS esatta

CW Master Pro implementa lo standard internazionale **PARIS**, nel quale la parola di riferimento `PARIS ` equivale esattamente a **50 unità di punto** (31 unità tra toni e spazi intra-carattere più 19 unità di spazi tra caratteri e tra parole):

- **Punto (dit):** `1200 / WPM caratteri` millisecondi (ad esempio `60 ms` a `20 WPM`).
- **Linea (dah):** `3` unità di punto (`180 ms` a `20 WPM`).
- **Spazio intra-carattere** (tra punti e linee dello stesso carattere): `1` unità di punto.
- **Spazio tra caratteri** (tra lettere della stessa parola): `3` unità di punto.
- **Spazio tra parole:** `7` unità di punto.

### Metodo Farnsworth ufficiale ARRL (W1NJM)

Quando **WPM Farnsworth** è impostato su un valore inferiore a **WPM caratteri**, ogni singola lettera continua a essere trasmessa al ritmo nitido di **WPM caratteri**, mentre le pause silenziose tra caratteri e tra parole vengono allungate in modo proporzionale affinché la velocità effettiva complessiva sia esattamente pari a **WPM Farnsworth**:

- **Budget di spaziatura aggiuntiva per parola PARIS:** `Ta = (60000 / WPM Farnsworth) - (37200 / WPM caratteri)` millisecondi.
- **Spazio tra caratteri esteso:** `3 * Ta / 19` ms.
- **Spazio tra parole esteso:** `7 * Ta / 19` ms.

**Esempio pratico (`20/10` WPM):** con `WPM caratteri = 20` e `WPM Farnsworth = 10`, ogni punto dura `60 ms` (ritmo dei caratteri a 20 WPM), `Ta = 6000 - 1860 = 4140 ms`, gli spazi tra caratteri si estendono a `653,7 ms` e quelli tra parole a `1525,3 ms`, offrendo esattamente **10 WPM** di velocità effettiva. Quando `WPM Farnsworth` è maggiore o uguale a `WPM caratteri`, viene utilizzata la spaziatura PARIS standard a `WPM caratteri`.

### Inviluppo a coseno rialzato privo di clic

Le onde sinusoidali interrotte bruscamente generano fastidiosi clic udibili («key clicks») all'inizio e alla fine di ogni punto e linea. CW Master Pro modella ogni tono con una rampa morbida di attacco e rilascio a **coseno rialzato** (`cos^2` / semifinestra di Hann) di 5 ms, limitata automaticamente alle velocità più elevate, così che ogni tono inizi e termini dolcemente ad ampiezza zero.

### Caratteri Morse, prosign e accenti supportati

CW Master Pro implementa la tabella Morse internazionale completa **ITU-R M.1677-1**:

- **Lettere e cifre:** `A–Z` e `0–9`.
- **18 segni di punteggiatura standard:** `. , ? ' ! / ( ) & : ; = + - _ " $ @`.
- **9 prosign tra parentesi angolari** trasmessi come sequenze continue senza spazio tra caratteri: `<AR>`, `<SK>`, `<VA>`, `<BT>`, `<KN>`, `<AS>`, `<BK>`, `<SOS>` e `<HH>`.
- **13 caratteri CW latini accentati:** `À`, `Å`, `Ä`, `Æ`, `Ç`, `Ć`, `É`, `È`, `Ñ`, `Ö`, `Ø`, `Ü` e `ß`. Le altre lettere latine accentate vengono ricondotte automaticamente alla lettera ASCII di base; i simboli non supportati vengono ignorati in modo pulito.

---

## 6. Condizioni di banda: rumore QRN, fading QSB e condizioni difficili

Le bande radioamatoriali HF reali sono raramente silenziose. CW Master Pro consente di allenare l'orecchio alla copia in condizioni operative reali:

- **QRN / Rumore (%) (`0–100%`):** miscela un rumore bianco atmosferico continuo e realistico sia nei toni sia nelle pause, utilizzando un bacino casuale prescalato con passi irregolari per evitare qualsiasi effetto di ripetizione ciclica. Impostare `0%` per un audio da studio pulito.
- **Fading QSB e Periodo QSB (s) (`1–30` s, predefinito `6` s):** applica un'evanescenza sinusoidale morbida di tipo ionosferico lungo l'intera trasmissione, facendo oscillare dolcemente l'ampiezza del segnale tra `10%` e `100%` nell'arco del periodo impostato.
- **Commutazione rapida Condizioni difficili:** attivare **Condizioni difficili** per passare immediatamente a condizioni HF impegnative (**40% di QRN** più **fading QSB attivo**). Attivare nuovamente **Condizioni difficili** per ripristinare condizioni di banda pulite (**QRN 0%**, **QSB disattivato**).

---

## 7. Gruppi di pratica casuali parametrizzabili

Il generatore di gruppi permette di creare infiniti esercizi casuali su misura per il proprio obiettivo di studio:

- **Gruppi:** scegliere da `1` a `100` gruppi (predefinito `20`).
- **Dimensione:** scegliere da `1` a `8` caratteri per gruppo (predefinito `5`).
- **Alfabeto:** scegliere tra cinque set di caratteri:
  - `Lettere (A-Z)` — alfabeto latino maiuscolo.
  - `Numeri (0-9)` — sole cifre, ideale per rapporti RST e numeri seriali.
  - `Lettere e numeri` — combinazione alfanumerica per l'allenamento sui nominativi.
  - `Lettere, numeri e punteggiatura` — `A–Z`, `0–9` più `.,?/=+-@`.
  - `Lezione Koch corrente` — limita i gruppi esclusivamente ai caratteri della lezione Koch attiva (applicato automaticamente quando `Modalità di allenamento` è `Metodo Koch`).

Premere `Ctrl+G` oppure attivare **Genera gruppi (Ctrl+G)** per creare un nuovo esercizio. NVDA annuncia `Generati N gruppi da M caratteri.`.

---

## 8. QSO di pratica, seriali contest e nominativo di stazione

CW Master Pro è in grado di generare scambi radioamatoriali realistici con un solo pulsante:

- **QSO di pratica standard:** lasciare deselezionata **Seriale contest** e attivare **QSO di pratica**. CW Master Pro genera scambi realistici completi di `CQ`, `CQ DX`, nominativi DX, rapporti RST (`599`, `589`, `579`, `559`), nomi degli operatori, città QTH, apparati, `73` e prosign (`<KN>`, `<BT>`, `<AR>`, `<SK>`). NVDA annuncia `QSO di pratica generato con <nominativo>.`.
- **QSO da contest con seriali progressivi:** selezionare **Seriale contest** e attivare **QSO di pratica** per generare scambi da contest contenenti un numero seriale progressivo a 3 cifre con zeri iniziali (ad esempio `TEST DE W1AW 599 001 001 BK`). Ogni QSO da contest incrementa e salva automaticamente il seriale successivo (`001`, `002`, `003`, ...) e NVDA annuncia `QSO da contest generato con seriale NNN.`.
- **Nominativo di stazione (facoltativo):** aprire **Menu di NVDA → Preferenze → Impostazioni... → CW Master Pro** (oppure attivare **Impostazioni...** nella finestra dell'allenatore) e inserire il proprio nominativo in **Nominativo di stazione (facoltativo):** (suggerimento: `es. W1AW`). Per impostazione predefinita questo campo è **vuoto** e i QSO di pratica utilizzano il segnaposto neutro `TEST` finché non si inserisce il proprio nominativo.

### Riferimento del pannello Impostazioni di NVDA

Tutti i valori predefiniti possono essere configurati anche in **Impostazioni di NVDA → CW Master Pro**:

| Impostazione | Predefinito | Intervallo / Opzioni |
|---|---|---|
| `Nominativo di stazione (facoltativo):` | Vuoto (`""`) | Fino a 16 caratteri alfanumerici maiuscoli / `/` / `-` |
| `WPM caratteri:` | `20` | Da `5` a `60` |
| `WPM Farnsworth:` | `12` | Da `5` a `60` |
| `Tono (Hz):` | `700` | Da `300` a `1200` |
| `Volume (%):` | `80` | Da `0` a `100` |
| `QRN / Rumore (%):` | `0` | Da `0` a `100` |
| `Attiva fading QSB` | Deselezionata | Selezionata / Deselezionata |
| `Periodo fading QSB (secondi):` | `6` | Da `1` a `30` |
| `Numero predefinito di gruppi:` | `20` | Da `1` a `100` |
| `Dimensione predefinita dei gruppi:` | `5` | Da `1` a `8` |
| `Set di caratteri predefinito:` | `Lettere (A-Z)` | 5 set di caratteri |
| `Prossimo seriale contest:` | `1` | Da `1` a `99999` |
| `Maschera il testo trasmesso in modalità ricezione (copia alla cieca)` | Deselezionata | Selezionata / Deselezionata |

---

## 9. Esportazione dell'audio Morse in formato WAV

È possibile salvare qualsiasi testo digitato, generato o caricato da una preimpostazione come file audio standard per esercitarsi su telefono, lettore MP3 o editor audio:

1. Inserire o generare il testo di esercitazione e configurare velocità, tono, volume, QRN e QSB secondo le proprie preferenze.
2. Attivare **Esporta WAV...**, scegliere il nome e il percorso del file di destinazione e confermare.
3. NVDA annuncia `Esportazione del file WAV in corso...` mentre CW Master Pro genera l'audio in un thread in background e annuncia `File WAV esportato correttamente.` al completamento.

### Specifiche audio e sicurezza

- **Formato:** RIFF WAVE standard, `44100 Hz`, mono (1 canale), PCM a 16 bit con segno (`s16le`).
- **Streaming e scrittura atomica:** l'audio viene scritto a blocchi in un file temporaneo e rinominato atomicamente al termine, così anche esercitazioni molto lunghe occupano pochissima memoria e chiudere la finestra annulla l'esportazione in modo pulito senza lasciare file corrotti.
- **Protezione sul desktop protetto:** l'esportazione dei file WAV è disabilitata automaticamente sul desktop protetto di Windows.

---

## 10. Riferimento delle scorciatoie da tastiera

### Scorciatoie globali di NVDA

| Scorciatoia | Azione | Note |
|---|---|---|
| `NVDA+Alt+Shift+M` | Apre la finestra dell'allenatore di codice Morse CW Master Pro | Verificata priva di conflitti in NVDA `2026.3.3`. Se è già aperta, porta la finestra in primo piano e le assegna il focus. |
| *(Non assegnata per impostazione predefinita)* | Apre le impostazioni di CW Master Pro | È possibile assegnare qualsiasi scorciatoia personalizzata in **Menu di NVDA → Preferenze → Gesti di immissione... → CW Master Pro**. |

### Scorciatoie della finestra dell'allenatore

Tutte le scorciatoie della finestra funzionano indipendentemente dal controllo che ha il focus all'interno di **CW Master Pro - Stazione di allenamento al codice Morse**:

| Scorciatoia | Azione |
|---|---|
| `F5` | Riproduce / trasmette il testo corrente |
| `F6` | Interrompe immediatamente la riproduzione audio |
| `F7` | Diminuisci WPM — riduce WPM caratteri di `2` |
| `F8` | Aumenta WPM — incrementa WPM caratteri di `2` |
| `Ctrl+G` | Genera gruppi di pratica casuali |
| `Ctrl+S` | Salva il testo corrente come preimpostazione con nome |
| `F1` | Apre la documentazione della guida (`readme.html`) |
| `Esc` | Interrompe la riproduzione, salva le impostazioni e chiude la finestra |

---

## 11. Statistiche e preimpostazioni salvate

### Statistiche delle sessioni

Attivare **Statistiche...** per aprire **CW Master Pro - Statistiche**:

- **Riga di riepilogo complessivo:** mostra `Sessioni totali`, `Precisione media`, `Velocità migliore` (WPM) e `Pratica totale` (secondi) su tutte le sessioni registrate (internamente vengono conservate fino a 500 sessioni).
- **Sessioni recenti (ultime 10):** tabella accessibile delle 10 sessioni più recenti (dalla più recente alla meno recente) con le colonne **Data**, **Modalità** (incluso `Koch L<N>` per le lezioni Koch), **WPM** (`Caratteri/Farnsworth`), **Precisione** (`corretti/totali (pct%)`, oppure `N/D` per le sessioni di Trasmissione) e **Durata**.
- **Cancella cronologia:** elimina tutte le statistiche registrate previa finestra di conferma accessibile Sì/No.

### Preimpostazioni di testo salvate

- **Salvataggio di una preimpostazione:** premere `Ctrl+S` oppure attivare **Salva preimpostazione (Ctrl+S)**, inserire un nome descrittivo (ad esempio `Chiamata CQ DX` o `Mio nominativo`) e premere `Invio`.
- **Caricamento o eliminazione di una preimpostazione:** attivare **Gestisci preimpostazioni...** per aprire **Gestisci preimpostazioni CW**. Selezionare una voce in **Preimpostazioni salvate:** e attivare **Carica** per inserirla nell'allenatore, oppure **Elimina** (con conferma Sì/No) per rimuoverla definitivamente.

---

## 12. Archiviazione dei dati e privacy

### Dove vengono salvati i dati

Tutte le impostazioni e i dati utente restano all'interno della cartella di configurazione di NVDA (`<configPath>`: `%APPDATA%\nvda\` su NVDA installato, oppure `<cartella NVDA portabile>\userConfig\` sulle copie portabili):

| Percorso | Contenuto |
|---|---|
| `config.conf["cwmaster"]` | Preferenze scalari dell'utente (registrate tramite `config.configSections` su NVDA `2026.3+` e tramite `config.conf.spec` su NVDA `2026.1`–`2026.2`). |
| `<configPath>\cwmaster\config.json` | Copia di sicurezza/fallback atomica in formato JSON delle preferenze scalari. |
| `<configPath>\cwmaster\koch_progress.json` | Numero della lezione Koch corrente (`1–40`) e miglior punteggio di precisione per ciascuna lezione. |
| `<configPath>\cwmaster\stats.json` | Cronologia delle sessioni di allenamento (fino a 500 registrazioni). |
| `<configPath>\cwMaster_presets.json` | Preimpostazioni di testo CW salvate con nome. |

### Privacy, sicurezza e disinstallazione

- **100% offline:** CW Master Pro non effettua alcuna richiesta di rete e non invia alcuna telemetria.
- **Sicurezza in sola lettura e sul desktop protetto:** le scritture su disco rispettano `NVDAState.shouldWriteToDisk()`; inoltre l'esportazione WAV e l'apertura della guida nel browser esterno vengono disabilitate automaticamente sul desktop protetto di Windows.
- **Dati preservati alla disinstallazione:** la disinstallazione di CW Master Pro rimuove in modo pulito la propria sezione di configurazione e non elimina **mai** silenziosamente i file di preimpostazioni, i progressi Koch o le statistiche.

---

## 13. Risoluzione dei problemi e domande frequenti (FAQ)

### Premo Riproduci (F5) ma non sento nulla

1. Controllare **Volume (%)** nella finestra dell'allenatore (deve essere maggiore di `0`, predefinito `80`).
2. Controllare **Tono (Hz)** (provare `700 Hz`, nel cuore della gamma uditiva umana).
3. Assicurarsi che il testo contenga caratteri Morse validi (`A–Z`, `0–9`, punteggiatura supportata o prosign). In caso contrario, NVDA annuncia `Nessun carattere Morse trasmissibile trovato.`.
4. Controllare il dispositivo di uscita audio selezionato in NVDA e il Mixer volume di Windows: CW Master Pro riproduce l'audio tramite il `WavePlayer` di NVDA (`AudioPurpose.SOUNDS`).

### L'audio si interrompe prima, si sovrappone o non riparte una seconda volta

CW Master Pro impedisce trasmissioni sovrapposte: se l'audio è già in riproduzione e si preme `F5`, NVDA annuncia `La riproduzione è già in corso. Premere F6 per fermarla.`. Premere prima `F6` per interrompere immediatamente la riproduzione, poi premere di nuovo `F5`.

### Perché il testo in "Testo da trasmettere:" non viene letto o mostra "[Nascosto in modalità copia alla cieca]"?

È selezionata l'opzione **Nascondi testo (copia alla cieca)** mentre ci si trova nella modalità **Ricezione (copia a orecchio)** o **Metodo Koch**. Questo nasconde intenzionalmente la risposta per consentire la copia esclusivamente a orecchio. Deselezionare **Nascondi testo (copia alla cieca)** o passare alla modalità **Trasmissione** ogni volta che si desidera leggere o modificare direttamente il testo sorgente.

### Come funziona CW Master Pro con NVDA da 2026.1 a 2026.3.3?

CW Master Pro 1.0.0 è realizzato appositamente per NVDA a 64 bit `2026.1`–`2026.3.3` (Python 3.13+). Utilizza automaticamente `config.configSections` su NVDA `2026.3+`, ricorre in modo pulito a `config.conf.spec` su NVDA `2026.1`/`2026.2`, impiega i moderni dialoghi di conferma `gui.message.MessageDialog` e adotta la scorciatoia globale priva di conflitti `NVDA+Alt+Shift+M`.

### Perché la velocità Farnsworth non cambia se imposto WPM Farnsworth superiore a WPM caratteri?

Per definizione, la spaziatura Farnsworth allunga le pause tra caratteri e parole solo quando `WPM Farnsworth` è **inferiore** a `WPM caratteri`. Se `WPM Farnsworth` è uguale o superiore a `WPM caratteri`, viene utilizzata la temporizzazione PARIS standard alla velocità di `WPM caratteri`.

### Perché non posso esportare file WAV o aprire la Guida nella schermata di blocco o nei prompt UAC?

Per motivi di sicurezza, NVDA limita le finestre di salvataggio file esterne e l'avvio del browser sul desktop protetto di Windows. Tornare alla normale sessione desktop per esportare file WAV o consultare la guida nel browser.

---

## 14. Licenza e crediti

- **Autore:** Melhym Quemel (`mpquemel@gmail.com`)
- **Versione:** 1.0.0
- **Pagina del progetto:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)
- **Standard e metodi implementati:** codice Morse internazionale ITU-R M.1677-1, temporizzazione Farnsworth ufficiale ARRL (W1NJM) e classica sequenza Koch di 40 lezioni G4FON / LCWO.
- **Licenza:** CW Master Pro è software libero distribuito nei termini della **GNU General Public License versione 2 (GPL v2)**. Consultare il file `LICENSE` incluso nel componente aggiuntivo oppure visitare [https://www.gnu.org/licenses/gpl-2.0.html](https://www.gnu.org/licenses/gpl-2.0.html).
