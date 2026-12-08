# Dane motywów 03–07 → HTML (ten sam układ co 01–02)
H='<section class="s"><div class="hd">Motywy literackie w pigułce<b>IndexLab</b></div>\n'
def motyw(n,kat,nazwa,defin,lektury,konteksty,tezy,pulapki,pokrewne):
    st=6+2*(n-1); nn=f'{n:02d}'
    a=H+f'<div class="kar"><div class="k">Motyw {nn} · {kat}</div><h1>{nazwa}</h1><div class="num">{nn}</div>\n<p class="def">{defin}</p></div>\n<h2>Lektury obowiązkowe: sceny do wykorzystania</h2>\n<table class="tab">\n'
    a+=''.join(f'<tr><td>{t}<small>{au}</small></td><td>{sc}<small>Wniosek: {w}</small></td></tr>\n' for t,au,sc,w in lektury)
    a+=f'</table>\n<div class="nr">{st}</div></section>\n\n'
    b=H+'<h2>Konteksty</h2>\n<ul class="p">\n'+''.join(f'<li><b>{k}:</b> {t}</li>\n' for k,t in konteksty)+'</ul>\n<h2>Przykładowe tezy</h2>\n'
    b+=''.join(f'<div class="teza"><b>Temat: {t}</b>{z}</div>\n' for t,z in tezy)
    b+='<h2>Pułapki</h2>\n<ul class="p">\n'+''.join(f'<li>{p}</li>\n' for p in pulapki)+'</ul>\n'
    b+=f'<div class="uw"><b>Motywy pokrewne</b>{pokrewne}</div>\n<div class="nr">{st+1}</div></section>\n\n'
    return f'<!-- {nn} -->\n'+a+b

