#!/usr/bin/env node
// IndexLab — składa aplikację z jednego kodu.
//   node narzedzia/zbuduj-aplikacje.mjs kursy   → folder _kursy/ (kursy.indexlab.pl, hosting: Netlify)
// Aplikacji maturalnej (app.indexlab.pl) ten skrypt nie dotyka — buduje ją .github/workflows/pages.yml.
//
// Zasada bezpieczeństwa: do _kursy NIE trafia katalog przedmioty/ ani żadne treści kursów.
// Treści kursu aplikacja czyta z Supabase (tabela kurs_tresci + kubeł Storage „kursy”, RLS).
import { cpSync, mkdirSync, rmSync, readFileSync, writeFileSync, existsSync } from 'node:fs';
import { execSync } from 'node:child_process';
import { join } from 'node:path';

const ROOT = new URL('..', import.meta.url).pathname;
const nazwa = process.argv[2];
if (nazwa !== 'kursy') { console.error('Użycie: node narzedzia/zbuduj-aplikacje.mjs kursy'); process.exit(1); }

const OUT = join(ROOT, '_kursy');
const SRC = join(ROOT, 'narzedzia/aplikacje', nazwa);
rmSync(OUT, { recursive: true, force: true });
mkdirSync(OUT);
for (const x of ['index.html', 'manifest.webmanifest', 'sw.js', '.nojekyll', 'css', 'js', 'fonty', 'prawne', 'robots.txt']) {
  if (existsSync(join(ROOT, x))) cpSync(join(ROOT, x), join(OUT, x), { recursive: true });
}
cpSync(join(SRC, 'ikony'), join(OUT, 'ikony'), { recursive: true });
cpSync(join(ROOT, 'ikony/logo'), join(OUT, 'ikony/logo'), { recursive: true });
cpSync(join(SRC, 'kursy.css'), join(OUT, 'css/kursy.css'));
cpSync(join(ROOT, 'narzedzia/aplikacje/kursy.js'), join(OUT, 'js/aplikacja.js'));

const edytuj = (plik, f) => { const p = join(OUT, plik); writeFileSync(p, f(readFileSync(p, 'utf8'))); };

edytuj('index.html', (h) => {
  const out = h
    .replace('<title>IndexLab</title>', '<title>IndexLab Kursy</title>')
    .replace(/<meta name="description"[^>]*>/, '<meta name="description" content="IndexLab Kursy — kursy olimpijskie: moduły, fiszki z powtórkami i arkusze próbne. Działa offline.">')
    .replace('<meta name="theme-color" content="#F1F2F1">', '<meta name="theme-color" content="#1B2F5E">')
    .replace('content="IndexLab">', 'content="IndexLab Kursy">')
    .replace('<link rel="stylesheet" href="css/nowy.css">', '<link rel="stylesheet" href="css/nowy.css">\n  <link rel="stylesheet" href="css/kursy.css">')
    // zakładka „Matura” → „Moduły”, bez „Aktualności”
    .replace(/<a href="#\/matura" data-tab="matura">[\s\S]*?<span>Matura<\/span>/, '<a href="#/moduly" data-tab="matura">\n      <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H10l2 2h6.5A1.5 1.5 0 0 1 20 7.5v11a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 18.5z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>\n      <span>Moduły</span>')
    .replace(/\s*<a href="#\/aktualnosci" data-tab="news">[\s\S]*?<\/a>/, '');
  if (!out.includes('#/moduly') || out.includes('#/aktualnosci')) throw new Error('Nie udało się podmienić zakładek w index.html');
  return out;
});

edytuj('manifest.webmanifest', (m) => {
  const j = JSON.parse(m);
  Object.assign(j, { name: 'IndexLab Kursy', short_name: 'IL Kursy', description: 'Kursy olimpijskie IndexLab: moduły, fiszki z powtórkami i arkusze próbne.', theme_color: '#1B2F5E' });
  return JSON.stringify(j, null, 2) + '\n';
});

// Ekran „Wkrótce” w aplikacji kursowej: true = ukryta (jak matura), false = widoczna dla wszystkich (bez klucza).
// Wyszukiwarki i tak jej nie indeksują (nagłówek noindex niżej).
const KURSY_UKRYTE = true;
// Osobny klucz wejścia do aplikacji kursowej (w repo tylko skrót SHA-256; sam klucz zna właściciel).
const KURSY_KLUCZ_SHA256 = 'beda938b3166e1e4197a9a3cf0450d59c60c27b8d28047dbfcf424c09f196f69';
edytuj('js/config.js', (c) => {
  const out = c.replace(/(export const PRYWATNE = \{\s*wlaczone: )(true|false)/, `$1${KURSY_UKRYTE}`)
    .replace(/kluczSha256: '[0-9a-f]{64}'/, `kluczSha256: '${KURSY_KLUCZ_SHA256}'`);
  if (!/export const PRYWATNE = \{\s*wlaczone: (true|false)/.test(out)) throw new Error('Nie znaleziono PRYWATNE w js/config.js');
  return out;
});

let wersja = process.env.COMMIT_REF || '';
try { wersja ||= execSync('git rev-parse HEAD', { cwd: ROOT }).toString().trim(); } catch { /* bez gita */ }
edytuj('sw.js', (s) => s.replace("'indexlab-__BUILD__'", `'indexlab-kursy-${(wersja || String(Date.now())).slice(0, 8)}'`).replace("  'css/nowy.css',", "  'css/nowy.css',\n  'css/kursy.css',").replace("  'przedmioty/index.json',\n", ''));

// Netlify: nagłówki (bez indeksowania do premiery, świeży service worker).
writeFileSync(join(OUT, '_headers'), `/*\n  X-Robots-Tag: noindex, nofollow\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n/sw.js\n  Cache-Control: no-cache\n`);

// GitHub Pages (repo devrocketyy/indexlab-kursy): domena i — do premiery — noindex w samej stronie (Pages nie obsługuje nagłówków).
writeFileSync(join(OUT, 'CNAME'), 'kursy.indexlab.pl\n');
writeFileSync(join(OUT, '.nojekyll'), '');
if (KURSY_UKRYTE) edytuj('index.html', (h) => h.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n  <meta name="robots" content="noindex, nofollow">'));
writeFileSync(join(OUT, 'robots.txt'), KURSY_UKRYTE ? 'User-agent: *\nDisallow: /\n' : 'User-agent: *\nAllow: /\n');

if (existsSync(join(OUT, 'przedmioty'))) throw new Error('Błąd: treści przedmiotów nie mogą trafić do aplikacji kursowej.');
console.log('Gotowe: _kursy/ (IndexLab Kursy)');
