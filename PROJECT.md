# Chronologia epidemii w Japonii — terminologicznie quellentreue baza danych

Wersja dokumentu: 2026-12-07
Właściciel: Adam Izdebski (UMK Toruń / HumEco)
Nadzór metodyczny: Kuba Sypiański
Wykonanie: Adam Izdebski (Claude Code + OpenRouter API)

---

## 1. Cel

Zbudować chronologię epidemii w Japonii dla lat **698–1467**, która zachowuje
**dosłowny termin źródłowy** zamiast narzucać diagnozę biomedyczną, a następnie
zestawić poszczególne klasy terminów ze zmiennością monsunu letniego.

### Dlaczego to ma sens

Japońska historiografia epidemii stoi do dziś na dwóch kompilacjach:

- Ogashima Hatasu 小鹿島果, *Nihon saiishi* 日本災異志 (1894, Nihon Kogyokai, 843 s.)
- Fujikawa Yu 富士川游, *Nihon shippeishi* 日本疾病史 (1912 / 1944 / 1969)

Wszystkie późniejsze listy — w tym używane w literaturze anglojęzycznej —
przejmują z nich nie tylko lata, ale też przypisane etykiety chorobowe, czyli
filologiczne rozstrzygnięcia z przełomu XIX i XX w., których nikt nie
zrewidował. Przykład sprawdzony: szeroko cytowana tabela epidemii ospy
w Suzuki, "Smallpox and the Epidemiological Heritage of Modern Japan",
*Medical History* 55.3 (2011) nie ma własnego przypisu poza wierszem
"Fujikawa, Heibonsha 1969" i nie zawiera żadnego zastrzeżenia co do
identyfikacji chorób.

### Co jest szczęśliwym trafem

1. Obie kompilacje **nie są opracowaniami narracyjnymi** — ich tabele podają
   rok, dosłowny wypis źródłowy w kanbunie i odnośnik do źródła (典拠).
   Czyli jest do czego gruntować i nie trzeba czytać kronik od zera.
2. Książka Fujikawy jest **zorganizowana według chorób**, więc każda tabela
   stoi pod nagłówkiem choroby. Jego diagnoza jest zapisana mechanicznie
   w strukturze książki — wystarczy zapisywać nagłówek rozdziału jako osobne
   pole i rozdzielenie "co mówi źródło" od "co twierdzi Fujikawa" wychodzi
   za darmo, bez interpretacji.

---

## 2. Role

- **Adam** — pytanie badawcze, rama merytoryczna, wykonanie pilota, pisanie,
  kontakty japońskie.
- **Kuba Sypiański** — nadzór metodyczny nad pipeline'em ekstrakcyjnym.
  Jego decyzja w całości: rozmiar i stratyfikacja gold standardu.
- **Takeshi Nakatsuka** 中塚武 — klimatolog, autor serii izotopowej, dobry
  kolega i współpracownik Adama. Wchodzi po pilocie.
- **Yoichi Isahaya** (Sapporo) — współpracownik, strona japońska. Wchodzi po
  pilocie. Pułapki terminologiczne w prompcie ekstrakcyjnym wymagają kogoś,
  kto czyta kanbun — to jego obszar albo kogoś z sieci Takeshiego.

Do japońskich kolegów idziemy **dopiero z działającym pipeline'em i wstępnym
wynikiem**, nie z planem.

---

## 3. Zakres i warstwy

**698–1467.**

- Dół: 698 r., bo tam zaczynają się zapisy epidemiczne w *Shoku Nihongi*.
- Góra: 1467 r., wojna Onin. To granica **dokumentarna, nie arytmetyczna** —
  wtedy rozpada się dworski aparat rejestrujący, który wyprodukował cały
  szereg. Ciągnąc dalej, zmieniamy znaczenie szeregu w jego trakcie.
  (Rozważane i odrzucone: 1500 jako arbitralne; 1333 jako wycinające XIV w.,
  w którym japońska literatura klimatyczno-kryzysowa ma jawne twierdzenie
  do przetestowania — Ito Keisuke o "XIV wieku bez wielkich głodów".)