M=[]
M.append(motyw(3,'człowiek wobec losu','Cierpienie',
'Doświadczenie bólu fizycznego, psychicznego lub duchowego, które w literaturze pełni funkcję próby: weryfikuje wiarę, wartości i człowieczeństwo bohatera. Kluczowe pytanie brzmi, czy cierpienie ma sens, a jeśli tak, to jaki.',
[('Księga Hioba','Biblia','Bogobojny Hiob traci majątek, dzieci i zdrowie, choć nie zawinił. Odrzuca wyjaśnienia przyjaciół, według których cierpienie jest karą za grzech, i domaga się odpowiedzi od Boga. Ostatecznie przyjmuje, że ludzki rozum nie obejmuje Bożego zamysłu.','cierpienie niezawinione nie musi być karą. Jest próbą wiary i granicą ludzkiego poznania.'),
 ('Treny','J. Kochanowski','Po śmierci Urszulki podmiot liryczny podważa wartości, którym dotąd ufał. W Trenie IX odrzuca Mądrość, która nie uchroniła go przed rozpaczą, a w Trenie XI stwierdza: „Fraszka cnota!”. Ukojenie przynosi dopiero Tren XIX, w którym matka we śnie przypomina mu o rozumnym przyjęciu losu.','cierpienie prowadzi do kryzysu światopoglądowego, ale może zakończyć się dojrzalszą postawą wobec życia.'),
 ('Dziady cz. III','A. Mickiewicz','W Wielkiej Improwizacji Konrad mówi: „Nazywam się Milion — bo za miliony / Kocham i cierpię katusze”. Cierpienie jednostki utożsamia się z cierpieniem narodu pod zaborami.','cierpienie zbiorowe nadaje jednostce poczucie misji, ale może też rodzić pychę.'),
 ('Inny świat','G. Herling-Grudziński','Więźniowie sowieckiego łagru celowo okaleczają się, aby uniknąć zabójczej pracy. Kostylew regularnie przypala sobie rękę w ogniu, co prowadzi go ostatecznie do samobójstwa.','system totalitarny sprowadza człowieka do walki o przetrwanie, w której cierpienie staje się jedyną formą sprzeciwu.'),
 ('Dżuma','A. Camus','Lekarze i ojciec Paneloux obserwują długą agonię synka sędziego Othona. Po tej scenie Paneloux nie potrafi już głosić, że dżuma jest karą za grzechy, a Rieux mówi, że nie zaakceptuje świata, w którym dzieci są torturowane.','cierpienie niewinnych podważa proste wyjaśnienia religijne i skłania do czynnej walki ze złem.')],
[('Filozoficzny','stoicyzm (Seneka, Marek Aureliusz) zaleca przyjmowanie cierpienia ze spokojem jako czegoś, na co człowiek nie ma wpływu. Ten ideał kwestionuje i ostatecznie odzyskuje podmiot <i>Trenów</i>.'),
 ('Religijny','w chrześcijaństwie cierpienie zyskuje sens dzięki męce Chrystusa. Mesjanizm romantyczny przenosi tę myśl na naród, przedstawiając Polskę jako „Chrystusa narodów” (Widzenie księdza Piotra).'),
 ('Historyczny','system łagrów w ZSRR, opisany również w <i>Archipelagu GUŁag</i> Aleksandra Sołżenicyna, potwierdza dokumentarny charakter relacji Herlinga-Grudzińskiego.'),
 ('Kulturowy','motyw Piety, czyli Matki Bożej z ciałem Syna (np. rzeźba Michała Anioła), jako obraz cierpienia rodzicielskiego, bliski doświadczeniu z <i>Trenów</i>.')],
[('Czy cierpienie może mieć sens?','Cierpienie może mieć sens, jeśli prowadzi do głębszego zrozumienia siebie i świata, jak w przypadku Hioba i podmiotu <i>Trenów</i>. Literatura pokazuje jednak także cierpienie bezsensowne, zadawane przez człowieka człowiekowi (<i>Inny świat</i>), wobec którego jedyną odpowiedzią jest sprzeciw.'),
 ('Cierpienie niewinnych','Cierpienie niewinnych jest dla literatury najtrudniejszym pytaniem o porządek świata. Hiob przyjmuje tajemnicę, Rieux wybiera bunt i czynną pomoc.')],
['Hiob nie przeklina Boga. Spiera się z Nim i domaga się wyjaśnienia, ale nie odrzuca wiary. Określanie go mianem bluźniercy jest błędem.',
 'W <i>Trenach</i> kryzys nie kończy się na Trenie XI. Interpretacja cyklu wymaga uwzględnienia Trenu XIX, w którym następuje pocieszenie.',
 'Paneloux nie traci wiary po śmierci dziecka. Zmienia jej rozumienie: w drugim kazaniu mówi o konieczności przyjęcia wszystkiego albo odrzucenia wszystkiego.'],
'Śmierć (04) · Człowiek wobec Boga (14) · Wojna (10) · Bunt (01)'))

