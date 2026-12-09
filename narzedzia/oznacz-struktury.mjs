#!/usr/bin/env node
// Oznacza na rysunkach schematów kształt pod każdym znacznikiem jako klikalną strukturę (atrybut data-z = numer znacznika).
// Dzięki temu w „Ucz się” podświetla się cały element, a w „Wskaż” dotyka się struktury, nie kropki.
// Kształt wybierany geometrycznie w przeglądarce: najmniejszy kształt, który zawiera punkt znacznika (wnętrze lub kontur).
// Pomijane: kształty za małe (< MIN pole) i wskazane przez dwa znaczniki — tam zostaje kropka.
// Idempotentny: rysunki, które mają już data-z, są pomijane. Użycie: node narzedzia/oznacz-struktury.mjs [przedmiot...]
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const MIN = 120;
const TAG = /<(path|ellipse|circle|rect|polygon|polyline|line)\b/g;
const przedmioty = process.argv.slice(2).length ? process.argv.slice(2) : ['biologia', 'chemia', 'geografia'];
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 800, height: 600 } });
await p.setContent('<svg id="s" width="800" height="600"></svg>');
let ile = 0, oznaczone = 0, kropki = 0;
for (const sid of przedmioty) {
  const dir = path.join(ROOT, 'przedmioty', sid);
  for (const f of fs.readdirSync(dir).filter((n) => n.endsWith('.json'))) {
    const plik = path.join(dir, f);
    const d = JSON.parse(fs.readFileSync(plik, 'utf8'));
    if (!d || !Array.isArray(d.poddzialy)) continue;
    let zmiana = false;
    for (const u of d.poddzialy) for (const x of u.schematy || []) {
      if (x.typ !== 'rysunek' || !x.svg || x.svg.includes('data-z=')) continue;
      ile++;
      const wybor = await p.evaluate(({ svg, vb, zn, MIN }) => {
        const s = document.getElementById('s');
        s.setAttribute('viewBox', vb);
        s.innerHTML = svg;
        const ksz = [...s.querySelectorAll('path,ellipse,circle,rect,polygon,polyline,line')];
        const sm = s.getScreenCTM();
        return zn.map((m) => {
          let best = -1, area = Infinity;
          ksz.forEach((el, k) => {
            const bb = el.getBBox();
            const a = Math.max(bb.width, 1) * Math.max(bb.height, 1);
            if (a >= area) return;
            const inv = el.getScreenCTM().inverse();
            for (const [dx, dy] of [[0, 0], [2, 0], [-2, 0], [0, 2], [0, -2]]) {
              const sp = new DOMPoint(m.x + dx, m.y + dy).matrixTransform(sm).matrixTransform(inv);
              const filled = getComputedStyle(el).fill !== 'none' && el.isPointInFill(sp);
              if (filled || el.isPointInStroke(sp)) { best = k; area = a; break; }
            }
          });
          return area >= MIN ? best : -1;
        });
      }, { svg: x.svg, vb: x.viewBox || '0 0 400 300', zn: x.znaczniki, MIN });
      const licz = {};
      wybor.forEach((k) => { if (k >= 0) licz[k] = (licz[k] || 0) + 1; });
      const mapa = {};
      wybor.forEach((k, i) => { if (k >= 0 && licz[k] === 1) mapa[k] = i; });
      let n = -1;
      x.svg = x.svg.replace(TAG, (t) => { n++; return n in mapa ? `${t} data-z="${mapa[n]}"` : t; });
      oznaczone += Object.keys(mapa).length; kropki += x.znaczniki.length - Object.keys(mapa).length;
      zmiana = true;
    }
    if (zmiana) fs.writeFileSync(plik, JSON.stringify(d, null, 1) + '\n');
  }
}
await b.close();
console.log(`rysunków: ${ile}, struktur oznaczonych: ${oznaczone}, zostało kropek: ${kropki}`);
