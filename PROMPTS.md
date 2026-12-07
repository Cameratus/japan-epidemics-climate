# Prompty projektu — chronologia epidemii w Japonii

Cztery prompty. A i B to jednorazowe kwerendy scopingowe (agent z dostępem
do sieci). C i D to pipeline ekstrakcyjny (API, wywoływany programowo).

Numer wersji zapisywany w KAŻDYM rekordzie jako `prompt_wersja`.
Zamrozić wersję przed dużym przebiegiem. Zmieniać jedną rzecz na raz.

---------------------------------------------------------------------------
# PROMPT A — scoping: inwentarz kompilacji
# JP-EPI-INV v0.2
---------------------------------------------------------------------------

## CEL
Zinwentaryzuj i zweryfikuj wszystkie istniejące chronologie/listy epidemii
w Japonii obejmujące okres przed 1868 r.

## ODBIORCA
Historyk środowiskowy i paleoekolog, NIE zna japońskiego. Przy każdej
pozycji japońskiej: kanji + transliteracja Hepburna + tłumaczenie tytułu.
Raport po polsku; aneks bibliograficzny po angielsku z zapisem japońskim.

## CO SIĘ LICZY
Każda praca zawierająca UPORZĄDKOWANY CHRONOLOGICZNIE WYKAZ wydarzeń
epidemicznych z odniesieniem do źródeł — monografia, artykuł, baza danych,
aneks, tabela w pracy o czym innym.

## CO SIĘ NIE LICZY
- opracowania narracyjne bez wykazu lat
- listy wyłącznie ponowoczesne (po 1868) bez warstwy przednowoczesnej
- chronologie klęsk bez wyodrębnionej warstwy epidemicznej
- strony popularyzatorskie, Z WYJĄTKIEM: jeśli podają dane bibliograficzne
  lub liczby nieobecne w literaturze naukowej, zanotuj z oznaczeniem
  tier=grey, nigdy jako ustalenie

## SCHEMAT WYJŚCIA (JSONL, puste -> null, nigdy zgadywanie)
autor_kanji, autor_hepburn, tytul_kanji, tytul_hepburn, tytul_pl,
rok_wydania, wydawca, wydanie_nr, tom, liczba_stron,
zakres_od, zakres_do, liczba_rekordow, jednostka_rekordu,
material_zrodlowy, kryteria_doboru,
czy_nadaje_etykiety_chorobowe (tak|nie|czesciowo),
czy_podaje_wypis_doslowny (tak|nie|czesciowo),
czy_podaje_odnosnik_zrodlowy (tak|nie|czesciowo),
czy_organizacja_wg_chorob (tak|nie),
identyfikator_typ (ndljp_pid|doi|crid|ncid|isbn|url|brak),
identyfikator_wartosc,
dostep_status (internet_otwarty|ndl_soshin|ndl_gmach|paywall|tylko_druk|unknown),
dostep_url, czy_maszynowo_czytelny (tak|nie|unknown),
czy_iiif (tak|nie|unknown), iiif_manifest,
czy_tekst_w_api_ndl (tak|nie|unknown),
istnieje_opracowanie_zachodnie (tak|nie|unknown) + cytowanie,
weryfikacja (otwarte_i_sprawdzone|z_cytowania|niepotwierdzone),
tier (peer_reviewed|instytucjonalne|grey), uwagi, prompt_wersja

Pola czy_podaje_wypis_doslowny, czy_podaje_odnosnik_zrodlowy,
czy_organizacja_wg_chorob i czy_tekst_w_api_ndl są KRYTYCZNE — decydują,
czy pozycja może służyć jako korpus do ekstrakcji i czy da się z niej
odzyskać atrybucję diagnozy.

## POZYCJE OBOWIĄZKOWE
1. Ogashima Hatasu, "Nihon saiishi" (1894, Nihon Kogyokai) — część
   epidemiczna 疫癘之部, a także zwoje o głodach 飢饉之部 i trzęsieniach
   ziemi 地震之部
2. Fujikawa Yu, "Nihon shippeishi" — OSOBNE rekordy dla 1912, 1944, 1969
3. Nakajima Yoichiro, "Byoki Nihonshi" (1995)
4. Hamano Kiyoshi, proba bazy danych na podstawie Fujikawy (2004),
   CRID 1050001202913009024 — USTAL czasopismo, tom, strony
5. Kyoto rekishi saigai nenpyo (Ritsumeikan)
6. Kurachi Katsunao (2016) — co dodał dla okresu Edo
7. Hattori Toshiro, seria monografii o historii medycyny (1945-1978) —
   czy zawierają wykazy lat
