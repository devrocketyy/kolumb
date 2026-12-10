#!/usr/bin/env python3
"""Wstawia rysunki v2 z diagramy_v2.py do JSON-ów geografii (bez przebudowy przedmiotu).
Nazwy i opisy znaczników zostają z JSON, zmieniają się tylko svg i położenie pinów (piny w tej samej kolejności)."""
import glob, json, os, runpy, sys
D = os.path.dirname(os.path.abspath(__file__))
NOWE = runpy.run_path(os.path.join(D, 'diagramy_v2.py'))['NOWE']
tyt = set(sys.argv[1:]) or set(NOWE)
for f in sorted(glob.glob(os.path.join(D, '..', '..', 'przedmioty', 'geografia', '*.json'))):
    d = json.load(open(f)); zm = False
    if not isinstance(d, dict):
        continue
    for p in d.get('poddzialy', []):
        for y in p.get('schematy', []):
            if y['tytul'] in tyt and y['tytul'] in NOWE:
                x = NOWE[y['tytul']]
                assert len(x['piny']) == len(y['znaczniki']), y['tytul']
                y['svg'] = ' '.join(x['svg'].split()); y['viewBox'] = '0 0 400 300'; y['v2'] = True
                for m, (px, py) in zip(y['znaczniki'], x['piny']):
                    m.update(x=round(px), y=round(py), lx=round(px), ly=round(py))
                zm = True; print('✓', y['tytul'])
    if zm:
        with open(f, 'w') as h:
            h.write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
