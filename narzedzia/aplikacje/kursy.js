// IndexLab Kursy (kursy.indexlab.pl) — ustawienia podmieniane w js/aplikacja.js przez narzedzia/zbuduj-aplikacje.mjs.
// Treści kursów NIE są w repozytorium: aplikacja czyta je z tabeli „kurs_tresci” (RLS: demo albo wykupiony kurs).
export const APL = {
  id: 'kursy',
  tryb: 'kurs',
  nazwa: 'IndexLab Kursy',
  tabelaTresci: 'kurs_tresci',
  podpisPrzedmiotu: 'Kurs olimpijski',
  egzamin: 'etap szkolny',
  doEgzaminu: 'do etapu szkolnego',
  hasloLogowania: 'Kursy olimpijskie IndexLab:<br>moduły, fiszki i arkusze w jednym miejscu.',
  wkrotce: 'Pracujemy nad aplikacją z kursami olimpijskimi IndexLab.',
  prognoza: false,
  kursy: [
    {
      id: 'owopc',
      nazwa: 'Kurs do Olimpiady Wiedzy o Prawach Człowieka',
      cena: '249 zł',
      cenaOpis: 'cena przedsprzedaży (do 31 marca 2027)',
      dostepDo: '31 maja 2028',
      zawartosc: [
        '20 modułów: kompendium olimpijskie i 19 tematów z pełnego zakresu olimpiady',
        '2 553 fiszki z powtórkami (1 131 oznaczonych jako rdzeń na etap szkolny)',
        'Arkusze próbne na etap szkolny i okręgowy z odpowiedziami i zasadami punktowania',
        'Analiza 100 archiwalnych testów: co wraca najczęściej',
        'Plan nauki do etapu i nowe materiały dochodzące w trakcie sezonu',
        'Wsparcie e-mailem: kontakt.indexlab@gmail.com (odpowiedź do 48 h w dni robocze)',
      ],
      cta: 'Pełny kurs: 20 modułów, 10 plików z arkuszami i odpowiedziami, 2 553 fiszki',
    },
    {
      id: 'afryka',
      nazwa: 'Kurs do Olimpiady Znajomości Afryki',
      cena: '199 zł',
      cenaOpis: 'cena przedsprzedaży',
      dostepDo: '30 czerwca 2027',
      zawartosc: [
        '24 moduły: od geografii i historii po kulturę, religie i lektury olimpijskie',
        '2 458 fiszek z powtórkami (ok. 1 400 oznaczonych jako rdzeń na etap I)',
        '1 090 pytań testowych w formacie etapu I, z wyjaśnieniami',
        'Ściągi i pułapki „łatwo pomylić” do każdego modułu',
        'Wsparcie e-mailem: kontakt.indexlab@gmail.com (odpowiedź do 48 h w dni robocze)',
      ],
      cta: 'Pełny kurs: 24 moduły, 2 458 fiszek i 1 090 pytań testowych',
    },
  ],
};