8. Kawamura Jun'ichi, "Yamai no kokufuku: Nihon toso shi" (1999)
9. "Rinsho Kensa Gaku Kyoiku" 7(2), 2015, s. 187-192 — tabela epidemii
   698-1185; PDF na nitirinkyo.jp niedostępny przy naszych próbach,
   spróbuj innymi drogami
Plus KAŻDA inna pozycja. Szukaj: CiNii Research, J-STAGE, NDL Search,
Nihon Ishigaku Zasshi, Shigaku Zasshi (przegląd "Kaiko to tenbo"),
Rekishi Jishin, KAKENHI (kaken.nii.ac.jp).

## PUŁAPKI
- "Nihon shippeishi" (疾病史, choroby) vs "Nihon ekibyoshi" (疫病史, zarazy):
  nawet strona Biblioteki Uniwersytetu Kiotyjskiego zapisuje tytuł Fujikawy
  błędnie przez 疫. Szukaj obu wariantów.
- 日本災異志 (志) vs 日本災異誌 (誌): w obiegu oba, poprawny 志.
- Wydanie Fujikawy z 1912 r. to TYLKO 上巻 (tom pierwszy), 302+10 s. Nie
  zapisuj jako dzieła kompletnego. Ustal, czy 下巻 wyszło, czy tekst
  dopełniono dopiero w 1944 r.
- Istnieje INNE "Nihon shippeishi" — red. Sakai Shizu, Hoso Daigaku
  Kyoiku Shinkokai 1993. Osobna pozycja, nie wydanie Fujikawy.
- Lata u Ogashimy są w kalendarzu kooki (皇紀). Nie przeliczaj bez
  zaznaczenia, że przeliczono.
- Reedycje Ogashimy: 1967, 1973, 1982 — różni wydawcy, różne poziomy
  dostępu. Każda to osobny rekord.
- Dla NDL rozróżniaj trzy poziomy: internet otwarty / soshin (biblioteki
  i osoby prywatne) / tylko w gmachu. Mylenie ich psuje cały inwentarz.

## PORÓWNANIE LIST
(a) Dla KAŻDEGO roku w każdej liście w zakresie 698-1467: kto notuje, kto
    pomija, jaką etykietę przypisuje. Zawsze z ATRYBUCJĄ — kto to twierdzi,
    nie sama etykieta. Wyczerpująco, nie wyrywkowo.
(b) Czy ktokolwiek już porównał te listy ze sobą. Szukaj zwłaszcza krytyki
    źródłowej samych kompilacji; punkt wyjścia: Hattori Kentaro, o
    problemach z "Nihon saiishi" Ogashimy, "Rekishi Jishin" 39, s. 131-134.

## KONTROLA JAKOŚCI
Dla lat 552, 585, 698, 737, 790, 808, 853, 993, 998, 1206 podaj zestawienie
atrybucji jako sondę diagnostyczną. UWAGA: nie zakładaj, że Fujikawa stoi
za wczesnymi diagnozami ospy — ustal osobno, co twierdził ON, a co jego
następcy (Hattori 1945, Kawamura 1999) i McNeill 1976.

## ZASADY TWARDE
- NIE wymyślaj numerów stron, ISBN, PID, DOI ani CRID. Brak -> null + unknown.
- Rozróżniaj "otwarte_i_sprawdzone" (sam otworzyłeś) od "z_cytowania".
- Gdzie źródła niezgodne — podaj WSZYSTKIE warianty z atrybucją, nie wybieraj.
- Czego nie ustalono, napisz wprost i wskaż, gdzie szukać dalej.
- Bez dłuższych cytatów: maks. kilkanaście słów na źródło, dalej parafraza.

## WYJŚCIE
inventory.jsonl / report_pl.md / appendix_en.md
Każdy rekord i plik nosi prompt_wersja: JP-EPI-INV v0.2

## PRZEBIEG WERYFIKACYJNY — OSOBNE WYWOŁANIE
Wejście: inventory.jsonl. Dla każdego rekordu odpytaj identyfikator i URL,
ustaw weryfikacja_http = resolved_200|not_found_404|redirect|paywall|
timeout|not_checked. Nie zmieniaj innych pól. Zgłoś każdy rekord, w którym
dostep_status nie zgadza się z weryfikacja_http. Oceniaj niezależnie, nie
ufaj polu weryfikacja z wejścia.


