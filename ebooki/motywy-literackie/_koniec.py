# Tabele zbiorcze (liczone z treści motywów) + wzorcowe wstępy i zakończenia
import re
s=open('_cale.html').read()
H='<section class="s"><div class="hd">Motywy literackie w pigułce<b>IndexLab</b></div>\n'
mot=[]
for blok in re.split(r'<div class="kar">',s)[1:]:
    nr=re.search(r'Motyw (\d+)',blok).group(1); nazwa=re.search(r'<h1>(.*?)</h1>',blok).group(1)
    tab=blok[:blok.index('</table>')]
    lek=[]
    for t,au in re.findall(r'<tr><td>(.*?)<small>(.*?)</small></td>',tab):
        if t=='Opowiadania': t='Opowiadania (T. Borowski)'
        if t=='Sonety': t='Sonety (M. Sęp Szarzyński)'
        if t.startswith('Mit o') or t.startswith('Mit '): t='Mitologia (J. Parandowski)'
        if t in('Księga Hioba','Księga Koheleta','Hymn o miłości'): t='Biblia'
        lek.append(t)
    mot.append((nr,nazwa,lek))
pol=len(mot)//2
def t1(ms): return '<table class="tab">'+''.join(f'<tr><td>{n} {nz}</td><td>{" · ".join(dict.fromkeys(l))}</td></tr>' for n,nz,l in ms)+'</table>'
a=H+'<h1>Tabela: motyw → lektury</h1><div class="bar"></div>\n<p class="lead">Zestawienie lektur obowiązkowych omówionych przy każdym motywie. Służy do szybkiego doboru argumentów do tematu.</p>\n'+t1(mot[:pol])+'<div class="nr">46</div></section>\n'
a+=H+t1(mot[pol:])+'<div class="nr">47</div></section>\n'
od={}
for n,nz,l in mot:
    for x in dict.fromkeys(l): od.setdefault(x,[]).append(f'{n} {nz}')