Trzy warstwy, bo aparat źródłowy jest w każdej inny i **musi być kodowany
jako zmienna** — inaczej każda zmiana gęstości zapisu będzie wyglądać jak
zmiana epidemiologiczna:

| Warstwa | Lata | Podstawa źródłowa |
|---|---|---|
| 1 | 698–887 | Rikkokushi (Shoku Nihongi, Nihon koki, Shoku Nihon koki, Montoku tenno jitsuroku, Nihon sandai jitsuroku) |
| 2 | 887–1185 | Nihon kiryaku, Honcho seiki, Hyakurensho, Ruiju fusensho, Choya gunsai, dzienniki dworskie |
| 3 | 1185–1467 | dzienniki, Azuma kagami (do 1266), źródła świątynne |

Uwaga: baza Dai Nihon shiryo Sogo DB zaczyna się od **887 r.**, więc warstwa 1
jest poza nią i wymaga Kokushi taikei bezpośrednio.

---

## 4. Pipeline

```
0. Scoping (prompty A, B)        -> inventory.jsonl, terms.jsonl
1. Pozyskanie tekstu             -> text/{pid}/*.txt + coords
2. Segmentacja na wpisy tabeli   -> entries.jsonl
3. Ekstrakcja (prompt C)         -> records_raw.jsonl
4. Weryfikacja (prompt D)        -> records_verified.jsonl
5. Grounding check w kodzie      -> records_grounded.jsonl
6. Deduplikacja (zależności tekstowe)
7. Weryfikacja źródłowa na próbce -> STOPA BŁĘDU per warstwa
8. Analiza vs klimat
```

Krok 7 jest ważny i nieoczywisty: **produktem nie jest poprawiona baza, lecz
stopa błędu per warstwa**, którą potem nosimy jako składnik niepewności.
Nie trzeba weryfikować wszystkiego, trzeba znać stopę błędu.

---

## 5. Dane — endpointy i identyfikatory (sprawdzone 2026-12)

### Fujikawa 1912, t. 1 (上巻)

- NDL PID: `info:ndljp/pid/833367`, DOI `10.11501/833367`
- Dostęp: インターネット公開, znak domeny publicznej (pdm)
- 302 + 10 s., 26 cm, 吐鳳堂, 明治45.4
- IIIF manifest: `https://dl.ndl.go.jp/api/iiif/833367/manifest.json`
- **Tekst OCR (NDL go zrobiło):**
  `https://lab.ndl.go.jp/dl/api/book/fulltext/833367`
  zwraca zip: JSON ze współrzędnymi każdego ciągu znaków + płaski tekst
  pełny + plik scalony dla wszystkich klatek
- Metadane + tekst: `https://lab.ndl.go.jp/dl/api/book/833367`
- UWAGA: to **tylko tom pierwszy**. Tekst kompletny ukazał się w 1944 r.
  (Nihon Isho Shuppan), i to on jest podstawą wydania Heibonsha 1969.
  Wydanie 1944 też jest w NDL czytelne online; ID rekordu
  `R100000002-I000000909073` (PID do ustalenia).
- Wydanie 1969 (Toyo Bunko 133, PID `info:ndljp/pid/12644423`) jest
  zdigitalizowane, ale **館内限定** — tylko w gmachu NDL.

### Ogashima 1894

- NDL PID pierwodruku: `info:ndljp/pid/770752`, sygn. 44-145
- **DO SPRAWDZENIA W PIERWSZEJ KOLEJNOŚCI**: poziom dostępu i czy
  `lab.ndl.go.jp/dl/api/book/fulltext/770752` zwraca tekst. Strona
  Biblioteki Statystycznej (stat.go.jp) osadza z niego obrazy stron,
  co sugeruje otwarty dostęp, ale nie zostało to potwierdzone.
- Reedycja 地人書館 1967: `pid/1382174`, 国立国会図書館内公開 (tylko gmach).
  Dalsze reedycje: 1973, 1982.
- Struktura: 13 zwojów — 飢饉 (głód), 大風, 火災, 旱魃, 霪雨, 洪水,
  **疫癘 (zarazy)**, 噴火, 地震 (trzęsienia), 海嘯, 蟲害, 彗星, plus tabela
  okresów maksimum i minimum plam słonecznych.