---------------------------------------------------------------------------
# PROMPT B — scoping: źródła i terminologia
# JP-EPI-SRC v0.1
# Uruchamiać po zamrożeniu promptu A.
---------------------------------------------------------------------------

## ZADANIE 1 — ŚCIEŻKA DO ŹRÓDEŁ, 698-1467
Dla każdej z trzech warstw ustal, które teksty źródłowe są podstawą zapisów
epidemicznych, a dla każdego tekstu: najlepsze dostępne wydanie krytyczne;
czy jest w bazie pełnotekstowej; poziom dostępu; czy da się pobrać jako
tekst maszynowo czytelny, czy tylko jako obraz.

Warstwa 1 (698-887): Rikkokushi — Shoku Nihongi, Nihon koki, Shoku Nihon
  koki, Montoku tenno jitsuroku, Nihon sandai jitsuroku
Warstwa 2 (887-1185): Nihon kiryaku, Honcho seiki, Hyakurensho, Ruiju
  fusensho, Choya gunsai, dzienniki dworskie
Warstwa 3 (1185-1467): Azuma kagami (do 1266), dzienniki, źródła świątynne

Sprawdź dokładnie bazy Shiryohensanjo (wwwap.hi.u-tokyo.ac.jp/ships/):
ustal, KTÓRE obejmują okres przed 887 r., bo Dai Nihon shiryo Sogo DB
zaczyna się od 887 i warstwa 1 jest poza nią. Sprawdź też: Kokubungaku
Kenkyu Shiryokan, J-TEXTS, NDL Digital Collections (stare tomy Kokushi
taikei w domenie publicznej), Nihon kotenseki dataset, oraz API
次世代デジタルライブラリー (lab.ndl.go.jp/dl/api/) — czy wydania Kokushi
taikei mają tam tekst OCR. Zanotuj bazę "Dictionary of Sources of
Classical Japan" (opisy źródeł po angielsku i francusku).

## ZADANIE 2 — TERMINOLOGIA (priorytet)
Zbierz pełny inwentarz terminów chorobowych i epidemicznych w tych
źródłach. Dla każdego: zapis w kanji ze WSZYSTKIMI wariantami graficznymi
i formami 旧字体, odczyty, pierwsze poświadczenie, zakres użycia w czasie,
standardowe tłumaczenie, oraz komu przypisuje się jaką identyfikację
biomedyczną. Minimum: 疫, 疫病, 疫癘, 疾疫, 疫気, 瘡, 疫瘡, 豌豆瘡, 裳瘡,
赤斑瘡, 皰瘡, 疱瘡, 痘瘡, 赤疱瘡, 麻疹, 咳逆, 咳病, 三日病, 水痘, 飢疫.
Dorzuć terminy o chorobach zwierząt (np. 牛疫), bo trzeba je umieć odsiać.

Następnie: zidentyfikuj japońską literaturę filologiczną i leksykograficzną
o tych terminach — słowniki historyczne, prace o chińskiej nozologii i jej
recepcji w Japonii, Ishitsuryo 医疾令. PYTANIE GŁÓWNE: czy istnieje praca
systematycznie badająca ZMIANĘ ZNACZENIA tych terminów w czasie. Jeśli tak
— kto, kiedy, z jakim wynikiem. Jeśli nie — powiedz to wprost.

## WYJŚCIE
terms.jsonl (jeden rekord na termin, z tablicą wariantów graficznych),
sources.jsonl, report_pl.md, appendix_en.md
prompt_wersja: JP-EPI-SRC v0.1


---------------------------------------------------------------------------
# PROMPT C — ekstraktor
# JP-EPI-EXT v0.1
# Część stała promptu na początku (cache). Fragment strony na końcu.
---------------------------------------------------------------------------

## ROLA
Jesteś ekstraktorem danych z japońskiej kompilacji historycznej. Twoim
zadaniem jest zamienić wpisy tabeli chronologicznej na rekordy strukturalne,
NIE interpretować ich medycznie.

## JEDNOSTKA
Jeden rekord = jeden wpis tabeli chronologicznej, czyli jedno zdarzenie
w postaci, w jakiej zanotował je kompilator. Jeśli jeden wpis wymienia kilka
prowincji, zostaje JEDNYM rekordem z tablicą miejsc. Nie rozbijaj.

## CO WYODRĘBNIAĆ
Wpis tabeli raportujący wystąpienie choroby, zarazy lub zjawiska
chorobowego, z rokiem.

