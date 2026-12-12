#!/usr/bin/env node
// IndexLab Kursy — wgrywa treści kursu do Supabase (tabela kurs_tresci) i PDF-y do prywatnego kubła Storage „kursy”.
//
//   SUPABASE_URL=https://xxx.supabase.co SUPABASE_SERVICE_ROLE_KEY=… \
//     node narzedzia/kursy/wgraj-kurs.mjs <folder z kurs_tresci.json> [folder z PDF-ami]
//
// Folder PDF-ów ma układ jak ścieżki w Storage, np. owopc/moduly/00.pdf, owopc/arkusze/szkolny-1.pdf.
// Klucz serwisowy podawaj tylko w zmiennej środowiskowej. Treści i PDF-y trzymaj POZA repozytorium (jest publiczne).
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { join, relative } from 'node:path';

const [dir, pdfDir] = process.argv.slice(2);
if (!dir) { console.error('Użycie: node narzedzia/kursy/wgraj-kurs.mjs <folder z kurs_tresci.json> [folder z PDF-ami]'); process.exit(1); }
const URL_ = (process.env.SUPABASE_URL || '').replace(/\/+$/, '');
const KEY = process.env.SUPABASE_SERVICE_ROLE_KEY || '';
if (!URL_ || !KEY) { console.error('Ustaw SUPABASE_URL i SUPABASE_SERVICE_ROLE_KEY.'); process.exit(1); }
const H = { apikey: KEY, Authorization: `Bearer ${KEY}` };

const rows = JSON.parse(readFileSync(join(dir, 'kurs_tresci.json'), 'utf8'));
const now = new Date().toISOString();
for (let i = 0; i < rows.length; i += 5) {
  const res = await fetch(`${URL_}/rest/v1/kurs_tresci`, {
    method: 'POST',
    headers: { ...H, 'Content-Type': 'application/json', Prefer: 'resolution=merge-duplicates,return=minimal' },
    body: JSON.stringify(rows.slice(i, i + 5).map((r) => ({ ...r, updated_at: now }))),
  });
  if (!res.ok) { console.error(`Błąd ${res.status}: ${await res.text()}`); process.exit(1); }
}
const kursy = [...new Set(rows.map((r) => r.kurs))].filter((k) => k !== 'wspolne'); // „wspolne” (index.json) nie jest kursem
for (const k of kursy) { // pliki usunięte z kursu znikają z bazy
  const lista = rows.filter((r) => r.kurs === k).map((r) => `"${r.plik}"`).join(',');
  await fetch(`${URL_}/rest/v1/kurs_tresci?kurs=eq.${k}&plik=not.in.(${encodeURIComponent(lista)})`, { method: 'DELETE', headers: H });
}
console.log(`Treści: ${rows.length} plików (${kursy.join(', ')}).`);

if (pdfDir) {
  const pliki = [];
  const chodz = (d) => readdirSync(d).forEach((f) => { const p = join(d, f); statSync(p).isDirectory() ? chodz(p) : f.endsWith('.pdf') && pliki.push(p); });
  chodz(pdfDir);
  for (const p of pliki) {
    const sciezka = relative(pdfDir, p).split('\\').join('/');
    const mb = statSync(p).size / 1e6;
    if (mb > 45) { console.error(`Pomijam ${sciezka}: ${mb.toFixed(1)} MB (limit 50 MB — skompresuj).`); continue; }
    const res = await fetch(`${URL_}/storage/v1/object/kursy/${sciezka}`, {
      method: 'POST', headers: { ...H, 'Content-Type': 'application/pdf', 'x-upsert': 'true' }, body: readFileSync(p),
    });
    console.log(`${res.ok ? 'OK ' : `BŁĄD ${res.status}`} ${sciezka} (${mb.toFixed(1)} MB)`);
  }
}
