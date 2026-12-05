# Kurs OWoPC 2027/28 — plan produktu, zakupu i dostępu (propozycja, 5.12.2026)

Założenie właściciela: sprzedajemy **jeden kurs**: Olimpiada Wiedzy o Prawach Człowieka w Świecie Współczesnym.
Sprzedaż zaczyna się w **styczniu i lutym 2027**. Kupujący przygotowuje się do **XV edycji (2027/28)**, której etap szkolny wypada zwykle na początku listopada.
Kurs ma mieć jak najwięcej rzeczy do zrobienia, żeby wyższa cena była uzasadniona.

## 1. Co dostaje uczeń (zawartość kursu)

| Element | Dziś | Do zbudowania | Razem w kursie |
|---|---|---|---|
| Moduły (prezentacje z pytaniami i ściągami) | 19 + Moduł 0 | aktualizacja pod XV edycję i program zmienny (gdy organizator go ogłosi) | 20 modułów |
| Fiszki z powtórkami | 2 553 | przeniesienie do aplikacji z kontem | 2 553+ |
| **Bank pytań ABCD w formacie olimpiady** (1–4 poprawne, „komplet albo zero”) | 0 (pytania tylko w prezentacjach) | **ok. 1 500 pytań**, ok. 75 na moduł, każde z wyjaśnieniem | 1 500 |
| **Zadania typu okręgowego** (tabele, chronologia, dopasowania, rozwinięcia skrótów, siedziby, artykuły Konstytucji) | tylko w 4 arkuszach | **ok. 300 zadań** w aplikacji, sprawdzanych automatycznie | 300 |
| **Trening map** (pusta mapa: wskaż państwo, stolicę, członkostwo w NATO/UE/RE) | tylko w arkuszach | **ok. 150 zadań** mapowych | 150 |
| **Oś czasu** (ułóż wydarzenia, dopasuj rok) | w arkuszach | **ok. 100 zadań** | 100 |
| Arkusze próbne z kluczem | 4 szkolne + 4 okręgowe | **+3 centralne**, a wszystkie arkusze także w wersji interaktywnej (zamknięte sprawdzane od razu) | 11 |
| Testy losowane | — | „Test jak na szkolnym”: 40 losowych pytań, 75 min, wynik i lista tematów do powtórki | bez limitu |
| Plan nauki | plany 3 tyg. / tydzień / 3 dni | **plan całoroczny** od zakupu do etapu, codzienna porcja w aplikacji („Dziś”) | — |
| Aktualności i „kto jest kim” | moduł 18 (stan 10.10.2026) | **aktualizacja co miesiąc** od września do etapu centralnego | 8–9 aktualizacji |
| Analiza 100 testów archiwalnych | slajdy „O co pytają” | strona „Co wraca najczęściej” (tematy i procenty) | — |
| Wsparcie | ogólna obietnica | e-mail z odpowiedzią w ciągu 48 h (dni robocze) | — |

**Dla porównania:** dziś kurs to ok. 20 modułów i 8 arkuszy. Po rozbudowie dochodzi do tego ponad 2 000 zadań interaktywnych, testy losowane i plan na cały rok. To uzasadnia wyższą cenę.

## 2. Cena

| Okres | Cena | Uwagi |
|---|---|---|
| **Przedsprzedaż: styczeń – 31 marca 2027** | **249 zł** | dostęp od razu do całości. Nowe elementy dochodzą stopniowo (patrz harmonogram). Komunikat: „cena przedsprzedaży” |
| Kwiecień – 30 września 2027 | 299 zł | kurs kompletny |
| Od 1 października 2027 (sezon) | **329 zł** | cena regularna |
| Kurs + aplikacja maturalna (1 przedmiot) | −20% od sumy | dla maturzystów startujących w olimpiadzie |
| Kod z newslettera / e-booka | −10% | osoby z potwierdzoną zgodą |

**Uzasadnienie**
- Kurs z prowadzącym do olimpiady prawniczej kosztuje 1 099–1 599 zł. 329 zł to ok. 20–30% tej ceny, a kurs ma ponad 2 000 zadań i plan całoroczny.
- Do OWoPC nie ma płatnej konkurencji. Uczeń porównuje nas z „samemu z podręcznikiem”, a stawką są uprawnienia na studia.
- Przedsprzedaż 249 zł nagradza wczesny zakup i daje przychód zimą, kiedy rynek olimpijski jest martwy. Kupujący wiedzą, że część zadań dojdzie w ciągu kilku miesięcy.
- Nie schodzić poniżej 199 zł. Przy „indeksie na studia” zbyt niska cena budzi podejrzenia.

## 3. Jak działa zakup (krok po kroku)

1. **Strona** `indexlab.pl` → karta kursu OWoPC: zawartość, liczby, przykładowe pytanie, FAQ, cena przedsprzedaży.
2. **„Kup kurs”** → `kursy.indexlab.pl` → logowanie lub rejestracja. To **to samo konto** co w aplikacji maturalnej.
3. **Ekran zakupu** w aplikacji:
   - wybór „Kurs OWoPC 2027/28”;
   - pole kodu rabatowego;
   - **zgoda na natychmiastowy dostęp** (utrata prawa odstąpienia, jak w aplikacji maturalnej, § 7 regulaminu).
