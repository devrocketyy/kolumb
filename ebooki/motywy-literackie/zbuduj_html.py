# Składa ebook.html z części: strony wstępne + motywy (dane w _motywy_*.py) + tabele i wstępy.
# Uruchom: python3 zbuduj_html.py && node zbuduj.js
import re
H='<section class="s"><div class="hd">Motywy literackie w pigułce<b>IndexLab</b></div>\n'
GW='<svg class="gw" viewBox="0 0 100 100"><path d="M50 2C50 40 60 50 98 50C60 50 50 60 50 98C50 60 40 50 2 50C40 50 50 40 50 2Z" fill="none" stroke="#f2f2f1" stroke-width=".35"/></svg>'
START=8  # pierwsza strona motywu 01

# Status lektury wg Informatora CKE (od roku szk. 2024/2025)
ST={'c':'lektura · w całości','f':'lektura · fragmenty','sp':'szkoła podstawowa','o':'lista 2018 · do matury 2028','p':'poezja · jako inny utwór'}
STATUS={}
for t in ['Antygona','Makbet','Lalka','Zbrodnia i kara','Wesele','Przedwiośnie','Proszę państwa do gazu','Zdążyć przed Panem Bogiem','Dżuma','Rok 1984','Tango','Dziady cz. III','Skąpiec']: STATUS[t]='c'
for t in ['Inny świat','Chłopi','Potop','Iliada','Lament świętokrzyski','Rozmowa Mistrza Polikarpa ze Śmiercią','Ferdydurke','Księga Hioba','Księga Koheleta']: STATUS[t]='f'
for t in ['Pan Tadeusz','Dziady cz. II']: STATUS[t]='sp'
for t in ['Romeo i Julia','Gloria victis']: STATUS[t]='o'
for t in ['Treny','Bogurodzica','Czego chcesz od nas, Panie','Sonety','Romantyczność']: STATUS[t]='p'
def status(t):
    if t.startswith('Mit'): return 'c'
    return STATUS[t]
def odz(n): return 'motyw' if n==1 else ('motywy' if 2<=n%10<=4 and not 12<=n%100<=14 else 'motywów')

M=[]; DANE=[]
def motyw(n,kat,nazwa,defin,lektury,konteksty,tezy,pulapki,pokrewne):
    DANE.append((n,nazwa,lektury))
    st=START+2*(n-1); nn=f'{n:02d}'
    a=H.replace('<section class="s">',f'<section class="s" id="m{nn}">')+f'<div class="kar"><div class="k">Motyw {nn} · {kat}</div><h1>{nazwa}</h1><div class="num">{nn}</div>\n<p class="def">{defin}</p></div>\n<h2>Lektury: sceny do wykorzystania</h2>\n<table class="tab">\n'
    for t,au,sc,w in lektury:
        k=status(t); a+=f'<tr><td>{t}<small>{au}</small><span class="st {k}">{ST[k]}</span></td><td>{sc}<small>Wniosek: {w}</small></td></tr>\n'
    a+=f'</table>\n<div class="nr">{st}</div></section>\n\n'
    b=H+'<h2>Konteksty</h2>\n<ul class="p">\n'+''.join(f'<li><b>{k}:</b> {t}</li>\n' for k,t in konteksty)+'</ul>\n<h2>Przykładowe tezy</h2>\n'
    b+=''.join(f'<div class="teza"><b>Temat: {t}</b>{z}</div>\n' for t,z in tezy)
    b+='<h2>Pułapki</h2>\n<ul class="p">\n'+''.join(f'<li>{p}</li>\n' for p in pulapki)+'</ul>\n'
    pok=re.sub(r'([^·]+?) \((\d\d)\)',lambda m:f'<a href="#m{m.group(2)}">{m.group(1).strip()} ({m.group(2)})</a>',pokrewne)
    b+=f'<div class="uw"><b>Motywy pokrewne</b>{pok}</div>\n<div class="nr">{st+1}</div></section>\n\n'
    return f'<!-- {nn} -->\n'+a+b

for f in ['_motywy_01_02.py','_motywy_03_07.py','_motywy_08_12.py','_motywy_13_17.py','_motywy_18_20.py']:
    exec(open(f).read())
M.sort(key=lambda x:x[:12]); DANE.sort(key=lambda d:d[0])
NAZWY=[d[1] for d in DANE]
KON=START+40  # pierwsza strona po motywach