- Lata w kalendarzu 皇紀 (kooki). Nie przeliczać bez oznaczenia.

### Klimat — gotowe, otwarte

- NOAA/WDS Paleoclimatology, study **28832**, DOI `10.25921/crxm-hs43`
- Central Japan 2,600 Year Composite Tree-Ring Oxygen Isotope Data
- delta18O celulozy, 612 p.n.e. – 2005 n.e., 67 próbek drewna iglastego
  (gł. *Chamaecyparis obtusa*) z prefektur Nara, Shiga, Aichi, Gifu,
  Nagano, Yamanashi
- Pobranie: `https://www.ncei.noaa.gov/pub/data/paleo/treering/isotope/asia/japan/japan2020d18o-noaa.txt`
- Publikacja: Nakatsuka et al., *Climate of the Past* 16(6): 2153–2172 (2020),
  open access
- Rozszerzenie: Sano et al. (2022), *Radiocarbon* — łącznie 2349 p.n.e.–2005 n.e.

**Dwa ograniczenia do pilnowania:**
1. To **kompozyt** 67 próbek, więc głębokość replikacji zmienia się w czasie.
   Potrzebny szereg sample depth, żeby wiedzieć, gdzie proxy jest słabe —
   zwłaszcza VIII–IX w.
2. To **letni hydroklimat Japonii Środkowej** (Kinai–Tokai). Rekordy
   z Kyushu czy Mutsu nie są testowalne przeciw tej serii bez jawnego
   zastrzeżenia. Rejestr epidemiczny jest też skrzywiony ku Kinai — to
   wygodne i niebezpieczne jednocześnie.

### Bazy pełnotekstowe do weryfikacji źródłowej (darmowe, bez logowania)

Shiryohensanjo (東京大学史料編纂所), `https://wwwap.hi.u-tokyo.ac.jp/ships/`:

- 大日本史料総合データベース — 綱文 / 書名 / 本文 / 索引, zakres **887–1867**,
  z obrazami stron
- 古記録フルテキストデータベース — pełny tekst Dai Nihon kokiroku, dzienniki
  Heian–Muromachi, jednostka danych = **jeden dzień zapisu**
- 奈良時代古文書フルテキストデータベース
- 正倉院文書マルチ支援データベース — dokumenty Shosoin (tam leżą shozeicho)
- 平安遺文 / 鎌倉遺文 フルテキスト
- 編年史料カード（古代関係）
- 欧文日本古代史料解題辞典 — *Dictionary of Sources of Classical Japan*,
  opisy źródeł po angielsku i francusku (wejście bez japońskiego)

---

## 6. Schemat rekordu

Celowo **NIE MA kolumny "choroba"**. Jest `rozdzial_verbatim` (nagłówek
kompilatora) i osobno `terminy` z pozycją `w_wypisie` / `w_rozdziale`.
To jest cała innowacja projektu — atrybucja zamiast etykiety.

Pełny schemat w `prompts/PROMPTS.md`, sekcja C.

---

## 7. Kontrole — najmocniejszy element

Dzieło Ogashimy daje **treatment i kontrolę od tego samego kompilatora,
z tych samych źródeł, według tych samych kryteriów doboru**, za ułamek
dodatkowego kosztu:

- **地震 trzęsienia ziemi = kontrola negatywna.** Niezależne od klimatu.
  Jeśli korelują z monsunem, mierzymy intensywność rejestracji, a nie
  zjawisko — i wiemy to natychmiast.
- **飢饉 głody = kontrola pozytywna.** Powinny korelować.
- **疫癘 zarazy po klasach terminów = właściwe pytanie.** Przewidywanie:
  terminy sprzężone z głodem korelują, terminy ospowe nie.

Komety odpuszczamy — widoczność zależy od zachmurzenia, więc mogą mieć
słaby, ale prawdziwy związek z klimatem przez warunki obserwacyjne.

**Kontrole nie są opcjonalne nawet w pilocie.** Bez nich wynik pilota jest
nieinterpretowalny, a to właśnie one są tym, co pokazujemy Takeshiemu:
dowód, że pipeline produkuje użyteczny sygnał, bez twierdzeń o epidemiach.