M.append(motyw(4,'człowiek wobec losu','Śmierć',
'Kres życia rozumiany dosłownie lub symbolicznie. Literatura przedstawia śmierć jako personifikację, jako doświadczenie żałoby, jako ofiarę za wartości oraz jako punkt, z którego ocenia się całe życie człowieka.',
[('Rozmowa Mistrza Polikarpa ze Śmiercią','autor nieznany, XV w.','Śmierć ukazana jest jako odrażająca kobieca postać z kosą. Mistrz Polikarp, który prosił, by ją zobaczyć, słyszy, że nikt nie uniknie jej władzy, niezależnie od stanu i majątku.','średniowieczna wizja śmierci egalitarnej, która zrównuje wszystkich ludzi i każe myśleć o zbawieniu.'),
 ('Treny','J. Kochanowski','Śmierć dziecka, sprzeczna z naturalnym porządkiem, staje się wydarzeniem, którego nie potrafi objąć renesansowa filozofia harmonii. Tren VII opisuje ubiory Urszulki, które pozostały po niej, jako bolesny ślad nieobecności.','śmierć bliskiej osoby jest doświadczeniem, które przewartościowuje całe życie.'),
 ('Antygona','Sofokles','Antygona wybiera śmierć zamiast porzucenia ciała brata. Następnie giną Hajmon i Eurydyka, a Kreon zostaje sam, świadomy swojej winy.','śmierć jako cena wierności wartościom oraz jako kara spadająca na tego, kto łamie prawa boskie.'),
 ('Zdążyć przed Panem Bogiem','H. Krall','Marek Edelman, uczestnik powstania w getcie warszawskim, po wojnie jako kardiolog walczy o życie chorych. Swoją pracę opisuje jako próbę osłonięcia płomienia świecy, by Pan Bóg nie zdążył go zgasić.','doświadczenie masowej śmierci w czasie Zagłady nadaje szczególną wartość każdemu ludzkiemu życiu.'),
 ('Dżuma','A. Camus','Jean Tarrou, który przez całe życie walczył z karą śmierci i z „dżumą” w człowieku, umiera na chorobę już po jej wygaśnięciu. Rieux czuwa przy nim do końca.','śmierć jest wpisana w ludzki los, ale nie odbiera sensu walce o życie innych.')],
[('Kulturowy','danse macabre, czyli średniowieczny taniec śmierci, w którym śmierć prowadzi przedstawicieli wszystkich stanów. Obraz wspierający interpretację <i>Rozmowy Mistrza Polikarpa</i>.'),
 ('Filozoficzny','Epikur twierdził, że śmierć nas nie dotyczy, ponieważ gdy jesteśmy, nie ma jej, a gdy ona jest, nie ma nas. Ten racjonalny argument zawodzi wobec doświadczenia żałoby (<i>Treny</i>).'),
 ('Historycznoliteracki','barokowy motyw <i>vanitas</i>, czyli marności świata wobec nieuchronności śmierci, oraz łacińska formuła <i>memento mori</i> („pamiętaj o śmierci”).'),
 ('Historyczny','powstanie w getcie warszawskim (1943) jako wybór śmierci z bronią w ręku zamiast śmierci w komorach gazowych.')],
[('Jak świadomość śmierci wpływa na życie człowieka?','Świadomość śmierci skłania do refleksji nad wartościami i hierarchią celów. W średniowieczu prowadzi do troski o zbawienie, w doświadczeniu Edelmana do ratowania każdego życia.'),
 ('Śmierć za wartości','Literatura przedstawia śmierć poniesioną za wartości jako ostateczne potwierdzenie ich znaczenia, jak w przypadku Antygony, która przedkłada obowiązek wobec brata nad własne życie.')],
['Śmierć w <i>Rozmowie Mistrza Polikarpa</i> jest postacią kobiecą. Przedstawianie jej jako „kostuchy w czarnej szacie” bez odwołania do tekstu jest uproszczeniem.',
 'Edelman był jednym z przywódców Żydowskiej Organizacji Bojowej. <i>Zdążyć przed Panem Bogiem</i> jest reportażem opartym na rozmowie z nim, a nie jego autobiografią.',
 'Tarrou umiera, gdy epidemia już wygasa. Ten szczegół podkreśla absurd losu, warto go przywołać precyzyjnie.'],
'Przemijanie (13) · Cierpienie (03) · Poświęcenie (19) · Wojna (10)'))