4. **Płatność Stripe Checkout:** BLIK, karta, Przelewy24, Apple Pay, Google Pay. Rodzic może zapłacić swoją kartą, a dostęp i tak trafia na konto ucznia.
5. **Webhook Stripe** → zapis dostępu w bazie: `dostep_kurs` (konto, kurs = `owopc`, ważny do **31 maja 2028**, czyli do końca XV edycji z zapasem).
6. **Od razu po płatności:**
   - aplikacja pokazuje kurs odblokowany („Dziś: Moduł 0, zacznij tutaj”);
   - **mail powitalny** (Resend, styl IndexLab): link do kursu, plan pierwszego tygodnia, kontakt do wsparcia i potwierdzenie zakupu. Rachunek na życzenie, zgodnie z regulaminem.
7. **Alternatywa bez konta ucznia** (np. prezent od rodzica): zakup **kodu dostępu**. Kod przychodzi mailem, a uczeń wpisuje go w aplikacji. Mechanizm kodów już istnieje.

Zmiany potrzebne w płatnościach (wymagają zgody właściciela przed wdrożeniem):
- nowa cena w Stripe;
- funkcja `checkout` przyjmuje produkt `kurs-owopc`;
- `stripe-webhook` zapisuje dostęp do kursu;
- nowa tabela `dostep_kurs`.

Funkcje i dostępy do matury zostają bez zmian.

## 4. Co się dzieje po zakupie (opieka nad kursantem)

| Kiedy | Co | Kanał |
|---|---|---|
| Dzień 0 | mail powitalny i plan pierwszego tygodnia | mail (transakcyjny) |
| Dzień 3 | „Jak Ci idzie?”: przypomnienie o fiszkach i dzienniku błędów | mail (transakcyjny, w ramach usługi) |
| Dzień 14 | pierwszy test losowany i jak czytać wynik | mail + aplikacja |
| Co miesiąc | „Plan na miesiąc”: co przerobić, ile zostało do etapu | aplikacja + mail |
| Gdy organizator ogłosi regulamin i program XV edycji | aktualizacja modułów i planu, informacja „co się zmieniło” | aplikacja + mail |
| Wrzesień – marzec | aktualności „kto jest kim” co miesiąc | aplikacja |
| 3 tygodnie i 3 dni przed każdym etapem | plan powtórki, arkusze do zrobienia, lista kontrolna | aplikacja + mail |
| Po etapie | „Jak poszło?”: plan na kolejny etap, prośba o opinię (zgoda na publikację osobno) | mail |
| Koniec dostępu (31.05.2028) | podziękowanie i oferta aplikacji maturalnej lub kolejnego kursu (tylko przy zgodzie na newsletter) | mail |

Maile dotyczące samego kursu (plan, aktualizacje, przypomnienia o etapach) to część usługi i nie wymagają zgody marketingowej. Oferty innych produktów wysyłamy tylko do osób z potwierdzoną zgodą (docs/24).

## 5. Gdzie uczeń ma dostęp

**`kursy.indexlab.pl`**, czyli aplikacja kursowa z docs/02: ten sam silnik co aplikacja maturalna, granatowy akcent i to samo konto. Zakładki:
- **Dziś:** plan dnia, odliczanie do etapu, seria dni nauki.
- **Moduły:** lekkie prezentacje (do czytania w aplikacji albo jako PDF do pobrania).
- **Fiszki:** z kontem, czyli postęp na każdym urządzeniu.
- **Ćwiczenia:** bank ABCD, zadania typu okręgowego, mapy, oś czasu, testy losowane.
- **Arkusze:** 11 arkuszy, interaktywnie i w PDF.
- **Profil:** zakupy, postęp w działach, wsparcie.

Obecne `fiszki.indexlab.pl/prawa-czlowieka` zostaje bez zmian do końca sezonu XIV edycji. Obecni kursanci dostaną potem kod do nowej aplikacji (docs/02).

## 6. Harmonogram i praca (szacunek)

| Etap | Co | Kiedy gotowe | Praca Claude |
|---|---|---|---|
| A | Karta kursu na stronie i przedsprzedaż (zakup kodem lub przez Stripe) | do połowy stycznia 2027 | 4–6 h (+ zgoda na zmiany w płatnościach) |
| B | Aplikacja `kursy.indexlab.pl`: moduły, fiszki z kontem, arkusze | do końca lutego 2027 | 15–25 h |
| C | Bank ABCD 1 500 pytań, w porcjach z kontrolą jakości | do końca kwietnia 2027 | 20–30 h |
| D | Zadania typu okręgowego, mapy, oś czasu (550) | do końca czerwca 2027 | 15–20 h |
| E | 3 arkusze centralne | do końca czerwca 2027 | 6–8 h |
| F | Aktualizacja pod regulamin XV edycji, plan całoroczny | sierpień–wrzesień 2027 | 6–10 h |
| G | Aktualności co miesiąc | wrzesień 2027 – marzec 2028 | ok. 2 h / miesiąc |

Każda porcja pytań przechodzi kontrolę merytoryczną, tak jak w przedmiotach maturalnych: weryfikacja faktów i przegląd właściciela przed publikacją.

## 7. Decyzje właściciela

1. Ceny: przedsprzedaż 249 zł, potem 299 zł i 329 zł. Tak czy inaczej?
2. Data końca dostępu: 31.05.2028?
3. Sprzedaż w przedsprzedaży: od razu przez Stripe (zmiany w płatnościach) czy na start kodem (Naffy, przelew)?
4. Gwarancja satysfakcji, np. „zwrot w 14 dni, jeśli przerobiłeś mniej niż 2 moduły”? Buduje zaufanie przy wyższej cenie, ale to decyzja biznesowa.
5. Kolejność prac: najpierw strona z przedsprzedażą (A), potem aplikacja (B) i bank pytań (C)?