---

## 8. Zasady metodyczne (za Sypiańskim)

1. Ekstraktor i weryfikator jako **dwa osobne wywołania**, nie jedno
   z autokontrolą. Weryfikator nie widzi rozumowania ekstraktora.
2. Ekstraktor ma być **kompletny** — w razie wątpliwości wyodrębnia i oznacza
   niską pewnością. Weryfikator orzeka niezależnie o każdym rekordzie.
3. **Grounding sprawdzany kodem.** Wypis musi być ciągłym fragmentem tekstu,
   który model otrzymał. Nigdy nie wybaczamy zmian w liczbach.
4. **Sprawdź najpierw swój checker.** Większość tego, co wygląda na
   halucynację cytatu, to niezgodność między tekstem, który dostał model,
   a tekstem, z którym porównuje kod. Tu podwójnie, bo nasz "tekst" to
   wyjście OCR.
5. **Szeroki schemat z wieloma polami opcjonalnymi** — żeby nie wracać
   do korpusu po pole, o którym zapomniano.
6. **Zamknięte słowniki** dla pól kategorialnych, z dozwolonym `unknown`
   zamiast zgadywania.
7. **Pewność per pole z regułą wskazującą na tekst** — co znaczy każdy
   poziom w kategoriach tego, co jest na stronie. Bez takiej reguły to
   tylko nastrój modelu.
8. **Każdy sąd nosi swój dowód** — dokładne słowa, na których się opiera.
9. **Stabilność między przebiegami.** Rekord, który pojawia się w jednym
   przebiegu, a nie w drugim, albo zmienia wartość, jest niepewny
   niezależnie od tego, co model o sobie mówi. Puszczać pilota dwa razy
   i robić diff.
10. **Prompty w plikach, z wersjami.** Numer wersji w każdym rekordzie
    (`prompt_wersja`). Zamrozić wersję przed dużym przebiegiem. Zmieniać
    jedną rzecz na raz.
11. **Część stała promptu na początku, fragment na końcu** — żeby dostawca
    mógł użyć cache na powtarzanym początku.
12. **Pilotaż, powtórzenie, zamrożenie.** Iterować na małej próbce,
    czytać wyjście łącznie z miejscami, gdzie model nie zwrócił nic.
    Grupować błędy po typie, naprawiać jeden typ na rundę. Trzymać mały
    zestaw trudnych stron i puszczać go po każdej zmianie.

---

## 9. Co zdecydowane, co otwarte

### Zdecydowane
- Zakres 698–1467, trzy warstwy
- Brak kolumny "choroba"; atrybucja diagnozy przez nagłówek rozdziału
- Kontrole: głody (+) i trzęsienia (−) od Ogashimy
- Fujikawa 1912 i Ogashima 1894 jako korpus pierwotny; powrót do źródeł
  jako weryfikacja próbki, nie przerobienie całości
- Do japońskich kolegów po pilocie, nie przed

### Otwarte — do rozstrzygnięcia z Kubą
1. **Grounding na OCR.** Fuzzy matching z tolerancją, normalizacja starych
   form znaków przed porównaniem, czy co innego? Co wybaczalne — poza
   liczbami, gdzie zero tolerancji.
2. **Czy dwa wywołania** mają sens przy jednostce, która jest krótkim,
   mocno sformatowanym wpisem tabeli, a nie fragmentem prozy. Może jedno
   plus walidacja schematu w kodzie.
3. **Gold standard — w całości decyzja Kuby.** Rozmiar i stratyfikacja.
4. **Pre-filtr** — odsiew stron, które nie są tabelą chronologiczną.
   Czy Jev (jevai.net) się do tego nadaje.
5. **Korpusaro** — czy dorzucić zasoby NDL i Shiryohensanjo.

### Otwarte — do rozstrzygnięcia ze stroną japońską
- Pułapki terminologiczne w prompcie C są z własnego rozpoznania, nie od
  kogoś, kto czyta kanbun. Domknąć przed zamrożeniem wersji do dużego
  przebiegu. Do pilota powinno wystarczyć.

---

## 10. Pułapki techniczne