lis=sorted(od.items(),key=lambda kv:(-len(kv[1]),kv[0]))
def odm(n): return 'motyw' if n==1 else ('motywy' if 2<=n%10<=4 and not 12<=n%100<=14 else 'motywów')
def t2(xs): return '<table class="tab">'+''.join(f'<tr><td>{k}<small>{len(v)} {odm(len(v))}</small></td><td>{" · ".join(v)}</td></tr>' for k,v in xs)+'</table>'
p2=13
b=H+'<h1>Tabela: lektura → motywy</h1><div class="bar"></div>\n<p class="lead">Lektury uporządkowano według liczby motywów, do których się odnoszą. Utwory z początku listy warto opanować najdokładniej.</p>\n'+t2(lis[:p2])+'<div class="nr">48</div></section>\n'
b+=H+t2(lis[p2:])+'<div class="uw"><b>Wskazówka</b>Pięć lub sześć lektur z górnej części tabeli, opanowanych na poziomie konkretnych scen, pozwala zbudować argumentację do większości tematów maturalnych.</div><div class="nr">49</div></section>\n'
c=H+'''<h1>Wzorcowe wstępy i zakończenia</h1><div class="bar"></div>
<p class="lead">Wstęp powinien wprowadzać problem i kończyć się tezą. Zakończenie powinno potwierdzać tezę i nadawać jej szerszy wymiar. Poniższe przykłady można dostosować do własnych argumentów.</p>
<h2>Temat: Czy bunt może być wyrazem odpowiedzialności?</h2>
<h3>Wstęp</h3><p>Bunt bywa utożsamiany z nieposłuszeństwem i egoizmem jednostki, która stawia własne pragnienia ponad dobro wspólne. Literatura od starożytności przedstawia jednak także bunt innego rodzaju: sprzeciw podjęty w imię innych ludzi lub wartości, których nie można porzucić bez utraty człowieczeństwa. Uważam, że bunt jest wyrazem odpowiedzialności wtedy, gdy buntownik działa na rzecz wartości wyższych niż jego własny interes i gotów jest ponieść konsekwencje swojego wyboru.</p>
<h3>Zakończenie</h3><p>Postawy Prometeusza i Antygony dowodzą, że bunt może być najwyższą formą odpowiedzialności, a historia Raskolnikowa wskazuje, gdzie przebiega jego granica. Bunt pozostaje wartościowy, dopóki służy innym, a traci tę wartość, gdy staje się narzędziem udowodnienia własnej wyjątkowości. To rozróżnienie zachowuje aktualność również dziś, gdy sprzeciw wobec niesprawiedliwości wymaga przede wszystkim odwagi przyjęcia jego kosztów.</p>
<h2>Temat: Czy miłość może zmienić człowieka?</h2>
<h3>Wstęp</h3><p>Miłość jest uczuciem, które angażuje całego człowieka: jego emocje, decyzje i hierarchię wartości. Nie dziwi więc, że literatura tak często ukazuje ją jako siłę zdolną odmienić życie bohatera. Uważam, że miłość rzeczywiście zmienia człowieka, jednak kierunek tej zmiany zależy od tego, czy jest ona zwrócona ku drugiej osobie, czy ku wyobrażeniu o niej.</p>
<h3>Zakończenie</h3><p>Zestawienie losów Raskolnikowa i Wokulskiego potwierdza, że miłość ma moc przemiany, lecz jej skutki zależą od jej charakteru. Miłość ofiarna, opisana w <i>Hymnie o miłości</i>, wyzwala w człowieku dobro, natomiast miłość zbudowana na iluzji prowadzi do rozczarowania i samozniszczenia.</p>
<div class="nr">50</div></section>
'''+H+'''<h2>Temat: Czy cierpienie może mieć sens?</h2>
<h3>Wstęp</h3><p>Cierpienie jest doświadczeniem powszechnym, a zarazem najtrudniejszym do zaakceptowania, ponieważ często dotyka ludzi niewinnych. Pytanie o jego sens towarzyszy literaturze od czasów biblijnych. Uważam, że cierpienie może mieć sens, gdy prowadzi do głębszego zrozumienia siebie i świata, jednak literatura ukazuje również cierpienie pozbawione sensu, wobec którego jedyną właściwą odpowiedzią jest sprzeciw.</p>
<h3>Zakończenie</h3><p>Historie Hioba i podmiotu <i>Trenów</i> pokazują, że cierpienie może prowadzić do dojrzałości, natomiast świadectwo Herlinga-Grudzińskiego przypomina, że istnieje cierpienie zadawane przez człowieka człowiekowi, któremu nie wolno przypisywać sensu. Literatura uczy więc zarówno przyjmowania tego, czego nie można zmienić, jak i sprzeciwu wobec tego, co zmienić należy.</p>
<h2>Uniwersalne formuły</h2>
<table class="tab">
<tr><td>Wprowadzenie tezy</td><td>„Uważam, że…” · „Stawiam tezę, że…” · „Literatura dowodzi, że…”</td></tr>
<tr><td>Przejście do argumentu</td><td>„Potwierdzeniem tej tezy jest postawa…” · „Szczególnie wyraźnie problem ten ukazuje…”</td></tr>
<tr><td>Kontrargument</td><td>„Literatura dostarcza jednak również przykładów…” · „Nie oznacza to jednak, że…”</td></tr>
<tr><td>Kontekst</td><td>„Interpretację tę wspiera…” · „Podobną myśl wyraża…”</td></tr>
<tr><td>Zakończenie</td><td>„Przywołane utwory dowodzą, że…” · „Problem ten zachowuje aktualność, ponieważ…”</td></tr>
</table>
<div class="uw"><b>O IndexLab</b>IndexLab to aplikacja do przygotowania do matury: fiszki z powtórkami, zadania z omówieniem, podcasty i ocena odpowiedzi przez AI. Więcej na indexlab.pl.</div>
<div class="nr">51</div></section>
'''
open('_koniec.html','w').write(a+b+c)