okl=f'''<section class="s okl">
{GW}
<div class="t">Motywy<br>literackie<br>w pigułce</div>
<svg class="el" viewBox="0 0 100 70" fill="none" stroke="#f2f2f1" stroke-width=".55"><ellipse cx="50" cy="10" rx="48" ry="8"/><ellipse cx="50" cy="22" rx="48" ry="8"/><ellipse cx="50" cy="34" rx="48" ry="8"/><ellipse cx="50" cy="46" rx="48" ry="8"/><ellipse cx="50" cy="58" rx="48" ry="8"/></svg>
<div class="cyt">„Granice mojego języka oznaczają<br>granice mojego świata.”<br>— Ludwig Wittgenstein</div>
<div class="m">INDEXLAB</div>
</section>
'''
wst=[('Wprowadzenie',3),('Matura z polskiego: co jest sprawdzane',4),('Budowa argumentu',5),('Najczęstsze błędy i zasady oceniania',6),('Lektury i ich status',7)]
spis=H+'<h1>Spis treści</h1><div class="bar"></div>\n<ul class="spis" style="columns:1;margin-bottom:5mm">'+''.join(f'<li><a href="#s{p}"><em></em><span><b>{t}</b></span><i>{p}</i></a></li>' for t,p in wst)+'</ul>\n<ul class="spis">'
spis+=''.join(f'<li><a href="#m{i+1:02d}"><em>{i+1:02d}</em><span>{n}</span><i>{START+2*i}</i></a></li>' for i,n in enumerate(NAZWY))
spis+=f'</ul>\n<ul class="spis" style="columns:1;margin-top:5mm"><li><a href="#tab1"><em></em><span><b>Tabela: motyw → lektury</b></span><i>{KON}</i></a></li><li><a href="#tab2"><em></em><span><b>Tabela: lektura → motywy</b></span><i>{KON+2}</i></a></li><li><a href="#wstepy"><em></em><span><b>Wzorcowe wstępy i zakończenia</b></span><i>{KON+5}</i></a></li><li><a href="#co-dalej"><em></em><span><b>Co dalej?</b></span><i>{KON+7}</i></a></li></ul>\n<div class="nr">2</div></section>\n'

front=open('_wstep.html').read()
for p in range(3,8): front=front.replace('{H}',H.replace('class="s"',f'class="s" id="s{p}"'),1)
# tabele
def t1(ms): return '<table class="tab">'+''.join(f'<tr><td>{n:02d} {nz}</td><td>{" · ".join(dict.fromkeys(l[0] for l in L))}</td></tr>' for n,nz,L in ms)+'</table>'
tab=H.replace('class="s"','class="s" id="tab1"')+'<h1>Tabela: motyw → lektury</h1><div class="bar"></div>\n<p class="lead">Zestawienie utworów omówionych przy każdym motywie. Służy do szybkiego doboru argumentów do tematu.</p>\n'+t1(DANE[:10])+f'<div class="nr">{KON}</div></section>\n'
tab+=H+t1(DANE[10:])+f'<div class="nr">{KON+1}</div></section>\n'
od={}
for n,nz,L in DANE:
    for t in dict.fromkeys(l[0] for l in L): od.setdefault(t,[]).append(f'{n:02d} {nz}')
lis=sorted(od.items(),key=lambda kv:(-len(kv[1]),kv[0]))
def t2(xs): return '<table class="tab mini">'+''.join(f'<tr><td>{k}<small>{len(v)} {odz(len(v))}</small><span class="st {status(k)}">{ST[status(k)]}</span></td><td>{" · ".join(v)}</td></tr>' for k,v in xs)+'</table>'
k=(len(lis)+2)//3; czesci=[lis[:k],lis[k:2*k],lis[2*k:]]
for i,cz in enumerate(czesci):
    tab+=(H.replace('class="s"','class="s" id="tab2"') if i==0 else H)+('<h1>Tabela: lektura → motywy</h1><div class="bar"></div>\n<p class="lead">Utwory uporządkowano według liczby motywów, do których się odnoszą. Lektury z początku zestawienia warto opanować najdokładniej.</p>\n' if i==0 else '')+t2(cz)+('<div class="uw"><b>Wskazówka</b>Pięć lub sześć lektur z górnej części zestawienia, opanowanych na poziomie konkretnych scen, pozwala zbudować argumentację do większości tematów.</div>' if i==2 else '')+f'<div class="nr">{KON+2+i}</div></section>\n'
kon=open('_wstepy_zakonczenia.html').read().replace('{H}',H.replace('class="s"','class="s" id="wstepy"'),1).replace('{P1}',str(KON+5)).replace('{P2}',str(KON+6))
html='<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><title>Motywy literackie w pigułce — IndexLab</title><link rel="stylesheet" href="styl.css"></head><body>\n'+okl+spis+front.replace('{H}',H)+''.join(M)+tab+kon.replace('{H}',H)+open('_co_dalej.html').read().replace('{P}',str(KON+7))+'</body></html>\n'
open('ebook.html','w').write(html)
import json
zak=[['Spis treści',2,[]],['Wprowadzenie',3,[[t,p,[]] for t,p in wst]],['Motywy',START,[[f'{i+1:02d} {n}',START+2*i,[]] for i,n in enumerate(NAZWY)]],['Tabela: motyw → lektury',KON,[]],['Tabela: lektura → motywy',KON+2,[]],['Wzorcowe wstępy i zakończenia',KON+5,[]],['Co dalej?',KON+7,[]]]
json.dump(zak,open('_zakladki.json','w'),ensure_ascii=False)
print('strony:',html.count('<section'))