### OCR / tekst
- Jeśli używamy NDLOCR-Lite: **wyłączyć konwersję 異体字 na 新字体.**
  v2.0.0 ma taką opcję (包摂) i domyślne zachowanie trzeba sprawdzić.
  Cały projekt stoi na zachowaniu dosłownych form znaków.
- Tekst z API NDL to wyjście OCR druku z 1912 r. z 旧字体 i historyczną
  kana. **Nie normalizować.** Błąd OCR to nie powód do poprawiania.
- NDLOCR-Lite v2.0.0 ma automatyczne rozpoznawanie struktury tabel
  (wyjście HTML) — potencjalnie bardzo przydatne przy tabelach
  chronologicznych. Sprawdzić.
- Dla Fujikawy (druk 1912, czcionka ruchoma) właściwy jest zwykły
  NDLOCR-Lite, nie NDL古典籍OCR (ten jest do rękopisów i starodruków).

### Filologia
- Kompilator przeplata własną prozę z wypisami źródłowymi. Rozdzielenie
  jednego od drugiego jest głównym zadaniem ekstraktora.
- Nagłówek rozdziału zawiera nazwę choroby **według kompilatora**. Jeśli
  termin występuje tylko w nagłówku, zapisać z `pozycja=w_rozdziale`
  i NIGDY nie przenosić do wypisu.
- Glosy typu 豌豆瘡 俗云裳瘡 to **dwa terminy w jednym wpisie**.
- Wpisy 是歳 ("tego roku") nie mają miesiąca — to cecha wpisu, nie brak
  danych.
- Miesiące przestępne 閏 zmieniają przeliczenie na rok zachodni.
- Choroby zwierząt (牛疫 i podobne) wyglądają jak epidemie — oznaczać
  `dotyczy_ludzi=false`, nie pomijać.
- 天下 ("pod niebem") = cały kraj, nie konkretne miejsce.

### Bibliografia
- 日本疾病史 (疾, choroby) vs 日本疫病史 (疫, zarazy) — nawet strona
  Biblioteki Uniwersytetu Kiotyjskiego zapisuje tytuł Fujikawy błędnie.
  Szukać obu wariantów.
- 日本災異志 (志) vs 日本災異誌 (誌) — poprawny 志.
- Istnieje INNE *Nihon shippeishi* — red. Sakai Shizu, Hoso Daigaku
  Kyoiku Shinkokai 1993. Osobna pozycja.
- NDL ma trzy poziomy dostępu: インターネット公開 / 図書館・個人送信 /
  国立国会図書館内限定. Mylenie ich psuje inwentarz.

---

## 11. Gold standard

Nie zrobimy go sami. Zrobi go ktoś ze strony japońskiej **za współudział
w publikacji** — nie płacimy nikomu, więc budżetu nie ma, ale rozmiar
próbki trzeba znać przed poproszeniem. Rozmiar i stratyfikacja: decyzja
Kuby.

Osoba etykietuje **bez widzenia wyjścia modelu**. Recall i precision
mierzone osobno, per pole; dla recall osoba musi wymienić wszystko istotne
na stronie, nie tylko sprawdzić, co model znalazł. Raportować przedział,
nie tylko udział.

---

## 12. Koszty i limity

Objętość jest mała: realnie 500–1500 rekordów. Przy dwóch wywołaniach na
rekord i stawkach rzędu dziesiątych części centa za fragment na tanim
modelu, cały zamrożony przebieg to kilkadziesiąt dolarów.

- **Ustawić twardy limit wydatków na koncie OpenRouter przed pierwszym
  przebiegiem.**
- Mierzyć koszt po każdej zmianie promptu — rośnie, gdy dochodzą pola,
  dowody i ponowienia.
- Iterować na zwykłym interfejsie, batch (ok. połowa ceny, do doby
  oczekiwania) tylko dla zamrożonego dużego przebiegu.
- Dobór modelu: tani, zdolny model do objętości; mocny do stosu trudnych
  stron i rozbieżności. **Nie zakładać, że tani model radzi sobie
  z kanbunem** — przepuścić 3 kandydatów przez te same 20 wpisów i
  porównać z ręcznie sprawdzonym mini-zestawem, zanim się wybierze.
