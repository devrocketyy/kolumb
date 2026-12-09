// Składa ebook.html w PDF (A4). Uruchom: node zbuduj.js
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + __dirname + '/ebook.html'); await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: process.argv[2] || __dirname + '/motywy-literackie-IndexLab.pdf', format: 'A4', printBackground: true, preferCSSPageSize: true });
  await b.close();
  require('child_process').execFileSync('python3', [__dirname + '/dodaj_zakladki.py', process.argv[2] || __dirname + '/motywy-literackie-IndexLab.pdf']); })();
