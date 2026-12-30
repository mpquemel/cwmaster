# CW Master Pro — Dostępny trener kodu Morse'a dla krótkofalowców

- **Autor:** Melhym Quemel (`mpquemel@gmail.com`)
- **Wersja:** 1.0.0
- **Zgodność:** NVDA 2026.1 do 2026.3.3 (64-bit, Windows, Python 3.13+)
- **Licencja:** GNU General Public License v2 (GPL v2)
- **Strona projektu:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)

---

## Spis treści

- [1. Czym jest CW Master Pro i dla kogo jest przeznaczony](#1-czym-jest-cw-master-pro-i-dla-kogo-jest-przeznaczony)
- [2. Szybki start](#2-szybki-start)
- [3. Okno stacji treningowej](#3-okno-stacji-treningowej)
- [4. Tryby treningu: Nadawanie, Odbiór i Metoda Kocha](#4-tryby-treningu-nadawanie-odbiór-i-metoda-kocha)
- [5. Standard czasowy PARIS, metoda ARRL Farnsworth i dźwięk podniesionego cosinusa](#5-standard-czasowy-paris-metoda-arrl-farnsworth-i-dźwięk-podniesionego-cosinusa)
- [6. Warunki na paśmie: szum QRN, zaniki QSB i Trudne warunki](#6-warunki-na-paśmie-szum-qrn-zaniki-qsb-i-trudne-warunki)
- [7. Parametryzowalne losowe grupy ćwiczebne](#7-parametryzowalne-losowe-grupy-ćwiczebne)
- [8. Ćwiczebne QSO, numery w zawodach i znak wywoławczy stacji](#8-ćwiczebne-qso-numery-w-zawodach-i-znak-wywoławczy-stacji)
- [9. Eksport dźwięku Morse'a do pliku WAV](#9-eksport-dźwięku-morsea-do-pliku-wav)
- [10. Skróty klawiszowe](#10-skróty-klawiszowe)
- [11. Statystyki i zapisane zestawy](#11-statystyki-i-zapisane-zestawy)
- [12. Przechowywanie danych i prywatność](#12-przechowywanie-danych-i-prywatność)
- [13. Rozwiązywanie problemów i najczęstsze pytania (FAQ)](#13-rozwiązywanie-problemów-i-najczęstsze-pytania-faq)
- [14. Licencja i autorzy](#14-licencja-i-autorzy)

---

## 1. Czym jest CW Master Pro i dla kogo jest przeznaczony

CW Master Pro to dostępny trener kodu Morse'a (CW) oraz syntezator dźwięku PCM napisany w czystym Pythonie, zaprojektowany specjalnie dla czytnika ekranu NVDA. Każdy etap pracy — od odsłuchu czystego kodu Morse'a z obwiednią podniesionego cosinusa, przez odbiór ze słuchu w ciemno z oceną dokładności znak po znaku, po realizację wszystkich 40 lekcji metody Kocha, ćwiczenie realistycznych łączności krótkofalarskich QSO i eksport nagrań treningowych do plików WAV — został opracowany z myślą o płynnej obsłudze klawiaturą, mową oraz linijką brajlowską.

CW Master Pro jest przeznaczony dla:

- **Niewidomych i słabowidzących krótkofalowców**, którzy uczą się telegrafii CW od podstaw, zwiększają prędkość odbioru w pamięci lub przygotowują się do zawodów w warunkach realistycznego szumu pasm KF (QRN) oraz zaników jonosferycznych (QSB).
- **Widzących i niewidomych pasjonatów kodu Morse'a**, którzy szukają lekkiej stacji CW bez zewnętrznych zależności bezpośrednio w NVDA, z matematycznie dokładnym standardem czasowym PARIS oraz oficjalnymi odstępami ARRL Farnsworth.
- **Instruktorów i prowadzących szkolenia w klubach krótkofalarskich**, którzy chcą generować własne teksty ćwiczebne, losowe grupy znaków oraz pliki WAV 44100 Hz do odsłuchu offline.

### Wymagania systemowe

- **Czytnik ekranu:** NVDA `2026.1` do `2026.3.3` (64-bit, Python 3.13+).
- **System operacyjny:** Microsoft Windows (64-bit, zgodny z Twoją instalacją NVDA).
- **Brak zewnętrznych zależności:** Koder Morse'a, syntezator dźwięku PCM, menedżer sesji oraz eksporter WAV zostały napisane w 100% przy użyciu standardowej biblioteki Pythona. Nie jest wymagany dostęp do internetu ani instalacja dodatkowych pakietów.

### Instalacja

#### Instalacja ze Sklepu z dodatkami NVDA

1. Otwórz menu NVDA, naciskając `NVDA+N`.
2. Przejdź do sekcji **Narzędzia**, a następnie wybierz **Sklep z dodatkami...**.
3. Przełącz się na kartę **Dostępne dodatki**, wyszukaj `cwMaster` lub `CW Master Pro` i wybierz **CW Master Pro**.
4. Aktywuj przycisk **Zainstaluj**, poczekaj na zakończenie pobierania i uruchom ponownie NVDA po wyświetleniu monitu.

#### Instalacja z pliku `.nvda-addon`

1. Pobierz plik `cwMaster-1.0.0.nvda-addon` do wybranego folderu.
2. Otwórz plik bezpośrednio w Eksploratorze plików, naciskając `Enter`, **lub** otwórz **Menu NVDA → Narzędzia → Sklep z dodatkami...**, aktywuj **Zainstaluj ze źródła zewnętrznego...** i wskaż plik `cwMaster-1.0.0.nvda-addon`.
3. Potwierdź instalację przyciskiem **Tak**, a następnie uruchom ponownie NVDA, aby załadować dodatek, pozycję w menu Narzędzia, panel ustawień oraz skrót klawiszowy.

---

## 2. Szybki start

Wykonaj poniższe kroki, aby usłyszeć swoją pierwszą transmisję kodem Morse'a w mniej niż minutę:

1. Naciśnij `NVDA+Alt+Shift+M` z dowolnego miejsca w systemie Windows **lub** otwórz **Menu NVDA (`NVDA+N`) → Narzędzia → CW Master Pro...**.
2. Otworzy się okno **CW Master Pro - Stacja treningowa kodu Morse'a**, a fokus klawiatury znajdzie się bezpośrednio w polu **Tekst do nadania:**.
3. Wpisz przykładowy tekst ćwiczebny, na przykład `CQ CQ DE W1AW K`, lub naciśnij `Ctrl+G`, aby natychmiast wygenerować losowe grupy ćwiczebne.
4. Naciśnij `F5` (lub aktywuj przycisk **Odtwórz (F5)**), aby zsyntetyzować i odsłuchać dźwięk Morse'a. NVDA oznajmi `Nadawanie (X.X sekundy).` i rozpocznie odtwarzanie.
5. W dowolnym momencie naciśnij `F6` (lub aktywuj przycisk **Zatrzymaj (F6)**), aby natychmiast przerwać odtwarzanie.
6. Naciśnij `F7`, aby zmniejszyć prędkość o 2 WPM, lub `F8`, aby zwiększyć ją o 2 WPM, a po zakończeniu naciśnij `Esc` (lub aktywuj przycisk **Zamknij**) — Twoje preferencje zostaną zapisane automatycznie.

---

## 3. Okno stacji treningowej

Po otwarciu okna dialogowego **CW Master Pro - Stacja treningowa kodu Morse'a** fokus trafia do pola **Tekst do nadania:**. Po wszystkich elementach sterujących możesz poruszać się za pomocą `Tab` i `Shift+Tab` albo przeskakiwać bezpośrednio przy użyciu standardowych skrótów klawiszowych z klawiszem `Alt`.

### Elementy sterujące według sekcji

| Element sterujący | Zakres / Opcje | Przeznaczenie |
|---|---|---|
| `Tryb treningu:` | `Nadawanie`, `Odbiór (odbiór ze słuchu)`, `Metoda Kocha` | Wybiera aktywny tryb pracy. Przełączenie na `Metoda Kocha` automatycznie ustawia alfabet na `Bieżąca lekcja Kocha`. |
| `Ukryj tekst (odbiór w ciemno)` | Pole wyboru (domyślnie odznaczone) | Ukrywa nadawany tekst w polu `Tekst do nadania:` (wyświetlając `[Ukryto w trybie odbioru w ciemno]` i blokując edycję) w trybach `Odbiór` oraz `Metoda Kocha`, aby mowa i brajl nie zdradzały odpowiedzi. |
| `Tekst do nadania:` | Wielowierszowe pole tekstowe | Tekst źródłowy do syntezy lub ukryty tekst zastępczy podczas odbioru w ciemno. Otrzymuje początkowy fokus przy otwarciu okna. |
| `Twój odebrany tekst (Odbiór / Koch):` | Wielowierszowe pole tekstowe | Miejsce, w którym wpisujesz znaki odebrane ze słuchu podczas ćwiczeń Odbioru i Metody Kocha. |
| `Sprawdź odpowiedź` | Przycisk | Porównuje wpisany tekst z tekstem nadanym, oznajmia wynik dokładności, aktualizuje najlepszy wynik w metodzie Kocha i zapisuje sesję w statystykach. |
| `Rozpocznij lekcję` | Przycisk | Przełącza na tryb Metody Kocha, generuje grupy dla bieżącej lekcji Kocha, przenosi fokus do pola odebranego tekstu, oznajmia znaki lekcji i automatycznie rozpoczyna odtwarzanie. |
| `Następna lekcja` | Przycisk | Przechodzi do kolejnej lekcji Kocha (aż do lekcji 40), zapisuje postęp i oznajmia jej znaki. |
| `Poprzednia lekcja` | Przycisk | Cofa się do poprzedniej lekcji Kocha (aż do lekcji 1), zapisuje postęp i oznajmia jej znaki. |
| Etykieta stanu lekcji Kocha | Tekst tylko do odczytu | Wyświetla `Lekcja N/40: <znaki> (Najlepszy wynik: X%)` dla aktywnej lekcji Kocha. |
| `Grupy:` | Od `1` do `100` (domyślnie `20`) | Liczba losowych grup ćwiczebnych generowanych przez **Generuj grupy (Ctrl+G)** lub **Rozpocznij lekcję**. |
| `Rozmiar:` | Od `1` do `8` (domyślnie `5`) | Liczba znaków w każdej wygenerowanej grupie. |
| `Alfabet:` | 5 zbiorów znaków (domyślnie `Litery (A-Z)`) | Określa zbiór znaków używany przez **Generuj grupy (Ctrl+G)**. |
| `Generuj grupy (Ctrl+G)` | Przycisk | Generuje losowe grupy ćwiczebne zgodnie z wybraną liczbą, rozmiarem i alfabetem oraz czyści pole odebranego tekstu. |
| `Ćwicz QSO` | Przycisk | Generuje realistyczną łączność krótkofalarską CW QSO — lub wymianę zawodową, jeśli zaznaczono `Numer w zawodach`. |
| `Numer w zawodach` | Pole wyboru (domyślnie odznaczone) | Gdy zaznaczone, przycisk **Ćwicz QSO** generuje wymiany zawodowe z 3-cyfrowym kolejnym numerem (`599 001`, `599 002`, ...). |
| `Zapisz zestaw (Ctrl+S)` | Przycisk | Pyta o nazwę i zapisuje bieżący tekst jako zestaw wielokrotnego użytku. |
| `Zarządzaj zestawami...` | Przycisk | Otwiera okno **Zarządzaj zestawami CW**, aby wczytać lub usunąć zapisane zestawy. |
| `WPM znaków:` | Od `5` do `60` (domyślnie `20`) | Prędkość znaków w słowach na minutę (określa czas trwania pojedynczych kropek i kresek). |
| `Farnsworth WPM:` | Od `5` do `60` (domyślnie `12`) | Efektywna ogólna prędkość słów z odstępami ARRL Farnsworth, gdy wartość jest niższa niż `WPM znaków:`. |
| `Ton (Hz):` | Od `300` do `1200` (domyślnie `700`) | Częstotliwość tonu audio CW w hercach. |
| `Głośność (%):` | Od `0` do `100` (domyślnie `80`) | Procentowa amplituda wyjściowa syntetyzowanego dźwięku CW. |
| `QRN / Szum (%):` | Od `0` do `100` (domyślnie `0`) | Poziom białego szumu atmosferycznego w tle. |
| `Zaniki QSB` | Pole wyboru (domyślnie odznaczone) | Włącza ciągłe sinusoidalne zaniki jonosferyczne sygnału. |
| `Okres QSB (s):` | Od `1` do `30` (domyślnie `6`) | Czas trwania pełnego cyklu zaników QSB w sekundach. |
| `Trudne warunki` | Przycisk | Przełącznik jednym kliknięciem między symulowanymi trudnymi warunkami na pasmach KF (`QRN 40%` + włączone `Zaniki QSB`) a czystymi warunkami (`QRN 0%`, `Zaniki QSB` wyłączone). |
| `WPM w dół (F7)` | Przycisk | Zmniejsza `WPM znaków:` o `2` (minimum `5`) i oznajmia nową prędkość. |
| `WPM w górę (F8)` | Przycisk | Zwiększa `WPM znaków:` o `2` (maksimum `60`) i oznajmia nową prędkość. |
| `Odtwórz (F5)` | Przycisk | Syntetyzuje i odtwarza tekst z pola `Tekst do nadania:` za pomocą `WavePlayer` NVDA. |
| `Zatrzymaj (F6)` | Przycisk | Natychmiast anuluje trwającą syntezę i zatrzymuje odtwarzanie. |
| `Eksportuj WAV...` | Przycisk | Strumieniowo zapisuje zsyntetyzowany dźwięk Morse'a do 16-bitowego pliku mono 44100 Hz `.wav`. |
| `Statystyki...` | Przycisk | Otwiera okno **CW Master Pro - Statystyki** z łącznym podsumowaniem i 10 ostatnimi sesjami. |
| `Ustawienia...` | Przycisk | Zapisuje bieżące ustawienia i otwiera **Ustawienia NVDA → CW Master Pro**. |
| `Pomoc (F1)` | Przycisk | Otwiera ten podręcznik (`readme.html`) w domyślnej przeglądarce internetowej. |
| `Zamknij` | Przycisk | Zatrzymuje odtwarzanie, zapisuje wszystkie preferencje i zamyka okno. |

---

## 4. Tryby treningu: Nadawanie, Odbiór i Metoda Kocha

CW Master Pro oferuje trzy uporządkowane tryby treningu wybierane w polu **Tryb treningu:**.

### Tryb Nadawania

Użyj trybu **Nadawanie**, aby odsłuchać dowolny wpisany tekst, tekst wczytany z zestawu lub wygenerowany za pomocą **Generuj grupy (Ctrl+G)** albo **Ćwicz QSO**. W trybie Nadawania pole **Tekst do nadania:** jest zawsze widoczne i edytowalne. Gdy odtwarzanie zakończy się normalnie, czas trwania sesji oraz prędkość są zapisywane w **Statystyki...**.

### Tryb Odbioru (odbiór ze słuchu)

Użyj trybu **Odbiór (odbiór ze słuchu)**, aby sprawdzić swój słuch i zmierzyć dokładność odbioru:

1. Wybierz `Odbiór (odbiór ze słuchu)` w polu **Tryb treningu:**.
2. Opcjonalnie zaznacz **Ukryj tekst (odbiór w ciemno)**, aby nadawany tekst został zastąpiony komunikatem `[Ukryto w trybie odbioru w ciemno]` w polu źródłowym i nie mógł zostać przypadkowo odczytany mową ani brajlem przez NVDA.
3. Wygeneruj grupy ćwiczebne (`Ctrl+G`), wygeneruj **Ćwicz QSO** lub wczytaj zapisany zestaw. Gdy odbiór w ciemno jest aktywny, fokus automatycznie przechodzi do pola **Twój odebrany tekst (Odbiór / Koch):**.
4. Naciśnij `F5`, aby rozpocząć odtwarzanie. Tryb Odbioru dodaje krótką ciszę początkową 350 ms, dzięki czemu komunikat głosowy NVDA nie nakłada się na pierwszy znak Morse'a.
5. Wpisz usłyszane znaki w polu **Twój odebrany tekst (Odbiór / Koch):** (wielkość liter i spacje nie wpływają na ocenę).
6. Aktywuj przycisk **Sprawdź odpowiedź**. CW Master Pro dopasowuje Twój tekst do nadanego przy użyciu wyrównywania sekwencji (dzięki czemu pominięcie pojedynczej litery nie przekreśla wszystkich kolejnych, natomiast dopisanie nadmiarowych znaków jest prawidłowo uwzględniane w ocenie) i oznajmia: `Poprawnie odebrano X z Y znaków, Z procent.`. Wynik zostaje zapisany w **Statystyki...**.

### Metoda Kocha (40 progresywnych lekcji)

**Metoda Kocha** uczy kodu Morse'a przy docelowej prędkości znaków (zwykle `20 WPM`) od pierwszego dnia, dzięki czemu rozpoznajesz rytm poszczególnych znaków ze słuchu, zamiast liczyć kropki i kreski.

- **40 progresywnych lekcji (sekwencja G4FON / LCWO):** Lekcja 1 zaczyna się od 2 znaków (`K M`). Każda kolejna lekcja dodaje 1 nowy znak, aż Lekcja 40 obejmuje wszystkie 41 znaków:

```
Lekcja 1:  K M
Kolejność: K M R S U A P T L O W I . N J E F 0 Y ,
           V G 5 / Q 9 Z H 3 8 B ? 4 2 7 C 1 D 6 X =
```

- **Rozpoczynanie lekcji:** Aktywuj przycisk **Rozpocznij lekcję**. CW Master Pro zatrzymuje ewentualne odtwarzanie, przełącza się na `Metoda Kocha` oraz `Bieżąca lekcja Kocha`, generuje grupy z bieżącymi wartościami **Grupy:** i **Rozmiar:**, czyści i ustawia fokus na polu **Twój odebrany tekst (Odbiór / Koch):**, oznajmia `Lekcja N: <znaki>` i automatycznie rozpoczyna odtwarzanie po 350 ms ciszy początkowej.
- **Kryterium 90% do przejścia dalej:** Po wpisaniu odebranego tekstu aktywuj przycisk **Sprawdź odpowiedź**. Jeśli Twoja dokładność wynosi **90% lub więcej**, NVDA oznajmia `Lekcja N zaliczona! Możesz przejść do lekcji N+1.` (lub `Ostatnia lekcja 40 opanowana!` na lekcji 40). Poniżej 90% NVDA zachęca komunikatem `Osiągnij 90 procent, aby przejść dalej.`.
- **Ręczne przełączanie lekcji:** Przejście do kolejnej lekcji nigdy nie odbywa się wbrew Twojej woli. Użyj przycisków **Następna lekcja** i **Poprzednia lekcja**, kiedy uznasz, że chcesz pójść dalej lub powtórzyć wcześniejszą lekcję. Bieżąca lekcja oraz najlepsza dokładność dla każdej lekcji są automatycznie zapisywane w pliku `koch_progress.json`.

---

## 5. Standard czasowy PARIS, metoda ARRL Farnsworth i dźwięk podniesionego cosinusa

### Dokładny standard czasowy PARIS

CW Master Pro realizuje międzynarodowy standard czasowy **PARIS**, w którym wzorcowe słowo `PARIS ` odpowiada dokładnie **50 jednostkom kropki** (31 jednostek tonów i przerw wewnątrzznakowych oraz 19 jednostek odstępów międzyznakowych i międzysłownych):

- **Kropka (dit):** `1200 / WPM znaków` milisekund (na przykład `60 ms` przy `20 WPM`).
- **Kreska (dah):** `3` jednostki kropki (`180 ms` przy `20 WPM`).
- **Odstęp wewnątrz znaku** (między kropkami i kreskami tego samego znaku): `1` jednostka kropki.
- **Odstęp między znakami** (między znakami tego samego słowa): `3` jednostki kropki.
- **Odstęp między słowami:** `7` jednostek kropki.

### Oficjalna metoda ARRL Farnsworth (W1NJM)

Gdy **Farnsworth WPM** jest ustawiony poniżej wartości **WPM znaków**, każda litera nadal nadawana jest w wyraźnym rytmie **WPM znaków**, natomiast ciche przerwy między znakami oraz między słowami są proporcjonalnie wydłużane, aby ogólne tempo słów było dokładnie równe **Farnsworth WPM**:

- **Budżet dodatkowych przerw na słowo PARIS:** `Ta = (60000 / Farnsworth WPM) - (37200 / WPM znaków)` milisekund.
- **Wydłużony odstęp między znakami:** `3 * Ta / 19` ms.
- **Wydłużony odstęp między słowami:** `7 * Ta / 19` ms.

**Przykład obliczeniowy (`20/10` WPM):** Przy `WPM znaków = 20` i `Farnsworth WPM = 10` każda kropka trwa `60 ms` (rytm znaków 20 WPM), `Ta = 6000 - 1860 = 4140 ms`, odstępy między znakami wydłużają się do `653.7 ms`, a odstępy między słowami do `1525.3 ms` — dając dokładnie **10 WPM** prędkości efektywnej. Gdy `Farnsworth WPM` jest równe lub większe od `WPM znaków`, używane są standardowe odstępy PARIS dla `WPM znaków`.

### Obwiednia podniesionego cosinusa bez klików

Gwałtownie załączane fale sinusoidalne powodują ostre, słyszalne trzaski („kliki kluczowania”) na początku i końcu każdej kropki oraz kreski. CW Master Pro kształtuje każdy ton płynną obwiednią **podniesionego cosinusa** (`cos^2` / połówkowe okno Hanna) o czasie narastania i opadania 5 ms, automatycznie przycinanym przy wysokich prędkościach WPM, dzięki czemu każdy ton zaczyna się i kończy łagodnie na zerowej amplitudzie.

### Obsługiwane znaki Morse'a, znaki służbowe i znaki diakrytyczne

CW Master Pro implementuje pełną międzynarodową tablicę Morse'a **ITU-R M.1677-1**:

- **Litery i cyfry:** `A–Z` oraz `0–9`.
- **18 standardowych znaków interpunkcyjnych:** `. , ? ' ! / ( ) & : ; = + - _ " $ @`.
- **9 znaków służbowych (prosigns) w nawiasach ostrych**, nadawanych ciągle bez odstępów międzyznakowych: `<AR>`, `<SK>`, `<VA>`, `<BT>`, `<KN>`, `<AS>`, `<BK>`, `<SOS>` oraz `<HH>`.
- **13 łacińskich znaków CW ze znakami diakrytycznymi:** `À`, `Å`, `Ä`, `Æ`, `Ç`, `Ć`, `É`, `È`, `Ñ`, `Ö`, `Ø`, `Ü` oraz `ß`. Pozostałe litery łacińskie z akcentami (w tym polskie jak `Ą`, `Ę`, `Ł`, `Ń`, `Ó`, `Ś`, `Ź`, `Ż`) są automatycznie sprowadzane do bazowych liter ASCII, a nieobsługiwane symbole są czysto pomijane.

---

## 6. Warunki na paśmie: szum QRN, zaniki QSB i Trudne warunki

Prawdziwe krótkofalarskie pasma KF rzadko bywają ciche. CW Master Pro pozwala ćwiczyć odbiór w realistycznych warunkach eteru:

- **QRN / Szum (%) (`0–100%`):** Domieszkowuje realistyczny, ciągły biały szum atmosferyczny zarówno w tonach, jak i w przerwach, korzystając ze skalowanej puli losowej o nieregularnym kroku, dzięki czemu nigdy nie słychać powtarzającej się pętli. Ustaw `0%`, aby uzyskać czysty dźwięk studyjny.
- **Zaniki QSB i Okres QSB (s) (`1–30` s, domyślnie `6` s):** Nakłada płynne sinusoidalne zaniki jonosferyczne na całą transmisję, łagodnie zmieniając amplitudę sygnału między `10%` a `100%` w zadanym okresie cyklu.
- **Szybki przełącznik Trudne warunki:** Aktywuj przycisk **Trudne warunki**, aby natychmiast przejść do wymagających warunków na paśmie KF (**QRN 40%** oraz włączone **Zaniki QSB**). Ponowna aktywacja **Trudne warunki** przywraca czyste warunki na paśmie (**QRN 0%**, **Zaniki QSB** wyłączone).

---

## 7. Parametryzowalne losowe grupy ćwiczebne

Generator grup pozwala tworzyć nieograniczoną liczbę losowych ćwiczeń dopasowanych do aktualnego celu:

- **Grupy:** Wybierz od `1` do `100` grup (domyślnie `20`).
- **Rozmiar:** Wybierz od `1` do `8` znaków w grupie (domyślnie `5`).
- **Alfabet:** Wybierz spośród pięciu zbiorów znaków:
  - `Litery (A-Z)` — wielkie litery alfabetu łacińskiego.
  - `Cyfry (0-9)` — wyłącznie cyfry, idealne do raportów RST i numerów w zawodach.
  - `Litery i cyfry` — mieszanka alfanumeryczna do ćwiczenia znaków wywoławczych.
  - `Litery, cyfry i znaki interpunkcyjne` — `A–Z`, `0–9` oraz `.,?/=+-@`.
  - `Bieżąca lekcja Kocha` — ogranicza grupy wyłącznie do znaków z aktywnej lekcji Kocha (wymuszane automatycznie, gdy `Tryb treningu:` to `Metoda Kocha`).

Naciśnij `Ctrl+G` lub aktywuj przycisk **Generuj grupy (Ctrl+G)**, aby utworzyć nowe ćwiczenie. NVDA oznajmi `Wygenerowano grupy: N po M znaków.`.

---

## 8. Ćwiczebne QSO, numery w zawodach i znak wywoławczy stacji

CW Master Pro potrafi wygenerować realistyczne krótkofalarskie łączności eterowe jednym przyciskiem:

- **Standardowe ćwiczebne QSO:** Pozostaw pole **Numer w zawodach** odznaczone i aktywuj **Ćwicz QSO**. CW Master Pro wygeneruje realistyczną łączność zawierającą `CQ`, `CQ DX`, znaki DX, raporty RST (`599`, `589`, `579`, `559`), imiona operatorów, miasta QTH, radiostacje, `73` oraz znaki służbowe (`<KN>`, `<BT>`, `<AR>`, `<SK>`). NVDA oznajmi `Wygenerowano ćwiczebne QSO ze znakiem <znak>.`.
- **QSO zawodowe z kolejną numeracją:** Zaznacz **Numer w zawodach** i aktywuj **Ćwicz QSO**, aby wygenerować wymianę zawodową zawierającą 3-cyfrowy numer kolejny z zerami wiodącymi (na przykład `TEST DE W1AW 599 001 001 BK`). Każde QSO zawodowe automatycznie zwiększa i zapisuje następny numer (`001`, `002`, `003`, ...), a NVDA oznajmia `Wygenerowano QSO zawodowe z numerem NNN.`.
- **Znak wywoławczy stacji (opcjonalnie):** Otwórz **Menu NVDA → Preferencje → Ustawienia → CW Master Pro** (lub aktywuj **Ustawienia...** w oknie trenera) i wpisz swój znak wywoławczy w polu **Znak wywoławczy stacji (opcjonalnie):** (podpowiedź: `np. W1AW`). Domyślnie pole jest **puste**, a ćwiczebne QSO używają neutralnego znaku zastępczego `TEST`, dopóki nie wpiszesz własnego znaku.

### Panel ustawień NVDA — przegląd opcji

Wszystkie wartości domyślne można również skonfigurować w **Ustawienia NVDA → CW Master Pro**:

| Ustawienie | Wartość domyślna | Zakres / Opcje |
|---|---|---|
| `Znak wywoławczy stacji (opcjonalnie):` | Puste (`""`) | Do 16 wielkich znaków alfanumerycznych oraz `/` i `-` |
| `Prędkość znaków (WPM):` | `20` | Od `5` do `60` |
| `Farnsworth WPM:` | `12` | Od `5` do `60` |
| `Wysokość tonu (Hz):` | `700` | Od `300` do `1200` |
| `Głośność (%):` | `80` | Od `0` do `100` |
| `QRN / Szum (%):` | `0` | Od `0` do `100` |
| `Włącz zaniki QSB` | Odznaczone | Zaznaczone / Odznaczone |
| `Okres zaników QSB (sekundy):` | `6` | Od `1` do `30` |
| `Domyślna liczba grup:` | `20` | Od `1` do `100` |
| `Domyślny rozmiar grupy:` | `5` | Od `1` do `8` |
| `Domyślny zbiór znaków:` | `Litery (A-Z)` | 5 zbiorów znaków |
| `Następny numer kolejny w zawodach:` | `1` | Od `1` do `99999` |
| `Ukryj nadawany tekst w trybie odbioru (odbiór w ciemno)` | Odznaczone | Zaznaczone / Odznaczone |

---

## 9. Eksport dźwięku Morse'a do pliku WAV

Dowolny wpisany, wygenerowany lub wczytany z zestawu tekst możesz zapisać jako standardowy plik audio do odsłuchu na telefonie, odtwarzaczu MP3 lub w edytorze dźwięku:

1. Wpisz lub wygeneruj tekst ćwiczebny oraz ustaw prędkość, ton, głośność, QRN i QSB według potrzeb.
2. Aktywuj przycisk **Eksportuj WAV...**, wybierz docelową nazwę pliku i potwierdź.
3. NVDA oznajmi `Eksportowanie pliku WAV...`, podczas gdy CW Master Pro renderuje dźwięk w wątku w tle, a po zakończeniu oznajmi `Plik WAV został pomyślnie wyeksportowany.`.

### Specyfikacja dźwięku i bezpieczeństwo

- **Format:** Standardowy RIFF WAVE, `44100 Hz`, mono (1 kanał), 16-bitowy PCM ze znakiem (`s16le`).
- **Strumieniowanie i zapis atomowy:** Dźwięk jest zapisywany porcjami do pliku tymczasowego, a po zakończeniu atomowo zmieniany na nazwę docelową, dzięki czemu nawet długie ćwiczenia zużywają minimalną ilość pamięci, a zamknięcie okna czysto anuluje eksport bez pozostawiania uszkodzonego pliku.
- **Ochrona bezpiecznego pulpitu:** Eksport plików WAV jest automatycznie wyłączany na bezpiecznym pulpicie systemu Windows.

---

## 10. Skróty klawiszowe

### Globalne skróty NVDA

| Skrót | Działanie | Uwagi |
|---|---|---|
| `NVDA+Alt+Shift+M` | Otwórz okno trenera kodu Morse'a CW Master Pro | Zweryfikowany pod kątem braku konfliktów w NVDA `2026.3.3`. Jeśli okno jest już otwarte, przenosi je na wierzch i ustawia w nim fokus. |
| *(Brak domyślnego skrótu)* | Otwórz ustawienia CW Master Pro | Dowolny własny skrót można przypisać w **Menu NVDA → Preferencje → Zdarzenia wejścia → CW Master Pro**. |

### Skróty okna trenera

Wszystkie skróty okna działają niezależnie od tego, który element w oknie **CW Master Pro - Stacja treningowa kodu Morse'a** ma obecnie fokus:

| Skrót | Działanie |
|---|---|
| `F5` | Odtwórz / nadaj bieżący tekst |
| `F6` | Natychmiast zatrzymaj odtwarzanie dźwięku |
| `F7` | WPM w dół — zmniejsz prędkość znaków WPM o `2` |
| `F8` | WPM w górę — zwiększ prędkość znaków WPM o `2` |
| `Ctrl+G` | Generuj losowe grupy ćwiczebne |
| `Ctrl+S` | Zapisz bieżący tekst jako nazwany zestaw |
| `F1` | Otwórz dokumentację pomocy (`readme.html`) |
| `Esc` | Zatrzymaj odtwarzanie, zapisz ustawienia i zamknij okno |

---

## 11. Statystyki i zapisane zestawy

### Statystyki sesji

Aktywuj przycisk **Statystyki...**, aby otworzyć okno **CW Master Pro - Statystyki**:

- **Wiersz podsumowania zbiorczego:** Wyświetla `Łącznie sesji`, `Średnia dokładność`, `Najlepsza prędkość` (WPM) oraz `Łączny czas ćwiczeń` (sekundy) dla wszystkich zapisanych sesji (wewnętrznie przechowywanych jest do 500 sesji).
- **Ostatnie sesje (ostatnie 10):** Dostępna tabela z 10 najnowszymi sesjami (od najnowszej) z kolumnami **Data**, **Tryb** (w tym `Koch L<N>` dla ćwiczeń metodą Kocha), **WPM** (`Znaki/Farnsworth`), **Dokładność** (`poprawne/łącznie (proc.%)` lub `Nd.` dla sesji Nadawania) oraz **Czas trwania**.
- **Wyczyść historię:** Usuwa wszystkie zapisane statystyki po wyświetleniu dostępnego okna potwierdzenia Tak/Nie.

### Zapisane zestawy tekstowe

- **Zapisywanie zestawu:** Naciśnij `Ctrl+S` lub aktywuj **Zapisz zestaw (Ctrl+S)**, wpisz opisową nazwę (na przykład `Wywołanie CQ DX` lub `Mój znak`) i naciśnij `Enter`.
- **Wczytywanie lub usuwanie zestawu:** Aktywuj **Zarządzaj zestawami...**, aby otworzyć okno **Zarządzaj zestawami CW**. Wybierz zestaw na liście **Zapisane zestawy:** i aktywuj **Wczytaj**, aby wstawić go do trenera, lub aktywuj **Usuń** (z potwierdzeniem Tak/Nie), aby trwale go usunąć.

---

## 12. Przechowywanie danych i prywatność

### Gdzie przechowywane są Twoje dane

Wszystkie ustawienia i dane użytkownika pozostają w katalogu konfiguracji NVDA (`<configPath>`: `%APPDATA%\nvda\` dla NVDA zainstalowanego w systemie lub `<folder przenośnego NVDA>\userConfig\` dla kopii przenośnych):

| Lokalizacja | Zawartość |
|---|---|
| `config.conf["cwmaster"]` | Skalarne preferencje użytkownika (rejestrowane przez `config.configSections` w NVDA `2026.3+` oraz `config.conf.spec` w NVDA `2026.1`–`2026.2`). |
| `<configPath>\cwmaster\config.json` | Atomowa kopia zapasowa / zapasowy plik JSON z preferencjami skalarnymi. |
| `<configPath>\cwmaster\koch_progress.json` | Numer bieżącej lekcji Kocha (`1–40`) oraz najlepszy wynik dokładności dla każdej lekcji. |
| `<configPath>\cwmaster\stats.json` | Historia sesji treningowych (do 500 wpisów). |
| `<configPath>\cwMaster_presets.json` | Zapisane nazwane zestawy tekstowe CW. |

### Prywatność, bezpieczeństwo i odinstalowywanie

- **100% offline:** CW Master Pro nie wykonuje żadnych zapytań sieciowych i nie wysyła żadnej telemetrii.
- **Tryb tylko do odczytu i bezpieczny pulpit:** Zapisy na dysku respektują `NVDAState.shouldWriteToDisk()`, a eksport WAV i otwieranie pomocy w zewnętrznej przeglądarce są automatycznie wyłączane na bezpiecznym pulpicie systemu Windows.
- **Zachowanie danych przy odinstalowaniu:** Odinstalowanie CW Master Pro czysto wyrejestrowuje sekcję konfiguracji i **nigdy** nie usuwa po cichu Twoich zestawów, postępów metody Kocha ani plików statystyk.

---

## 13. Rozwiązywanie problemów i najczęstsze pytania (FAQ)

### Naciskam Odtwórz (F5) i nic nie słychać

1. Sprawdź **Głośność (%)** w oknie trenera (musi być większa od `0`, domyślnie `80`).
2. Sprawdź **Ton (Hz)** (wypróbuj `700 Hz`, dokładnie pośrodku zakresu słuchu człowieka).
3. Upewnij się, że tekst zawiera prawidłowe znaki Morse'a (`A–Z`, `0–9`, obsługiwane znaki interpunkcyjne lub znaki służbowe). Jeśli nie, NVDA oznajmia `Nie znaleziono znaków nadających się do nadania kodem Morse'a.`.
4. Sprawdź wybrane urządzenie wyjściowe audio w NVDA oraz Mikser głośności systemu Windows — CW Master Pro odtwarza dźwięk przez `WavePlayer` NVDA (`AudioPurpose.SOUNDS`).

### Dźwięk zatrzymuje się przedwcześnie, nakłada się lub nie uruchamia za drugim razem

CW Master Pro zapobiega nakładaniu się transmisji: jeśli dźwięk jest już odtwarzany i naciśniesz `F5`, NVDA oznajmia `Odtwarzanie już trwa. Naciśnij F6, aby zatrzymać.`. Najpierw naciśnij `F6`, aby natychmiast zatrzymać odtwarzanie, a następnie ponownie naciśnij `F5`.

### Dlaczego tekst w polu „Tekst do nadania:” nie jest odczytywany lub wyświetla „[Ukryto w trybie odbioru w ciemno]”?

Masz zaznaczone pole **Ukryj tekst (odbiór w ciemno)** w trybie **Odbiór (odbiór ze słuchu)** lub **Metoda Kocha**. Celowo ukrywa to odpowiedź, aby można było ćwiczyć wyłącznie ze słuchu. Odznacz **Ukryj tekst (odbiór w ciemno)** lub przełącz się na tryb **Nadawanie**, gdy chcesz bezpośrednio przeczytać lub edytować tekst źródłowy.

### Jak CW Master Pro współpracuje z NVDA od 2026.1 do 2026.3.3?

CW Master Pro 1.0.0 został zbudowany specjalnie dla 64-bitowego NVDA `2026.1`–`2026.3.3` (Python 3.13+). Automatycznie korzysta z `config.configSections` w NVDA `2026.3+`, płynnie przechodzi na `config.conf.spec` w NVDA `2026.1`/`2026.2`, używa nowoczesnych okien potwierdzenia `gui.message.MessageDialog` oraz wolnego od konfliktów skrótu globalnego `NVDA+Alt+Shift+M`.

### Dlaczego prędkość Farnsworth nie zmienia się, gdy ustawię Farnsworth WPM wyżej niż WPM znaków?

Z definicji odstępy Farnsworth wydłużają przerwy między znakami i słowami wyłącznie wtedy, gdy `Farnsworth WPM` jest **niższe** niż `WPM znaków`. Gdy `Farnsworth WPM` jest równe lub wyższe niż `WPM znaków`, stosowany jest standardowy czas PARIS dla wartości `WPM znaków`.

### Dlaczego nie mogę eksportować plików WAV ani otworzyć Pomocy na ekranie blokady lub oknie UAC?

Ze względów bezpieczeństwa NVDA ogranicza zewnętrzne okna dialogowe plików oraz uruchamianie przeglądarki na bezpiecznym pulpicie systemu Windows. Wróć do normalnej sesji pulpitu, aby wyeksportować pliki WAV lub wyświetlić pomoc w przeglądarce.

---

## 14. Licencja i autorzy

- **Autor:** Melhym Quemel (`mpquemel@gmail.com`)
- **Wersja:** 1.0.0
- **Strona projektu:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)
- **Zaimplementowane standardy i metody:** Międzynarodowy kod Morse'a ITU-R M.1677-1, oficjalny standard czasowy ARRL (W1NJM) Farnsworth oraz klasyczna 40-lekcyjna sekwencja znaków metody Kocha (G4FON / LCWO).
- **Licencja:** CW Master Pro jest wolnym oprogramowaniem rozpowszechnianym na warunkach licencji **GNU General Public License wersja 2 (GPL v2)**. Zobacz plik `LICENSE` dołączony do dodatku lub odwiedź [https://www.gnu.org/licenses/gpl-2.0.html](https://www.gnu.org/licenses/gpl-2.0.html).
