# Treści aplikacji maturalnej poza publicznym repozytorium

Repozytorium `kolumb` jest publiczne, więc płatne treści przedmiotów (`przedmioty/**/*.json`) oraz ich źródła
(`narzedzia/<przedmiot>/`, `narzedzia/zbuduj-*.py`, `dopisz-z-tekstu.py`, `nowy-przedmiot.mjs`) przeniesiono
do **prywatnego** repozytorium `devrocketyy/kolumb-tresci`. Wzór: aplikacja kursowa (docs/27, tabela `kurs_tresci`).

| Co | Gdzie | Kto widzi |
|---|---|---|
| Treści dla uczniów | Supabase, tabela `tresci` (RLS: demo albo aktywny dostęp) | tylko aplikacja, według uprawnień |
| Źródła treści i skrypty budujące | prywatne repo `kolumb-tresci` (ten sam układ katalogów: `przedmioty/`, `narzedzia/…`) | tylko właściciel |
| GitHub Pages | aplikacja bez katalogu `przedmioty/` (workflow przerywa wdrożenie, gdyby się pojawił) | wszyscy |

Offline: `sw.js` nie zapisuje już plików przedmiotów; `js/dostep.js` trzyma ostatnią odpowiedź z tabeli `tresci` w Cache API.
Uwaga: przy `PREMIUM.wlaczone = false` aplikacja szukałaby plików `przedmioty/` — ich już nie ma na stronie.

## Jednorazowe przeniesienie (przed scaleniem tej zmiany do main)

1. Na GitHubie utwórz **prywatne**, puste repozytorium `kolumb-tresci`.
2. Na swoim komputerze, obok klonu `kolumb`:

```bash
git clone https://github.com/devrocketyy/kolumb.git kolumb-stary && cd kolumb-stary && git checkout a3acebef744a2559bc62d583365ee7b026f28e80
```

```bash
mkdir ../kolumb-tresci && git archive HEAD przedmioty narzedzia/biologia narzedzia/chemia narzedzia/geografia narzedzia/historia narzedzia/wos narzedzia/zbuduj-bank.py narzedzia/zbuduj-biologie.py narzedzia/zbuduj-chemie.py narzedzia/zbuduj-geografie.py narzedzia/zbuduj-historie.py narzedzia/dopisz-z-tekstu.py narzedzia/nowy-przedmiot.mjs | tar -x -C ../kolumb-tresci
```

```bash
cd ../kolumb-tresci && git init -b main && git add . && git commit -m "Treści przedmiotów" && git remote add origin https://github.com/devrocketyy/kolumb-tresci.git && git push -u origin main
```

3. Upewnij się, że tabela `tresci` ma aktualne treści, a dopiero potem scal zmianę (strona przestanie serwować pliki).

## Praca na co dzień

Skrypty `zbuduj-*.py` uruchamiasz w `kolumb-tresci` (układ katalogów bez zmian). Z `kolumb`:

```bash
node narzedzia/zbuduj-indeks.mjs
```

```bash
SUPABASE_URL=https://xxx.supabase.co SUPABASE_SERVICE_ROLE_KEY=… node narzedzia/wgraj-tresci.mjs
```

Oba szukają treści w `../kolumb-tresci/przedmioty` albo w katalogu z `TRESCI_DIR`.

## Historia gita

Usunięcie plików nie usuwa ich z historii: stare wersje są dostępne w commitach publicznego repo (i mogły już zostać skopiowane).
Zalecenie, od najprostszego:

1. **Zostawić historię** — to stan treści sprzed przeniesienia; nowe treści i poprawki trafiają już tylko do prywatnego repo
   i bazy, więc wartość starej kopii z czasem maleje. Najmniejsze ryzyko zepsucia czegokolwiek.
2. Jeśli stara kopia jest problemem: **przepisać historię** (`git filter-repo --path przedmioty --path narzedzia/biologia … --invert-paths`,
   potem force-push wszystkich gałęzi i tagów) i poprosić GitHub Support o usunięcie zbuforowanych widoków. Nie usuwa już istniejących klonów i forków.
3. Ewentualnie uczynić `kolumb` prywatnym — wtedy GitHub Pages z prywatnego repo wymaga płatnego planu albo innego hostingu.