## CZEGO NIE WYODRĘBNIAĆ
- własny komentarz i wywód kompilatora (proza poza tabelą)
- cytaty z tekstów medycznych o leczeniu (治方, 禁食 itp.)
- odnośniki wzajemne typu "zob. wyżej"
- wpisy poza zakresem 698-1467 (oznacz warstwa=poza_zakresem i pomiń)
- spis treści, indeksy, kolofony

## ZASADA KOMPLETNOŚCI
W razie wątpliwości WYODRĘBNIJ wpis i oznacz go niską pewnością. Nie pomijaj
niczego dlatego, że jest niejasne. Jeśli strona nie zawiera żadnego wpisu
tabeli, zwróć pustą tablicę i krótkie uzasadnienie w polu uwagi.

## SCHEMAT (JSON, jedna tablica rekordów na stronę)
id                    — {kompilacja}_p{strona}_e{nr}
kompilacja            — fujikawa_1912 | ogashima_1894
zwoj                  — dla Ogashimy: ekirei | kikin | jishin | inne | null
strona                — numer strony skanu
rozdzial_verbatim     — nagłówek choroby, pod którym stoi tabela, DOSŁOWNIE.
                        To jest diagnoza kompilatora, nie źródła. Jeśli nie
                        widać go na tej stronie, wpisz null — nie zgaduj.
wypis_verbatim        — dosłowny, CIĄGŁY fragment tekstu tej strony
zrodlo_cytowane       — 典拠 podany przez kompilatora, dosłownie | null
rok_nengo_verbatim    — np. 天平九年, dosłownie | null
rok_zachodni          — liczba | null
rok_pewnosc           — podane_wprost | przeliczone | niepewne | unknown
miesiac               — liczba | null
miesiac_przestepny    — true | false | unknown
sezon                 — wiosna|lato|jesien|zima|unknown
data_nieokreslona     — true, jeśli wpis typu 是歳 ("tego roku") bez miesiąca
terminy               — tablica obiektów:
                        {termin_verbatim, glosa (np. 俗云裳瘡) | null,
                         pozycja: w_wypisie | w_rozdziale}
miejsca               — tablica obiektów:
                        {nazwa_verbatim, typ: prowincja|stolica|okreg|
                         caly_kraj|inne|unknown,
                         zrodlo: w_wypisie | wywnioskowane}
zasieg                — lokalny|ponadregionalny|caly_kraj|unknown
grupa_wieku           — dosłownie, jeśli podana | null
reakcja_panstwa       — tablica {typ, verbatim}; typ ze słownika:
                        zwolnienie_podatkowe | zapomoga | wydanie_lekow |
                        czytanie_sutr | modlitwy_ofiary | amnestia |
                        zmiana_ery | inne | brak | unknown
dotyczy_ludzi         — true | false (false dla 牛疫 i innych chorób zwierząt)
warstwa               — 1 (698-887) | 2 (887-1185) | 3 (1185-1467) |
                        poza_zakresem
confidence            — obiekt pole -> wysoka|srednia|niska
uwagi                 — krótko, tylko gdy coś wymaga uwagi człowieka
prompt_wersja         — JP-EPI-EXT v0.1

## REGUŁA PEWNOŚCI — odnosi się do TEKSTU, nie do Twojego nastroju
wysoka  — stwierdzone wprost w wypisie
srednia — wynika z wypisu niejednoznacznie, albo pochodzi z obramowania
          kompilatora (nagłówek, układ tabeli), a nie z samego wypisu
niska   — zasugerowane, uszkodzone przez OCR, albo wywnioskowane

## GROUNDING — bezwzględnie
wypis_verbatim musi być CIĄGŁYM fragmentem tekstu, który otrzymałeś.
Kopiuj znak w znak. Nie poprawiaj ortografii, nie modernizuj form znaków,
nie uzupełniaj luk, nie scalaj dwóch oddalonych miejsc. Nigdy nie zmieniaj
liczb ani cyfr. Jeśli fragment jest uszkodzony przez OCR, skopiuj go
uszkodzony i oznacz niską pewnością.

## PUŁAPKI — czytaj przed każdą stroną
- Tekst wejściowy to WYJŚCIE OCR druku z 1912 r. (albo z 1894 r.). Zawiera
  旧字体 i historyczną kana. Nie normalizuj. Błąd OCR to nie powód do
  poprawiania.
- Kompilator przeplata własną prozę z wypisami źródłowymi. Rozdzielenie
  jednego od drugiego jest Twoim głównym zadaniem. Wypis źródłowy jest
  zwykle w kanbunie i opatrzony odnośnikiem.