M.append(motyw(5,'człowiek wobec moralności','Wina i kara',
'Relacja między przekroczeniem norm moralnych lub prawnych a jego konsekwencjami. Kara w literaturze rzadko ogranicza się do wymiaru sprawiedliwości: częściej przybiera postać wyrzutów sumienia, utraty bliskich lub rozpadu osobowości.',
[('Makbet','W. Szekspir','Makbet, podżegany przez żonę, zabija króla Dunkana, a następnie kolejnych rywali. Na uczcie widzi ducha zamordowanego Banka. Lady Makbet w lunatycznym śnie próbuje zmyć z rąk niewidzialną krew.','zbrodnia pociąga za sobą kolejne zbrodnie, a karą jest obłęd i zniszczenie od wewnątrz.'),
 ('Zbrodnia i kara','F. Dostojewski','Po zabójstwie lichwiarki i jej siostry Raskolnikow przeżywa gorączkę, lęk i izolację. Pod wpływem Soni przyznaje się do winy i zostaje zesłany na Syberię, gdzie rozpoczyna się jego duchowa przemiana.','prawdziwą karą są cierpienia sumienia, a przyjęcie kary prawnej otwiera drogę do odkupienia.'),
 ('Dziady cz. II','A. Mickiewicz','Widmo Złego Pana, który za życia zagłodził chłopa, nie może otrzymać pomocy od Guślarza. Ptaki, niegdyś jego poddani, rozszarpują każdy pokarm. Obowiązuje zasada: „Kto nie był ni razu człowiekiem, temu człowiek nic nie pomoże”.','ludowa sprawiedliwość jest bezwzględna: okrucieństwo wobec drugiego człowieka zostaje ukarane po śmierci.'),
 ('Pan Tadeusz','A. Mickiewicz','Jacek Soplica po zabójstwie Stolnika zostaje okrzyknięty zdrajcą. Przez lata jako ksiądz Robak pracuje dla sprawy narodowej, a na łożu śmierci spowiada się Gerwazemu, który mu przebacza.','wina może zostać odkupiona przez pokutę i ofiarną służbę.'),
 ('Antygona','Sofokles','Kreon, karząc Antygonę za pochowanie brata, sam staje się winny złamania praw boskich. Traci syna i żonę, a jego skrucha przychodzi za późno.','pycha władzy prowadzi do winy tragicznej, a kara dosięga także niewinnych bliskich.')],
[('Filozoficzny','Immanuel Kant: „Niebo gwiaździste nade mną, prawo moralne we mnie”. Sumienie jako wewnętrzny sędzia wyjaśnia, dlaczego Raskolnikow i Makbet nie mogą uciec od winy.'),
 ('Antyczny','pojęcie <i>hybris</i> (pychy) i <i>nemezis</i> (odpłaty). Bohater przekraczający granice wyznaczone przez bogów nieuchronnie ponosi karę (Kreon).'),
 ('Biblijny','historia Kaina i Abla jako pierwszy obraz zbrodni i jej konsekwencji: piętno wygnania i niepokoju.'),
 ('Prawny','zasada <i>nullum crimen sine lege</i> (nie ma przestępstwa bez ustawy) zestawiona z literaturą ukazuje, że wina moralna nie pokrywa się z winą prawną.')],
[('Czy można uniknąć kary za winę?','Można uniknąć kary prawnej, lecz nie kary sumienia. Makbet i Raskolnikow pozostają bezkarni wobec prawa przez długi czas, a mimo to wina niszczy ich wewnętrznie.'),
 ('Czy każda wina może zostać odkupiona?','Literatura dopuszcza odkupienie, jeśli towarzyszy mu skrucha i pokuta (Jacek Soplica, Raskolnikow). Wobec okrucieństwa bez skruchy pozostaje jednak bezwzględna (Zły Pan).')],
['Raskolnikow zabija dwie osoby: lichwiarkę Alonę Iwanownę i jej siostrę Lizawietę, która przypadkowo pojawia się w mieszkaniu. Pominięcie drugiej ofiary zubaża interpretację.',
 'W <i>Makbecie</i> to nie Lady Makbet zabija Dunkana. Jest inspiratorką zbrodni, lecz czynu dokonuje Makbet.',
 'Gerwazy przebacza Jackowi Soplicy po jego spowiedzi. Formuła, że Jacek „nie został rozgrzeszony”, jest nieścisła.'],
'Wybory moralne (20) · Władza (09) · Przemiana bohatera (11) · Szaleństwo (12)'))

