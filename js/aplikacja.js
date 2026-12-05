// IndexLab — ustawienia aplikacji. Ten plik w repozytorium opisuje aplikację MATURALNĄ (app.indexlab.pl).
// Aplikację z kursami (kursy.indexlab.pl) składa skrypt narzedzia/zbuduj-aplikacje.mjs: kopiuje kod
// i podmienia ten plik na ustawienia z narzedzia/aplikacje/kursy.js. Kod aplikacji pyta tylko o te pola.
export const APL = {
  id: 'matura',
  tryb: 'matura',                 // 'matura' | 'kurs'
  nazwa: 'IndexLab',
  tabelaTresci: 'tresci',         // tabela Supabase z treściami (RLS)
  podpisPrzedmiotu: 'Matura rozszerzona',
  egzamin: 'matura',              // „… do matury”, „Data matury”
  doEgzaminu: 'do matury',
  hasloLogowania: 'Fiszki, zadania i próbne matury<br>w jednym miejscu.',
  wkrotce: 'Pracujemy nad aplikacją do nauki na maturę rozszerzoną z WOS i historii.',
  prognoza: true,                 // karta „Prognoza matury” na ekranie Dziś
  kursy: [],                      // płatne kursy (tryb 'kurs'): [{ id, nazwa, cena, dostepDo, zawartosc: [] }]
};
