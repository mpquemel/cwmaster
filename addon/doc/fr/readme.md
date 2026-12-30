# CW Master Pro — Entraîneur de code Morse accessible pour le radioamateurisme

- **Auteur :** Melhym Quemel (`mpquemel@gmail.com`)
- **Version :** 1.0.0
- **Compatibilité :** NVDA 2026.1 à 2026.3.3 (64 bits, Windows, Python 3.13+)
- **Licence :** GNU General Public License v2 (GPL v2)
- **Page du projet :** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)

---

## Table des matières

- [1. Qu'est-ce que CW Master Pro et à qui s'adresse-t-il](#table-des-matières)
- [2. Démarrage rapide](#1-quest-ce-que-cw-master-pro-et-à-qui-sadresse-t-il)
- [3. La fenêtre de la station d'entraînement](#2-démarrage-rapide)
- [4. Modes d'entraînement : Émission, Réception et Méthode de Koch](#3-la-fenêtre-de-la-station-dentraînement)
- [5. Cadencement PARIS, méthode Farnsworth de l'ARRL et audio en cosinus surélevé](#4-modes-dentraînement-émission-réception-et-méthode-de-koch)
- [6. Conditions de bande : bruit QRN, évanouissement QSB et mauvaises conditions](#5-cadencement-paris-méthode-farnsworth-de-larrl-et-audio-en-cosinus-surélevé)
- [7. Groupes d'entraînement aléatoires paramétrables](#6-conditions-de-bande-bruit-qrn-évanouissement-qsb-et-mauvaises-conditions)
- [8. QSO d'entraînement, numéros de série de concours et indicatif de station](#7-groupes-dentraînement-aléatoires-paramétrables)
- [9. Exportation de l'audio Morse au format WAV](#8-qso-dentraînement-numéros-de-série-de-concours-et-indicatif-de-station)
- [10. Référence des raccourcis clavier](#9-exportation-de-laudio-morse-au-format-wav)
- [11. Statistiques et préréglages enregistrés](#10-référence-des-raccourcis-clavier)
- [12. Stockage des données et confidentialité](#11-statistiques-et-préréglages-enregistrés)
- [13. Dépannage et FAQ](#12-stockage-des-données-et-confidentialité)
- [14. Licence et crédits](#13-dépannage-et-faq)

---

## 1. Qu'est-ce que CW Master Pro et à qui s'adresse-t-il

CW Master Pro est un entraîneur de code Morse (CW) accessible et un synthétiseur audio PCM écrit en Python pur, conçu spécifiquement pour le lecteur d'écran NVDA. Chaque flux de travail — de l'écoute d'un code Morse propre en cosinus surélevé aux exercices de copie à l'aveugle avec évaluation caractère par caractère, en passant par l'ensemble des 40 leçons de la méthode de Koch, la pratique de QSO radioamateurs réalistes et l'exportation de pistes d'entraînement WAV — est pensé pour une utilisation fluide au clavier, à la synthèse vocale et en braille.

CW Master Pro s'adresse aux publics suivants :

- **Les opérateurs radioamateurs aveugles et malvoyants** qui apprennent la CW à partir de zéro, développent leur vitesse de copie de tête ou se préparent aux concours dans des conditions réalistes de bruit de bande HF (QRN) et d'évanouissement ionosphérique (QSB).
- **Les passionnés de Morse voyants et aveugles** qui souhaitent disposer d'une station CW légère et sans dépendance dans NVDA, dotée d'un cadencement PARIS mathématiquement exact et de l'espacement Farnsworth officiel de l'ARRL.
- **Les formateurs et animateurs de radio-clubs** qui souhaitent générer des textes d'entraînement personnalisés, des groupes de caractères aléatoires et des fichiers WAV à 44100 Hz pour une écoute hors ligne.

### Configuration requise

- **Lecteur d'écran :** NVDA `2026.1` à `2026.3.3` (64 bits, Python 3.13+).
- **Système d'exploitation :** Microsoft Windows (64 bits, correspondant à votre installation de NVDA).
- **Aucune dépendance externe :** L'encodeur Morse, le synthétiseur audio PCM, le gestionnaire de sessions et l'exportateur WAV reposent à 100% sur la bibliothèque standard de Python. Aucun accès à Internet ni aucun paquet externe n'est requis.

### Installation

#### Installation depuis la Boutique d'extensions de NVDA

1. Ouvrez le menu NVDA en appuyant sur `NVDA+N`.
2. Allez dans **Outils**, puis choisissez **Boutique d'extensions...**.
3. Passez à l'onglet **Extensions disponibles**, recherchez `cwMaster` ou `CW Master Pro`, puis sélectionnez **CW Master Pro**.
4. Activez **Installer**, attendez la fin du téléchargement et redémarrez NVDA lorsque cela vous est demandé.

#### Installation à partir d'un fichier `.nvda-addon`

1. Téléchargez `cwMaster-1.0.0.nvda-addon` dans un dossier de votre choix.
2. Ouvrez le fichier directement depuis l'Explorateur de fichiers en appuyant sur `Enter`, **ou** ouvrez **Menu NVDA → Outils → Boutique d'extensions...**, activez **Installer à partir d'une source externe...** et sélectionnez `cwMaster-1.0.0.nvda-addon`.
3. Confirmez l'installation en activant **Oui**, puis redémarrez NVDA afin que le module, l'entrée du menu Outils, le panneau Paramètres et le raccourci clavier soient chargés.

---

## 2. Démarrage rapide

Suivez ces étapes pour entendre votre première transmission en code Morse en moins d'une minute :

1. Appuyez sur `NVDA+Alt+Shift+M` depuis n'importe où dans Windows, **ou** ouvrez **Menu NVDA (`NVDA+N`) → Outils → CW Master Pro...**.
2. La fenêtre **CW Master Pro - Station d'entraînement au code Morse** s'ouvre avec le focus clavier directement dans la zone **Texte à transmettre :**.
3. Saisissez une phrase d'entraînement, par exemple `CQ CQ DE W1AW K`, ou appuyez sur `Ctrl+G` pour générer immédiatement des groupes d'entraînement aléatoires.
4. Appuyez sur `F5` (ou activez **Lire (F5)**) pour synthétiser et écouter l'audio Morse. NVDA annonce `Transmitting (X.X seconds).` et lance la lecture.
5. Appuyez sur `F6` (ou activez **Arrêter (F6)**) à tout moment pour interrompre immédiatement la lecture.
6. Appuyez sur `F7` pour réduire la vitesse de 2 WPM ou sur `F8` pour l'augmenter de 2 WPM, puis appuyez sur `Esc` (ou activez **Fermer**) lorsque vous avez terminé — vos préférences sont enregistrées automatiquement.

---

## 3. La fenêtre de la station d'entraînement

Lorsque la boîte de dialogue **CW Master Pro - Station d'entraînement au code Morse** s'ouvre, le focus se place sur **Texte à transmettre :**. Vous pouvez parcourir tous les contrôles à l'aide de `Tab` et `Shift+Tab`, ou accéder directement à un contrôle grâce aux raccourcis Windows standard avec `Alt`.

### Contrôles par section

| Contrôle | Plage / Options | Rôle |
|---|---|---|
| `Training mode:` | `Transmit`, `Receive (listening copy)`, `Koch method` | Sélectionne le mode d'entraînement actif. Le passage à `Koch method` sélectionne automatiquement `Current Koch lesson` comme alphabet. |
| `Mask text (blind copy)` | Case à cocher (décochée par défaut) | Masque le texte transmis dans `Text to transmit:` (en affichant `[Hidden in blind copy mode]` et en verrouillant l'édition) en mode `Receive` ou `Koch`, afin que la synthèse vocale et le braille ne révèlent pas la réponse. |
| `Text to transmit:` | Zone de texte multiligne | Texte source à synthétiser, ou texte de remplacement masqué lors de la copie à l'aveugle. Reçoit le focus initial à l'ouverture de la fenêtre. |
| `Your copied text (Receive / Koch):` | Zone de texte multiligne | Zone où vous saisissez ce que vous entendez à l'oreille pendant les exercices de réception et de méthode de Koch. |
| `Check Answer` | Bouton | Compare votre texte copié au texte transmis, annonce le rapport de précision, met à jour les meilleurs scores de Koch et enregistre la session. |
| `Start Lesson` | Bouton | Passe en mode Koch, génère des groupes pour la leçon de Koch en cours, place le focus dans la zone de texte copié, annonce les caractères de la leçon et démarre automatiquement la lecture. |
| `Next Lesson` | Bouton | Passe à la leçon de Koch suivante (jusqu'à la leçon 40), enregistre la progression et annonce ses caractères. |
| `Previous Lesson` | Bouton | Revient à la leçon de Koch précédente (jusqu'à la leçon 1), enregistre la progression et annonce ses caractères. |
| Étiquette d'état Koch | Texte en lecture seule | Affiche `Lesson N/40: <chars> (Best: X%)` pour la leçon de Koch active. |
| `Groups:` | `1` à `100` (par défaut `20`) | Nombre de groupes d'entraînement aléatoires générés par **Générer des groupes** ou **Démarrer la leçon**. |
| `Size:` | `1` à `8` (par défaut `5`) | Nombre de caractères dans chaque groupe généré. |
| `Alphabet:` | 5 jeux de caractères (par défaut `Letters (A-Z)`) | Sélectionne l'ensemble de caractères dans lequel **Générer des groupes** puise. |
| `Generate Groups (Ctrl+G)` | Bouton | Génère des groupes d'entraînement aléatoires selon le nombre, la taille et l'alphabet sélectionnés, puis vide votre zone de texte copié. |
| `Practice QSO` | Bouton | Génère un QSO CW radioamateur réaliste — ou un échange de concours si `Contest serial` est coché. |
| `Contest serial` | Case à cocher (décochée par défaut) | Lorsqu'elle est cochée, **QSO d'entraînement** génère des échanges de concours avec un numéro de série séquentiel à 3 chiffres (`599 001`, `599 002`, ...). |
| `Save Preset (Ctrl+S)` | Bouton | Demande un nom et enregistre le texte actuel comme préréglage réutilisable. |
| `Manage Presets...` | Bouton | Ouvre la boîte de dialogue **Gérer les préréglages CW** pour charger ou supprimer des préréglages enregistrés. |
| `Char WPM:` | `5` à `60` (par défaut `20`) | Vitesse des caractères en mots par minute (détermine la durée de chaque point et de chaque trait). |
| `Farnsworth WPM:` | `5` à `60` (par défaut `12`) | Vitesse globale effective des mots avec l'espacement Farnsworth de l'ARRL lorsqu'elle est réglée en dessous de `Char WPM`. |
| `Tone (Hz):` | `300` à `1200` (par défaut `700`) | Fréquence de la tonalité audio CW en Hertz. |
| `Volume (%):` | `0` à `100` (par défaut `80`) | Pourcentage d'amplitude de sortie de l'audio CW synthétisé. |
| `QRN / Noise (%):` | `0` à `100` (par défaut `0`) | Niveau de fond du bruit blanc atmosphérique. |
| `QSB fading` | Case à cocher (décochée par défaut) | Active l'évanouissement sinusoïdal continu du signal ionosphérique. |
| `QSB period (s):` | `1` à `30` (par défaut `6`) | Durée d'un cycle complet d'évanouissement QSB en secondes. |
| `Poor Conditions` | Bouton | Bascule en un clic entre des conditions HF dégradées simulées (`QRN 40%` + `QSB` activé) et des conditions propres (`QRN 0%`, `QSB` désactivé). |
| `WPM Down (F7)` | Bouton | Réduit `Char WPM` de `2` (minimum `5`) et annonce la nouvelle vitesse. |
| `WPM Up (F8)` | Bouton | Augmente `Char WPM` de `2` (maximum `60`) et annonce la nouvelle vitesse. |
| `Play (F5)` | Bouton | Synthétise et lit le texte contenu dans `Text to transmit:` via le `WavePlayer` de NVDA. |
| `Stop (F6)` | Bouton | Annule immédiatement toute synthèse en cours et interrompt la lecture. |
| `Export WAV...` | Bouton | Écrit en flux continu l'audio Morse synthétisé dans un fichier `.wav` mono 16 bits à 44100 Hz. |
| `Statistics...` | Bouton | Ouvre la boîte de dialogue **CW Master Pro - Statistiques** affichant les totaux cumulés et les 10 dernières sessions. |
| `Settings...` | Bouton | Enregistre les paramètres actuels et ouvre **Paramètres de NVDA → CW Master Pro**. |
| `Help (F1)` | Bouton | Ouvre ce manuel (`readme.html`) dans votre navigateur par défaut. |
| `Close` | Bouton | Arrête la lecture, enregistre toutes les préférences et ferme la fenêtre. |

---

## 4. Modes d'entraînement : Émission, Réception et Méthode de Koch

CW Master Pro propose trois modes d'entraînement structurés, sélectionnables dans **Mode d'entraînement :**.

### Mode Émission

Utilisez **Émission** pour écouter tout texte que vous saisissez, chargez depuis un préréglage ou générez avec **Générer des groupes** ou **QSO d'entraînement**. En mode Émission, **Texte à transmettre :** est toujours visible et modifiable. Lorsque la lecture se termine normalement, la durée et la vitesse de la session sont enregistrées dans **Statistiques...**.

### Mode Réception (copie à l'écoute)

Utilisez **Réception (copie à l'écoute)** pour tester votre oreille et mesurer votre précision de copie :

1. Sélectionnez `Receive (listening copy)` dans **Mode d'entraînement :**.
2. Vous pouvez éventuellement cocher **Masquer le texte (copie à l'aveugle)** afin que le texte transmis soit remplacé par `[Hidden in blind copy mode]` dans la zone source et ne puisse pas être lu accidentellement par la synthèse vocale ou l'afficheur braille de NVDA.
3. Générez des groupes d'entraînement (`Ctrl+G`), générez un **QSO d'entraînement** ou chargez un préréglage. Lorsque la copie à l'aveugle est active, le focus se déplace automatiquement vers **Votre texte copié (Réception / Koch) :**.
4. Appuyez sur `F5` pour lancer la lecture. Le mode Réception ajoute un court silence initial de 350 ms afin que l'annonce vocale de NVDA ne recouvre pas le premier caractère Morse.
5. Saisissez ce que vous entendez dans **Votre texte copié (Réception / Koch) :** (la casse et les espaces n'affectent pas le calcul du score).
6. Activez **Vérifier la réponse**. CW Master Pro aligne votre texte sur le texte transmis par correspondance de séquences (afin que l'oubli d'une seule lettre ne pénalise pas toutes les lettres suivantes, tandis que les caractères ajoutés en trop sont correctement pénalisés) et annonce : `You copied X of Y characters correctly, Z percent.`. Le résultat est enregistré dans **Statistiques...**.

### Méthode de Koch (40 leçons progressives)

La **méthode de Koch** enseigne le code Morse à pleine vitesse de caractère (généralement `20 WPM`) dès le premier jour, afin que vous reconnaissiez le rythme des caractères à l'oreille plutôt que de compter les points et les traits.

- **40 leçons progressives (séquence G4FON / LCWO) :** La leçon 1 commence avec 2 caractères (`K M`). Chaque leçon suivante ajoute 1 nouveau caractère jusqu'à ce que la leçon 40 couvre l'ensemble des 41 caractères :

```
Lesson 1:  K M
Order:     K M R S U A P T L O W I . N J E F 0 Y ,
           V G 5 / Q 9 Z H 3 8 B ? 4 2 7 C 1 D 6 X =
```

- **Démarrer une leçon :** Activez **Démarrer la leçon**. CW Master Pro arrête tout audio actif, bascule vers `Koch method` et `Current Koch lesson`, génère des groupes selon vos valeurs actuelles de **Groupes :** et **Taille :**, vide et place le focus sur **Votre texte copié (Réception / Koch) :**, annonce `Lesson N: <chars>` et lance automatiquement la lecture après un silence initial de 350 ms.
- **Critère de progression à 90% :** Après avoir saisi ce que vous avez copié, activez **Vérifier la réponse**. Si votre précision atteint **90% ou plus**, NVDA annonce `Lesson N passed! You may advance to lesson N+1.` (ou `Final lesson 40 mastered!` à la leçon 40). Si elle est inférieure à 90%, NVDA vous encourage en annonçant `Reach 90 percent to advance.`.
- **Navigation manuelle entre les leçons :** Le passage à la leçon suivante n'est jamais imposé à votre insu. Utilisez **Leçon suivante** et **Leçon précédente** dès que vous êtes prêt à avancer ou à réviser une leçon antérieure. Votre leçon actuelle et votre meilleur score de précision pour chaque leçon sont enregistrés automatiquement dans `koch_progress.json`.

---

## 5. Cadencement PARIS, méthode Farnsworth de l'ARRL et audio en cosinus surélevé

### Norme exacte de cadencement PARIS

CW Master Pro applique la norme internationale de cadencement **PARIS**, selon laquelle le mot de référence `PARIS ` correspond exactement à **50 unités de point** (31 unités de tonalités et d'espaces intra-caractères plus 19 unités d'espaces inter-caractères et inter-mots) :

- **Point (dit) :** `1200 / Char WPM` millisecondes (par exemple, `60 ms` à `20 WPM`).
- **Trait (dah) :** `3` unités de point (`180 ms` à `20 WPM`).
- **Espace intra-caractère** (entre les points et les traits d'un même caractère) : `1` unité de point.
- **Espace inter-caractère** (entre les caractères d'un même mot) : `3` unités de point.
- **Espace inter-mots** (entre les mots) : `7` unités de point.

### Méthode Farnsworth officielle de l'ARRL (W1NJM)

Lorsque **Farnsworth WPM** est réglé à une valeur inférieure à **Char WPM**, chaque lettre individuelle continue d'être transmise au rythme net de **Char WPM**, tandis que les silences entre les caractères et entre les mots sont allongés proportionnellement afin que la cadence globale des mots corresponde exactement à **Farnsworth WPM** :

- **Temps d'espacement supplémentaire par mot PARIS :** `Ta = (60000 / Farnsworth WPM) - (37200 / Char WPM)` millisecondes.
- **Espace inter-caractère allongé :** `3 * Ta / 19` ms.
- **Espace inter-mots allongé :** `7 * Ta / 19` ms.

**Exemple concret (`20/10` WPM) :** Avec `Char WPM = 20` et `Farnsworth WPM = 10`, chaque point dure `60 ms` (rythme de caractères à 20 WPM), `Ta = 6000 - 1860 = 4140 ms`, les espaces inter-caractères s'allongent à `653.7 ms` et les espaces inter-mots à `1525.3 ms` — offrant ainsi une vitesse effective exacte de **10 WPM**. Lorsque `Farnsworth WPM` est supérieur ou égal à `Char WPM`, l'espacement PARIS standard à `Char WPM` est utilisé.

### Enveloppe en cosinus surélevé sans clics

Les ondes sinusoïdales commutées brusquement produisent des clics audibles désagréables (« clics de manipulation ») au début et à la fin de chaque point et de chaque trait. CW Master Pro façonne chaque tonalité à l'aide d'une rampe douce d'attaque et de relâchement de 5 ms en **cosinus surélevé** (`cos^2` / demi-fenêtre de Hann), automatiquement limitée aux vitesses WPM élevées afin que chaque tonalité commence et se termine en douceur à amplitude nulle.

### Caractères Morse, prosigns et accents pris en charge

CW Master Pro prend en charge l'intégralité de la table Morse internationale **ITU-R M.1677-1** :

- **Lettres et chiffres :** `A–Z` et `0–9`.
- **18 signes de ponctuation standard :** `. , ? ' ! / ( ) & : ; = + - _ " $ @`.
- **9 prosigns entre chevrons** transmis en séquences ininterrompues sans espacement inter-caractère : `<AR>`, `<SK>`, `<VA>`, `<BT>`, `<KN>`, `<AS>`, `<BK>`, `<SOS>` et `<HH>`.
- **13 caractères CW latins accentués :** `À`, `Å`, `Ä`, `Æ`, `Ç`, `Ć`, `É`, `È`, `Ñ`, `Ö`, `Ø`, `Ü` et `ß`. Les autres lettres latines accentuées sont automatiquement ramenées à leur lettre ASCII de base ; les symboles non pris en charge sont proprement ignorés.

---

## 6. Conditions de bande : bruit QRN, évanouissement QSB et mauvaises conditions

Les véritables bandes HF radioamateurs sont rarement silencieuses. CW Master Pro vous permet d'entraîner votre oreille à la copie en conditions réelles :

- **QRN / Bruit (%) (`0–100%`) :** Mélange un bruit blanc atmosphérique continu et réaliste aux tonalités comme aux silences, à l'aide d'un réservoir aléatoire pré-calibré à pas irréguliers afin que vous n'entendiez jamais d'artefacts de boucle répétitifs. Réglez sur `0%` pour un audio de studio propre.
- **Évanouissement QSB et période QSB (s) (`1–30` s, par défaut `6` s) :** Applique un évanouissement ionosphérique sinusoïdal régulier à l'ensemble de la transmission, faisant varier doucement l'amplitude du signal entre `10%` et `100%` sur la période de cycle configurée.
- **Bascule rapide Mauvaises conditions :** Activez **Mauvaises conditions** pour passer immédiatement à des conditions HF difficiles (**40% QRN** plus **évanouissement QSB activé**). Activez **Mauvaises conditions** une seconde fois pour rétablir des conditions de bande propres (**QRN 0%**, **QSB désactivé**).

---

## 7. Groupes d'entraînement aléatoires paramétrables

Utilisez le générateur de groupes pour créer une infinité d'exercices aléatoires adaptés à votre objectif actuel :

- **Groupes :** Choisissez de `1` à `100` groupes (par défaut `20`).
- **Taille :** Choisissez de `1` à `8` caractères par groupe (par défaut `5`).
- **Alphabet :** Choisissez parmi cinq jeux de caractères :
  - `Letters (A-Z)` — alphabet anglais en majuscules.
  - `Numbers (0-9)` — chiffres uniquement, idéal pour les rapports RST et les numéros de série.
  - `Letters and numbers` — mélange alphanumérique pour l'entraînement aux indicatifs.
  - `Letters, numbers, and punctuation` — `A–Z`, `0–9`, plus `.,?/=+-@`.
  - `Current Koch lesson` — restreint strictement les groupes aux caractères de votre leçon de Koch active (appliqué automatiquement dès que `Training mode` est sur `Koch method`).

Appuyez sur `Ctrl+G` ou activez **Générer des groupes (Ctrl+G)** pour générer un nouvel exercice. NVDA annonce `Generated N groups of M characters.`.

---

## 8. QSO d'entraînement, numéros de série de concours et indicatif de station

CW Master Pro peut générer des échanges radioamateurs réalistes d'un simple bouton :

- **QSO d'entraînement standard :** Laissez **Numéro de série de concours** décoché et activez **QSO d'entraînement**. CW Master Pro génère des échanges réalistes comportant `CQ`, `CQ DX`, des indicatifs DX, des rapports RST (`599`, `589`, `579`, `559`), des prénoms d'opérateurs, des villes QTH, des équipements radio, `73` et des prosigns (`<KN>`, `<BT>`, `<AR>`, `<SK>`). NVDA annonce `Practice QSO generated with <callsign>.`.
- **QSO de concours avec numéros de série séquentiels :** Cochez **Numéro de série de concours** et activez **QSO d'entraînement** pour générer des échanges de concours contenant un numéro de série séquentiel à 3 chiffres complété par des zéros (par exemple `TEST DE W1AW 599 001 001 BK`). Chaque QSO de concours incrémente et enregistre automatiquement le numéro de série suivant (`001`, `002`, `003`, ...), et NVDA annonce `Contest QSO generated with serial NNN.`.
- **Indicatif de station (facultatif) :** Ouvrez **Menu NVDA → Préférences → Paramètres → CW Master Pro** (ou activez **Paramètres...** dans la fenêtre de l'entraîneur) et saisissez votre indicatif dans **Indicatif de station (facultatif) :** (indication : `e.g., W1AW`). Par défaut, ce champ est **vide**, et les QSO d'entraînement utilisent l'indicatif neutre `TEST` jusqu'à ce que vous saisissiez le vôtre.

### Référence du panneau Paramètres de NVDA

Toutes les valeurs par défaut peuvent également être configurées dans **Paramètres de NVDA → CW Master Pro** :

| Paramètre | Par défaut | Plage / Options |
|---|---|---|
| `Station callsign (optional):` | Vide (`""`) | Jusqu'à 16 caractères alphanumériques en majuscules / `/` / `-` |
| `Character WPM:` | `20` | `5` à `60` |
| `Farnsworth WPM:` | `12` | `5` à `60` |
| `Tone pitch (Hz):` | `700` | `300` à `1200` |
| `Volume (%):` | `80` | `0` à `100` |
| `QRN / Noise (%):` | `0` | `0` à `100` |
| `Enable QSB fading` | Décochée | Cochée / Décochée |
| `QSB fading period (seconds):` | `6` | `1` à `30` |
| `Default group count:` | `20` | `1` à `100` |
| `Default group size:` | `5` | `1` à `8` |
| `Default character set:` | `Letters (A-Z)` | 5 jeux de caractères |
| `Next contest serial number:` | `1` | `1` à `99999` |
| `Mask transmitted text in receive mode (blind copy)` | Décochée | Cochée / Décochée |

---

## 9. Exportation de l'audio Morse au format WAV

Vous pouvez enregistrer tout texte saisi, généré ou issu d'un préréglage sous forme de fichier audio standard pour vous entraîner sur un téléphone, un lecteur MP3 ou dans un éditeur audio :

1. Saisissez ou générez votre texte d'entraînement et configurez la vitesse, la tonalité, le volume, le QRN et le QSB à votre convenance.
2. Activez **Exporter en WAV...**, choisissez un nom de fichier de destination et confirmez.
3. NVDA annonce `Exporting WAV file...` pendant que CW Master Pro effectue le rendu dans un fil d'exécution en arrière-plan, puis annonce `WAV file exported successfully.` une fois l'opération terminée.

### Spécifications audio et sécurité

- **Format :** RIFF WAVE standard, `44100 Hz`, mono (1 canal), PCM signé 16 bits (`s16le`).
- **Flux continu et écritures atomiques :** L'audio est écrit bloc par bloc dans un fichier temporaire puis renommé de manière atomique à la fin, de sorte que même les exercices longs consomment très peu de mémoire et que la fermeture de la boîte de dialogue annule proprement l'exportation sans laisser de fichier corrompu.
- **Protection du bureau sécurisé :** L'exportation de fichiers WAV est automatiquement désactivée sur le bureau sécurisé de Windows.

---

## 10. Référence des raccourcis clavier

### Raccourcis globaux NVDA

| Raccourci | Action | Remarques |
|---|---|---|
| `NVDA+Alt+Shift+M` | Ouvrir la fenêtre de l'entraîneur de code Morse CW Master Pro | Vérifié sans conflit dans NVDA `2026.3.3`. Si la fenêtre est déjà ouverte, la met au premier plan et lui donne le focus. |
| *(Non attribué par défaut)* | Ouvrir les paramètres de CW Master Pro | Attribuez le raccourci personnalisé de votre choix dans **Menu NVDA → Préférences → Gestes de commande → CW Master Pro**. |

### Raccourcis de la fenêtre de l'entraîneur

Tous les raccourcis de la fenêtre fonctionnent quel que soit le contrôle ayant actuellement le focus dans **CW Master Pro - Station d'entraînement au code Morse** :

| Raccourci | Action |
|---|---|
| `F5` | Lire / transmettre le texte actuel |
| `F6` | Arrêter immédiatement la lecture audio |
| `F7` | Réduire WPM — diminuer la vitesse des caractères de `2` |
| `F8` | Augmenter WPM — augmenter la vitesse des caractères de `2` |
| `Ctrl+G` | Générer des groupes d'entraînement aléatoires |
| `Ctrl+S` | Enregistrer le texte actuel comme préréglage nommé |
| `F1` | Ouvrir la documentation d'aide (`readme.html`) |
| `Esc` | Arrêter la lecture, enregistrer les paramètres et fermer la fenêtre |

---

## 11. Statistiques et préréglages enregistrés

### Statistiques de session

Activez **Statistiques...** pour ouvrir **CW Master Pro - Statistiques** :

- **Ligne de résumé global :** Affiche `Total sessions`, `Average accuracy`, `Best speed` (WPM) et `Total practice` (secondes) pour l'ensemble des sessions enregistrées (jusqu'à 500 sessions conservées en interne).
- **Sessions récentes (10 dernières) :** Tableau de rapport accessible présentant les 10 sessions les plus récentes (de la plus récente à la plus ancienne) avec les colonnes **Date**, **Mode** (y compris `Koch L<N>` pour les exercices Koch), **WPM** (`Char/Farnsworth`), **Précision** (`correct/total (pct%)`, ou `N/A` pour les sessions d'émission) et **Durée**.
- **Effacer l'historique :** Efface toutes les statistiques enregistrées après une boîte de dialogue de confirmation accessible Oui/Non.

### Préréglages de texte enregistrés

- **Enregistrer un préréglage :** Appuyez sur `Ctrl+S` ou activez **Enregistrer le préréglage (Ctrl+S)**, saisissez un nom descriptif (par exemple `CQ DX Call` ou `My Callsign`) et appuyez sur `Enter`.
- **Charger ou supprimer un préréglage :** Activez **Gérer les préréglages...** pour ouvrir **Gérer les préréglages CW**. Sélectionnez un préréglage dans **Préréglages enregistrés :** et activez **Charger** pour le placer dans l'entraîneur, ou activez **Supprimer** (avec confirmation Oui/Non) pour le retirer définitivement.

---

## 12. Stockage des données et confidentialité

### Emplacement de stockage de vos données

Tous les paramètres et données utilisateur restent dans le répertoire de configuration propre à NVDA (`<configPath>` : `%APPDATA%\nvda\` sur une version installée de NVDA, ou `<NVDA portable folder>\userConfig\` sur une copie portable) :

| Emplacement | Contenu |
|---|---|
| `config.conf["cwmaster"]` | Préférences utilisateur scalaires (enregistrées via `config.configSections` sur NVDA `2026.3+` et `config.conf.spec` sur NVDA `2026.1`–`2026.2`). |
| `<configPath>\cwmaster\config.json` | Sauvegarde/secours JSON atomique de vos préférences scalaires. |
| `<configPath>\cwmaster\koch_progress.json` | Numéro de la leçon de Koch actuelle (`1–40`) et meilleur score de précision par leçon. |
| `<configPath>\cwmaster\stats.json` | Historique des sessions d'entraînement (jusqu'à 500 enregistrements). |
| `<configPath>\cwMaster_presets.json` | Préréglages de texte CW nommés enregistrés. |

### Confidentialité, sécurité et désinstallation

- **100% hors ligne :** CW Master Pro n'effectue aucune requête réseau et n'envoie aucune télémétrie.
- **Sécurité en lecture seule et sur le bureau sécurisé :** Les écritures sur disque respectent `NVDAState.shouldWriteToDisk()`, et l'exportation WAV ainsi que l'aide dans un navigateur externe sont automatiquement désactivées sur le bureau sécurisé de Windows.
- **Données préservées lors de la désinstallation :** La désinstallation de CW Master Pro supprime proprement sa section de configuration et ne supprime **jamais** silencieusement vos préréglages, votre progression Koch ou vos fichiers de statistiques.

---

## 13. Dépannage et FAQ

### J'appuie sur Lire (F5) et je n'entends rien

1. Vérifiez **Volume (%)** dans la fenêtre de l'entraîneur (doit être supérieur à `0`, par défaut `80`).
2. Vérifiez **Tonalité (Hz)** (essayez `700 Hz`, en plein milieu de la plage auditive humaine).
3. Assurez-vous que votre texte contient des caractères Morse valides (`A–Z`, `0–9`, ponctuation prise en charge ou prosigns). Sinon, NVDA annonce `No transmittable Morse characters found.`.
4. Vérifiez le périphérique de sortie audio sélectionné dans NVDA et le Mélangeur de volume Windows — CW Master Pro lit l'audio via le `WavePlayer` de NVDA (`AudioPurpose.SOUNDS`).

### L'audio s'arrête trop tôt, se superpose ou ne démarre pas une seconde fois

CW Master Pro empêche les transmissions simultanées : si l'audio est déjà en cours de lecture et que vous appuyez sur `F5`, NVDA annonce `Playback is already in progress. Press F6 to stop.`. Appuyez d'abord sur `F6` pour annuler immédiatement la lecture, puis appuyez de nouveau sur `F5`.

### Pourquoi le texte dans « Texte à transmettre : » n'est-il pas lu à haute voix ou affiche-t-il « [Hidden in blind copy mode] » ?

Vous avez coché **Masquer le texte (copie à l'aveugle)** alors que vous êtes en mode **Réception (copie à l'écoute)** ou **Méthode de Koch**. Cela masque intentionnellement la réponse afin que vous puissiez copier strictement à l'oreille. Décochez **Masquer le texte (copie à l'aveugle)** ou passez en mode **Émission** dès que vous souhaitez lire ou modifier directement le texte source.

### Comment CW Master Pro fonctionne-t-il avec NVDA 2026.1 à 2026.3.3 ?

CW Master Pro 1.0.0 est conçu spécifiquement pour NVDA 64 bits `2026.1`–`2026.3.3` (Python 3.13+). Il utilise automatiquement `config.configSections` sur NVDA `2026.3+`, bascule proprement sur `config.conf.spec` sur NVDA `2026.1`/`2026.2`, utilise les confirmations modernes `gui.message.MessageDialog` et exploite le raccourci global sans conflit `NVDA+Alt+Shift+M`.

### Pourquoi la vitesse Farnsworth ne change-t-elle pas lorsque je règle Farnsworth WPM plus haut que Char WPM ?

Par définition, l'espacement Farnsworth ne ralentit les intervalles entre les caractères et entre les mots que lorsque `Farnsworth WPM` est **inférieur** à `Char WPM`. Si `Farnsworth WPM` est supérieur ou égal à `Char WPM`, le cadencement PARIS standard à `Char WPM` est utilisé.

### Pourquoi ne puis-je pas exporter de fichiers WAV ou ouvrir l'Aide sur l'écran de verrouillage / l'invite UAC ?

Par mesure de sécurité, NVDA restreint les boîtes de dialogue de fichiers externes et l'ouverture de navigateurs sur le bureau sécurisé de Windows. Revenez à votre session de bureau normale pour exporter des fichiers WAV ou consulter l'aide dans votre navigateur.

---

## 14. Licence et crédits

- **Auteur :** Melhym Quemel (`mpquemel@gmail.com`)
- **Version :** 1.0.0
- **Page du projet :** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)
- **Normes et méthodes mises en œuvre :** Code Morse international ITU-R M.1677-1, cadencement Farnsworth officiel de l'ARRL (W1NJM) et séquence classique de caractères de Koch en 40 leçons G4FON / LCWO.
- **Licence :** CW Master Pro est un logiciel libre distribué sous la **GNU General Public License version 2 (GPL v2)**. Consultez le fichier `LICENSE` fourni avec l'extension ou visitez [https://www.gnu.org/licenses/gpl-2.0.html](https://www.gnu.org/licenses/gpl-2.0.html).