M.append(motyw(6,'człowiek wobec wspólnoty','Ojczyzna i patriotyzm',
'Więź jednostki z ziemią, językiem, historią i wspólnotą narodową. W literaturze polskiej motyw ten jest szczególnie rozbudowany ze względu na doświadczenie rozbiorów, powstań i okupacji, w których ojczyzna staje się wartością wymagającą ofiary.',
[('Pan Tadeusz','A. Mickiewicz','Inwokacja „Litwo! Ojczyzno moja! ty jesteś jak zdrowie” otwiera poemat jako tęsknotę emigranta za utraconym krajem. Soplicowo ukazane jest jako idealny obraz szlacheckiej Polski.','ojczyzna jako wartość, której znaczenie ujawnia się w pełni dopiero po jej utracie.'),
 ('Dziady cz. III','A. Mickiewicz','W Widzeniu księdza Piotra Polska zostaje przedstawiona jako naród cierpiący i ukrzyżowany na wzór Chrystusa, którego męka ma przynieść wyzwolenie innym narodom. W scenie więziennej młodzi filomaci są prześladowani przez Nowosilcowa.','mesjanistyczna wizja ojczyzny nadaje sens cierpieniu narodu.'),
 ('Wesele','S. Wyspiański','Widmo Wernyhory przekazuje Gospodarzowi złoty róg, który ma poderwać naród do czynu. Jasiek gubi róg, schylając się po czapkę z pawimi piórami, a goście zamierają w chocholim tańcu.','społeczeństwo niezdolne do wspólnego działania marnuje szansę odzyskania niepodległości.'),
 ('Gloria victis','E. Orzeszkowa','O powstaniu styczniowym opowiadają drzewa leśne, świadkowie walki i śmierci powstańców. Szczególne miejsce zajmuje postać Romualda Traugutta, przywódcy powstania.','pamięć o pokonanych jest obowiązkiem wspólnoty, a ich ofiara zachowuje wartość mimo klęski.'),
 ('Przedwiośnie','S. Żeromski','Cezary Baryka przybywa do odrodzonej Polski z wyobrażeniem „szklanych domów”, a zastaje kraj biedny i podzielony. Spory Gajowca i Lulka ukazują konkurencyjne wizje państwa.','patriotyzm po odzyskaniu niepodległości wymaga pracy nad sprawiedliwym państwem, a nie wyłącznie gotowości do walki.')],
[('Historyczny','rozbiory (1772, 1793, 1795) oraz powstania listopadowe (1830–1831) i styczniowe (1863–1864) jako tło literatury romantycznej i pozytywistycznej.'),
 ('Historycznoliteracki','mesjanizm romantyczny i pozytywistyczna koncepcja pracy organicznej jako dwa modele patriotyzmu: patriotyzm ofiary i patriotyzm codziennej pracy.'),
 ('Kulturowy','obrazy Jana Matejki (np. <i>Rejtan</i>, <i>Bitwa pod Grunwaldem</i>), które w okresie zaborów kształtowały pamięć historyczną narodu.'),
 ('Filozoficzny','rozróżnienie patriotyzmu i nacjonalizmu: miłość do własnej wspólnoty nie wymaga wrogości wobec innych.')],
[('Na czym polega patriotyzm?','Literatura ukazuje patriotyzm jako postawę zmienną historycznie: w czasie niewoli wymaga ofiary i walki (<i>Dziady</i>, <i>Gloria victis</i>), w wolnym państwie odpowiedzialnej pracy dla wspólnoty (<i>Przedwiośnie</i>).'),
 ('Ojczyzna jako wartość','Ojczyzna jest dla bohaterów literatury polskiej wartością nadrzędną, której znaczenie najpełniej ujawnia się w chwili utraty, czego dowodzi Inwokacja <i>Pana Tadeusza</i>.')],
['Złoty róg w <i>Weselu</i> otrzymuje Gospodarz, który przekazuje go Jaśkowi. Nie należy przypisywać zgubienia rogu samemu Gospodarzowi.',
 '<i>Gloria victis</i> nie ma jednego narratora-człowieka. Opowieść prowadzą drzewa, co jest kluczowym zabiegiem kompozycyjnym.',
 'Inwokacja <i>Pana Tadeusza</i> odnosi się do Litwy jako części dawnej Rzeczypospolitej, a nie do współczesnego państwa litewskiego.'],
'Wojna (10) · Poświęcenie (19) · Wolność i zniewolenie (15) · Dom (17)'))