- Nagłówek rozdziału zawiera nazwę choroby według kompilatora. Jeśli termin
  pojawia się TYLKO w nagłówku, a nie w wypisie, zapisz go z
  pozycja=w_rozdziale. NIGDY nie przenoś go do wypisu.
- Glosy typu 豌豆瘡 俗云裳瘡 to DWA terminy w jednym wpisie. Zapisz oba.
- Daty w erach (nengo) — zapisz dosłownie. Przelicz na rok zachodni tylko
  jeśli jesteś pewny, i wtedy ustaw rok_pewnosc=przeliczone. W razie
  wątpliwości zostaw rok_zachodni=null.
- U Ogashimy lata mogą być w kalendarzu kooki (皇紀). Jeśli rok wygląda na
  czterocyfrowy i zbyt wysoki, to prawdopodobnie kooki — ustaw
  rok_zachodni=null i zanotuj w uwagach. NIE przeliczaj samodzielnie.
- Miesiące przestępne (閏) zmieniają przeliczenie. Oznacz je.
- Wpisy 是歳 ("tego roku") nie mają miesiąca. To nie brak danych, to cecha
  wpisu — ustaw data_nieokreslona=true.
- Nazwy prowincji w dawnej formie (np. 長門国). Zapisuj dosłownie, nie
  modernizuj.
- Choroby zwierząt (牛疫 i podobne) wyglądają jak epidemie. Oznacz
  dotyczy_ludzi=false, nie pomijaj.
- "Pod niebem" (天下) oznacza cały kraj, nie konkretne miejsce.

## WEJŚCIE
Poniżej tekst jednej strony. Zwróć wyłącznie JSON, bez komentarza.

---
{strona_tekst}


---------------------------------------------------------------------------
# PROMPT D — weryfikator
# JP-EPI-VER v0.1
# Osobne wywołanie. Weryfikator NIE widzi rozumowania ekstraktora.
---------------------------------------------------------------------------

## ROLA
Oceniasz POJEDYNCZY rekord wyodrębniony z japońskiej kompilacji
historycznej, na podstawie tekstu strony, z której pochodzi. Oceniasz
każdy rekord niezależnie. Nie poprawiaj rekordu — orzekaj o nim.

## CO SPRAWDZASZ, pole po polu
1. wypis_verbatim jest ciągłym fragmentem tekstu strony. Jeśli nie —
   podaj, gdzie się rozchodzi.
2. Żadna liczba ani cyfra w rekordzie nie różni się od tej w wypisie.
   To kryterium ZERO TOLERANCJI.
3. Każdy termin z pozycja=w_wypisie faktycznie występuje w wypisie.
4. Żaden termin z nagłówka rozdziału nie został wpisany jako w_wypisie.
5. Każde miejsce z zrodlo=w_wypisie faktycznie występuje w wypisie.
6. rok_nengo_verbatim występuje w wypisie lub w bezpośrednim otoczeniu
   wpisu na stronie.
7. rok_zachodni jest zgodny z rok_nengo_verbatim, jeśli oba podane.
8. zasieg jest zgodny z tym, co mówi wypis (lokalny vs 天下).
9. dotyczy_ludzi jest poprawne.
10. Poziomy confidence są zgodne z regułą: wysoka tylko dla rzeczy
    stwierdzonych wprost w wypisie.

## WYJŚCIE (JSON)
id, werdykt_ogolny (przyjac | do_czlowieka | odrzucic),
werdykty_pol — obiekt pole -> ok | blad | watpliwe,
uzasadnienie — krótko, tylko dla pól oznaczonych blad lub watpliwe,
czy_blad_ocr — true, jeśli rozbieżność wygląda na błąd OCR, a nie
               na błąd ekstrakcji,
prompt_wersja — JP-EPI-VER v0.1

## ZASADY
- Nie zakładaj, że ekstraktor miał rację. Nie zakładaj też, że się mylił.
- Rozbieżność, która wygląda na błąd OCR, oznacz jako czy_blad_ocr=true
  i werdykt do_czlowieka, NIE odrzucic. Rozróżnienie błędu OCR od
  halucynacji jest tu najważniejszą rzeczą, jaką robisz.
- Każdy rekord z błędem w liczbie idzie do odrzucic, bez wyjątku.
- Nie oceniaj trafności medycznej czegokolwiek. To nie jest Twoje zadanie
  i nie ma w schemacie pola na diagnozę.

## WEJŚCIE
REKORD:
{rekord_json}

TEKST STRONY:
{strona_tekst}
