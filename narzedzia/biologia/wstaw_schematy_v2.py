#!/usr/bin/env python3
"""Wstawia schematy w stylu v2 do gotowych JSON-ów biologii, bez przebudowy całego przedmiotu
(zbuduj-biologie.py nadpisałby treści dopisane bezpośrednio do JSON). Użycie: python3 narzedzia/biologia/wstaw_schematy_v2.py TYTUŁ..."""
import glob, json, os, runpy, sys
D = os.path.dirname(os.path.abspath(__file__))
PRZEDMIOT = os.environ.get('PRZEDMIOT', 'biologia')
D = os.path.join(D, '..', PRZEDMIOT)
R = os.path.join(D, '..', '..', 'przedmioty', PRZEDMIOT)
src = {}
for f in sorted(glob.glob(os.path.join(D, 'schematy*.py'))):
    for lst in runpy.run_path(f)['S'].values():
        for x in lst:
            src[x['tytul']] = x
for t in sys.argv[1:]:
    x, hit = src[t], 0
    for f in glob.glob(os.path.join(R, '*.json')):
        d = json.load(open(f))
        if not isinstance(d, dict):
            continue
        for p in d.get('poddzialy', []):
            for y in p.get('schematy', []):
                if y['tytul'] != t:
                    continue
                y['svg'] = ' '.join(x['svg'].split())
                y['viewBox'] = x.get('viewBox', '0 0 400 300')
                if x.get('opis'):
                    y['opis'] = x['opis']
                if x['typ'] == 'rysunek':
                    y['znaczniki'] = [{'x': m[0], 'y': m[1], 'lx': m[2], 'ly': m[3], 'n': m[4], 'd': m[5] if len(m) > 5 else ''} for m in x['znaczniki']]
                hit += 1
                with open(f, 'w') as h:
                    h.write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
    print(t, '→', hit)