M.append(motyw(7,'człowiek wobec wspólnoty','Rodzina',
'Podstawowa wspólnota, w której kształtuje się tożsamość człowieka. Literatura przedstawia rodzinę jako źródło oparcia i wartości, ale również jako miejsce konfliktów pokoleniowych, rywalizacji o majątek i dziedziczenia winy.',
[('Antygona','Sofokles','Antygona przedkłada obowiązek wobec zmarłego brata nad nakaz państwa. Ismena odmawia udziału w pochówku, lecz później pragnie podzielić los siostry. Wcześniej bracia Eteokles i Polinejkes zginęli w walce ze sobą.','więź rodzinna jest dla Antygony wartością świętą, ale ród Labdakidów pozostaje naznaczony tragicznym fatum.'),
 ('Treny','J. Kochanowski','Ojciec opłakuje córkę, a cały dom staje się pusty. Tren VIII mówi o tym, że Urszulka swoim odejściem „wielkie pustki” uczyniła w domu.','rodzina jest fundamentem szczęścia, a utrata jej członka narusza sens codziennego życia.'),
 ('Chłopi, t. I Jesień','W. S. Reymont','Maciej Boryna, najbogatszy gospodarz w Lipcach, żeni się z młodą Jagną i zapisuje jej ziemię. Prowadzi to do konfliktu z synem Antkiem, który jest związany z Jagną uczuciem.','w społeczności wiejskiej rodzina opiera się na ziemi, a spór o nią niszczy więzi między ojcem a synem.'),
 ('Zbrodnia i kara','F. Dostojewski','Sonia Marmieładowa, by utrzymać macochę i rodzeństwo, decyduje się na prostytucję. Jej ojciec, pijący urzędnik, opowiada o tym Raskolnikowowi w karczmie.','poświęcenie dla rodziny może przybrać formę najwyższej ofiary, wymuszonej przez nędzę.'),
 ('Tango','S. Mrożek','W domu Stomila i Eleonory nie obowiązują żadne zasady: babcia gra w karty, a Eleonora otwarcie romansuje z Edkiem. Artur próbuje przywrócić porządek, organizując tradycyjny ślub.','rozpad rodziny jest metaforą kryzysu wartości w kulturze współczesnej.')],
[('Socjologiczny','rodzina jako podstawowa komórka społeczna, w której zachodzi socjalizacja pierwotna, czyli przekazywanie norm i wartości kolejnemu pokoleniu.'),
 ('Biblijny','przypowieść o synu marnotrawnym jako wzór przebaczenia i bezwarunkowej miłości ojcowskiej.'),
 ('Antyczny','fatum ciążące nad rodem Labdakidów (Edyp, Antygona): wina przodków dziedziczona przez potomków.'),
 ('Historycznoliteracki','konflikt pokoleń jako stały motyw literatury, szczególnie wyraźny w okresach przełomu, np. w opozycji romantyków i klasyków lub w <i>Tangu</i>.')],
[('Czy rodzina jest wartością?','Rodzina jest wartością podstawową, co widać w postawie Antygony i Soni, gotowych do najwyższych poświęceń. Literatura ukazuje jednak, że więzi rodzinne mogą zostać zniszczone przez chciwość lub brak wartości (<i>Chłopi</i>, <i>Tango</i>).'),
 ('Konflikt pokoleń','Konflikt pokoleń wynika z odmiennych hierarchii wartości. W <i>Tangu</i> zaskakująco to syn broni tradycji przed rodzicami.')],
['Konflikt Boryny z Antkiem dotyczy zarówno ziemi, jak i Jagny. Sprowadzanie go wyłącznie do kwestii uczuć jest uproszczeniem.',
 'Sonia jest córką Marmieładowa z pierwszego małżeństwa. Utrzymuje Katarzynę Iwanownę, macochę, i jej dzieci.',
 'W <i>Tangu</i> Eleonora jest matką Artura, a Eugenia jego babką. Pomylenie ról postaci osłabia wywód.'],
'Miłość (02) · Dom (17) · Poświęcenie (19) · Śmierć (04)'))
exec(open('_motywy_08_12.py').read())
exec(open('_motywy_13_17.py').read())
exec(open('_motywy_18_20.py').read())
open('_motywy_gen.html','w').write(''.join(M))
