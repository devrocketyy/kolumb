# Podcast IndexLab

Format: **jeden narrator**, spokojny ton, opowieść (styl podcastu reportażowego), nie lista faktów.
Każdy odcinek: scena otwierająca → opowieść z pojęciami wplecionymi w historię i pytaniami „Sprawdź się” → „Co z tego będzie na maturze” → ostatnie pytanie i zapowiedź następnego odcinka.

Format 2.0 (zob. docs/21 i docs/23; wzorzec: geografia):
- Odcinki tematyczne: ok. 5–9 min (ok. 500–850 słów), 6–7 pytań.
- Powtórki działu: ok. 4–6 min (ok. 300–575 słów), 7–10 pytań; fabuła prowadzi przez cały dział.
- Długość nie musi być równa w każdym odcinku — liczy się podobny rytm pytań i zakres jak w geografii.
- Słowa liczy się bez nagłówka scenariusza i bez znaczników w nawiasach kwadratowych.

Wskazówki dla lektora (Google Cloud TTS, `narzedzia/podcast-tts.py`) w nawiasach kwadratowych, np. [pauza], [wolniej] — generator zamieni je na znaczniki.

## Tryb aktywny (pytania w trakcie odcinka)

- W scenariuszu `[pytanie: id]` oznacza miejsce zatrzymania w trybie aktywnym (lektor go nie czyta).
- `[odpowiedź]` … `[koniec odpowiedzi]` to fragment pomijany w trybie aktywnym, bo uczeń widzi odpowiedź na karcie.
- Pytania do odcinka: `podcast/pytania/<odcinek>.json` (typy: `abcd`, `laczenie`). Poprawna odpowiedź jest pierwsza, a odtwarzacz losuje kolejność.
- Tryb pasywny odtwarza całe nagranie bez zatrzymań.
- Pilot: `biologia-06-woda`.

## Nagrania i hosting

- Nagrywanie: `python3 narzedzia/podcast-tts.py podcast/scenariusze/<odcinek>.md` (domyślnie Gemini TTS, głos Sadachbia, mp3 128 kb/s).
- Pliki MP3 aplikacja odtwarza z **Cloudflare R2** (`https://pub-dde94c1301eb4135a9aa86dcc30b2b8a.r2.dev/mp3/…`), nie z Netlify — duże pliki nie zużywają kredytów Netlify. Po nagraniu: `narzedzia/r2-wyslij.sh podcast/mp3/<odcinek>.mp3`, potem `python3 narzedzia/spis-podcastu.py`.
- Netlify liczy kredyty za każde wdrożenie produkcyjne — na `main` wypychamy zmiany zbiorczo, najwyżej raz dziennie.
