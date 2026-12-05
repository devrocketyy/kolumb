/* Kalkulator punktów rekrutacyjnych — dane (rekrutacja 2027/2028).
   Każdy kierunek przepisany ręcznie z uchwały uczelni; link w polu `zrodlo`.
   Tryby wyniku: P = tylko podstawa, R = tylko rozszerzenie, PR = max(0,6·P; R),
   PR1 = max(P; R), PWR = max(P; P+1,5R; 2,5R) (Politechnika Wrocławska).
   Przedmiot zapisany jako 'mat~0.7' = max(0,7·P; R) tylko dla tego przedmiotu.
   progi: [rok rekrutacji, próg (wynik ostatniej przyjętej osoby), kandydaci, miejsca] — z oficjalnych zestawień uczelni.
   suma: 'suma' = Σ waga·wynik; 'srednia' = Σ waga·wynik / Σ wag (0–100); 'procent' = Σ waga%·wynik / 100. */
window.KALK = {
  stan: '5 grudnia 2026',
  przedmioty: [
    ['pol','Język polski'],['mat','Matematyka'],['ang','Język angielski'],['obcy2','Drugi język obcy'],
    ['bio','Biologia'],['chem','Chemia'],['fiz','Fizyka'],['inf','Informatyka'],
    ['his','Historia'],['wos','WOS'],['geo','Geografia'],['filoz','Filozofia'],['lac','Język łaciński'],
    ['biz','Biznes i zarządzanie'],['hsz','Historia sztuki'],['hmu','Historia muzyki'],['gre','Język grecki']
  ],
  uczelnie: [
  { id:'uw', nazwa:'Uniwersytet Warszawski', skrot:'UW',
    zrodlo:'https://rekrutacja.uw.edu.pl/files/pdf/Zal_1_uchwala_278_rekrutacja_2027-28.pdf',
    akt:'Uchwała nr 278 Senatu UW z 20.05.2026, zał. 1', skala:'0–100 pkt', max:100,
    progiZrodlo:'https://rekrutacja.uw.edu.pl/statystyki-rekrutacyjne/',
    kierunki:[
      {n:'Prawo', progi:[[2022,73.6],[2023,74.33],[2024,74.5],[2025,74],[2026,80.1]], suma:'procent', rozne:true, prog:60, s:386, sk:[
        {w:15,t:'PR',p:['pol']},{w:15,t:'PR',p:['mat']},{w:10,t:'PR',p:['ang','obcy2']},
        {w:30,t:'R',p:['bio','chem','filoz','fiz','geo','his','inf','lac','wos','obcy2']},
        {w:30,t:'R',p:['bio','chem','filoz','fiz','geo','his','inf','lac','wos']}]},
      {n:'Psychologia', progi:[[2022,77.7],[2023,79.25],[2024,80.2],[2025,80.1],[2026,80.75]], suma:'procent', rozne:true, prog:50, s:398, sk:[
        {w:25,t:'PR',p:['pol']},{w:25,t:'PR',p:['mat']},{w:25,t:'PR',p:['ang','obcy2']},
        {w:25,t:'R',p:['obcy2','bio','chem','filoz','fiz','geo','his','inf','wos','lac']}]},
      {n:'Informatyka', progi:[[2022,92.25],[2023,93.65],[2024,91.14],[2025,90.36],[2026,91.1]], suma:'procent', rozne:false, prog:55, s:228, sk:[
        {w:5,t:'PR',p:['pol']},{w:15,t:'R',p:['mat']},{w:10,t:'PR',p:['ang','obcy2']},
        {w:50,t:'R',p:['mat','inf']},
        {w:20,t:'R',p:['pol','mat','ang','obcy2','bio','chem','fiz','inf','his','wos','geo','filoz','lac','biz','hsz','hmu','gre']}]},
      {n:'Stosunki międzynarodowe', progi:[[2022,74.08],[2023,73.55],[2024,73.97],[2025,75.66],[2026,77.75]], suma:'procent', rozne:true, prog:50, s:436, sk:[
        {w:25,t:'PR',p:['pol']},{w:20,t:'PR',p:['mat']},{w:20,t:'PR',p:['ang','obcy2']},
        {w:35,t:'R',p:['obcy2','his','wos','geo','filoz','lac','bio','chem','fiz','inf']}]},
      {n:'Finanse, biznes i rachunkowość', progi:[[2024,71],[2025,73],[2026,76]], suma:'procent', rozne:true, prog:50, s:172, sk:[
        {w:10,t:'PR',p:['pol']},{w:40,t:'PR',p:['mat']},{w:30,t:'PR',p:['ang','obcy2']},
        {w:20,t:'R',p:['bio','chem','filoz','fiz','geo','his','inf','obcy2','wos','biz']}]},
      {n:'Administracja', progi:[[2022,50.02],[2023,50.2],[2024,52.35],[2025,54.68],[2026,61.67]], suma:'procent', rozne:true, prog:50, s:25, sk:[
        {w:35,t:'PR',p:['pol']},{w:15,t:'PR',p:['mat']},{w:25,t:'PR',p:['ang','obcy2']},
        {w:25,t:'R',p:['bio','chem','filoz','fiz','geo','his','inf','lac','wos','obcy2','biz','hsz','hmu']}]},
      {n:'Biotechnologia', progi:[[2022,67.5],[2023,71.67],[2024,68.61],[2025,60.96],[2026,64.54]], suma:'procent', rozne:true, prog:50, s:81, sk:[
        {w:10,t:'PR',p:['pol']},{w:15,t:'PR',p:['mat'],wolny:true},{w:10,t:'PR',p:['ang','obcy2']},
        {w:35,t:'R',p:['bio']},{w:30,t:'R',p:['chem','fiz','inf','mat~0.6']}]},
      {n:'Dziennikarstwo i medioznawstwo', progi:[[2022,64.88],[2023,65.5],[2024,69.2],[2025,66],[2026,71.03]], suma:'procent', rozne:true, prog:50, s:99, sk:[
        {w:35,t:'PR',p:['pol']},{w:15,t:'PR',p:['mat']},{w:20,t:'PR',p:['ang','obcy2']},
        {w:30,t:'R',p:['his','wos','geo','inf','filoz']}]},
      {n:'Bezpieczeństwo wewnętrzne', progi:[[2022,56.68],[2023,56.97],[2024,58.59],[2025,59.25],[2026,65.096]], suma:'procent', rozne:true, prog:50, s:65, sk:[
        {w:25,t:'PR',p:['pol']},{w:20,t:'PR',p:['mat']},{w:20,t:'PR',p:['ang','obcy2']},{w:35,t:'R',p:['obcy2','his','wos','geo','filoz','lac','bio','chem','fiz','inf']}]},
      {n:'Biologia', progi:[[2022,57.08],[2023,63.14],[2024,62.47],[2025,56.07],[2026,58.62]], suma:'procent', rozne:true, prog:50, s:78, sk:[
        {w:10,t:'PR',p:['pol']},{w:15,t:'PR',p:['mat'],wolny:true},{w:10,t:'PR',p:['ang','obcy2']},{w:35,t:'R',p:['bio']},{w:30,t:'R',p:['chem','fiz','inf','mat~0.6']}]},
      {n:'Chemia', progi:[[2022,50.54],[2023,50.58],[2024,50.96],[2025,50.7],[2026,50.179]], suma:'procent', rozne:true, prog:50, s:87, sk:[
        {w:10,t:'PR',p:['pol']},{w:20,t:'PR',p:['mat'],wolny:true},{w:30,t:'PR',p:['ang','obcy2']},{w:40,t:'R',p:['chem','bio','inf','fiz','mat']}]},
      {n:'Fizyka', progi:[[2022,67],[2023,69.34],[2024,74.05],[2025,79.11],[2026,81.04]], suma:'procent', rozne:false, prog:65, s:177, sk:[
        {w:5,t:'PR',p:['pol']},{w:45,t:'R',p:['mat']},{w:5,t:'PR',p:['ang','obcy2']},{w:40,t:'R',p:['mat','fiz','inf','chem']},{w:5,t:'R',p:['fiz']}]},
      {n:'Historia', progi:[[2022,57.22],[2023,50.4],[2024,50.31],[2025,50.52],[2026,62.4]], suma:'procent', rozne:true, prog:50, s:203, sk:[
        {w:10,t:'PR',p:['pol']},{w:15,t:'PR',p:['mat']},{w:15,t:'PR',p:['ang','obcy2']},{w:60,t:'R',p:['his','lac','hsz','hmu','gre']}]},
      {n:'Kognitywistyka', progi:[[2022,67.13],[2023,70.92],[2024,67.2],[2025,65.35],[2026,67.94]], suma:'procent', rozne:true, prog:50, s:236, sk:[
        {w:20,t:'PR',p:['pol']},{w:35,t:'PR',p:['mat'],wolny:true},{w:15,t:'PR',p:['ang','obcy2']},{w:15,t:'R',p:['bio','chem','filoz','fiz','inf','mat']},{w:15,t:'R',p:['bio','chem','filoz','fiz','inf']}]},
      {n:'Matematyka', progi:[[2022,84.8],[2023,86.1],[2024,79.79],[2025,80.35],[2026,86.11]], suma:'procent', rozne:false, prog:55, s:321, sk:[
        {w:5,t:'PR',p:['pol']},{w:65,t:'R',p:['mat']},{w:10,t:'PR',p:['ang','obcy2']},{w:20,t:'R',p:['pol','mat','ang','obcy2','bio','chem','fiz','inf','his','wos','geo','filoz','lac','biz','hsz','hmu','gre']}]}
    ]},
  { id:'uj', nazwa:'Uniwersytet Jagielloński', skrot:'UJ',
    zrodlo:'https://bip.uj.edu.pl/documents/1384597/161027656/zal5uchw62.pdf',
    akt:'Uchwała nr 62/V/2026 Senatu UJ, zał. 1 (§ 14) i zał. 5', skala:'0–100 pkt', max:100,
    uwaga:'Liczy się tylko poziom rozszerzony.',
    kierunki:[
      {n:'Prawo', suma:'srednia', rozne:true, sk:[
        {w:35,t:'R',p:['his','pol','mat','wos']},{w:35,t:'R',p:['his','pol','mat','wos']},
        {w:30,t:'R',p:['ang','obcy2','lac']}]},
      {n:'Psychologia', suma:'srednia', rozne:true, sk:[
        {w:2,t:'R',p:['bio','chem','fiz','filoz','geo','his','inf','pol','mat','wos']},
        {w:2,t:'R',p:['bio','chem','fiz','filoz','geo','his','inf','pol','mat','wos']},
        {w:1,t:'R',p:['ang']}]},
      {n:'Kierunek lekarski', suma:'srednia', rozne:true, sk:[
        {w:1,t:'R',p:['bio','chem','mat']},{w:1,t:'R',p:['bio','chem','mat']}],
        wym:[['bio',60],['chem',60]]},
      {n:'Informatyka', suma:'srednia', rozne:true, sk:[{w:1,t:'R',p:['inf','mat']}]},
      {n:'Ekonomia', suma:'srednia', rozne:true, sk:[
        {w:1,t:'R',p:['bio','biz','chem','fiz','filoz','geo','his','hmu','hsz','inf','ang','obcy2','lac','pol','mat','wos']},{w:1,t:'R',p:['bio','biz','chem','fiz','filoz','geo','his','hmu','hsz','inf','ang','obcy2','lac','pol','mat','wos']}]},
      {n:'Finanse, bankowość, ubezpieczenia', suma:'srednia', rozne:true, sk:[
        {w:1,t:'R',p:['bio','biz','chem','fiz','filoz','geo','his','hmu','hsz','inf','ang','obcy2','lac','pol','mat','wos']},{w:1,t:'R',p:['bio','biz','chem','fiz','filoz','geo','his','hmu','hsz','inf','ang','obcy2','lac','pol','mat','wos']}]},
      {n:'Zarządzanie – firmą, personelem, międzynarodowe', suma:'srednia', rozne:true, sk:[
        {w:1,t:'R',p:['bio','biz','chem','fiz','filoz','geo','his','hmu','hsz','inf','ang','obcy2','lac','pol','mat','wos']},{w:1,t:'R',p:['bio','biz','chem','fiz','filoz','geo','his','hmu','hsz','inf','ang','obcy2','lac','pol','mat','wos']}]},
      {n:'Dziennikarstwo i komunikacja społeczna', suma:'srednia', rozne:true, sk:[
        {w:1,t:'R',p:['bio','chem','fiz','filoz','geo','his','hmu','hsz','inf','ang','obcy2','lac','pol','mat','wos']},{w:1,t:'R',p:['bio','chem','fiz','filoz','geo','his','hmu','hsz','inf','ang','obcy2','lac','pol','mat','wos']}]},
      {n:'Psychologia (Wydz. Zarządzania i KS, profil praktyczny)', suma:'srednia', rozne:true, sk:[
        {w:1,t:'R',p:['bio','chem','fiz','filoz','geo','his','pol','mat','wos']},{w:1,t:'R',p:['bio','chem','fiz','filoz','geo','his','pol','mat','wos']}]},
      {n:'Biotechnologia', suma:'srednia', rozne:true, sk:[
        {w:1,t:'R',p:['bio','chem','fiz','mat']},{w:1,t:'R',p:['bio','chem','fiz','mat']}]},
      {n:'Biochemia', suma:'srednia', rozne:true, sk:[
        {w:1,t:'R',p:['bio','chem','fiz','mat']},{w:1,t:'R',p:['bio','chem','fiz','mat']}]},
      {n:'Chemia', suma:'srednia', rozne:true, sk:[
        {w:1,t:'R',p:['bio','chem','fiz','geo','inf','mat']},{w:1,t:'R',p:['bio','chem','fiz','geo','inf','mat']}]},
      {n:'Biologia', suma:'suma', W:3, rozne:true, sk:[
        {w:1,t:'W',p:['bio:0:2']},{w:1,t:'W',p:['chem:0:1','fiz:0:1','geo:0:1','inf:0:1','ang:0:1','obcy2:0:1','mat:0:1']}]},
      {n:'Filologia angielska', suma:'suma', W:7, rozne:true, sk:[
        {w:1,t:'W',p:['ang:0:4']},{w:1,t:'W',p:['obcy2:0:2','lac:0:2','pol:0:3']}]},
      {n:'Farmacja', suma:'srednia', rozne:true, wym:[['chem',30]], sk:[
        {w:1,t:'R',p:['chem']},{w:1,t:'R',p:['bio','fiz','mat']}]},
      {n:'Analityka medyczna', suma:'srednia', rozne:true, wym:[['chem',30]], sk:[
        {w:1,t:'R',p:['chem']},{w:1,t:'R',p:['bio','fiz','mat']}]},
      {n:'Kierunek lekarsko-dentystyczny', suma:'srednia', rozne:true, wym:[['bio',60],['chem',60]], sk:[
        {w:1,t:'R',p:['bio']},{w:1,t:'R',p:['chem']}]}
    ]},
  { id:'agh', nazwa:'AGH w Krakowie', skrot:'AGH',
    zrodlo:'https://rekrutacja.agh.edu.pl/wp-content/uploads/2026/06/uchwala_2027_2028_warunki_rekrutacji.pdf',
    akt:'Uchwała Senatu AGH — warunki rekrutacji 2027/2028, tabela 1', skala:'0–1000 pkt', max:1000,
    uwaga:'WR = 2·M + 6·P1 + 2·P2 (M — matematyka podstawowa; P1, P2 — różne przedmioty rozszerzone). Bez dodatku D za olimpiady.',
    kierunki:[
      {n:'Informatyka', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz','inf']},{w:2,t:'R',p:['mat','fiz','inf']}]},
      {n:'Automatyka i robotyka', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz','inf']},{w:2,t:'R',p:['mat','fiz','inf','ang','obcy2']}]},
      {n:'Informatyka i systemy inteligentne', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz','inf']},{w:2,t:'R',p:['mat','fiz','inf','ang','obcy2']}]},
      {n:'Inżynieria biomedyczna', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz','chem','inf','bio','ang','obcy2']},{w:2,t:'R',p:['inf','bio','ang','obcy2']}]},
      {n:'Budownictwo', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz','chem','inf']},{w:2,t:'R',p:['mat','fiz','chem','inf']}]},
      {n:'Elektronika', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz','inf']},{w:2,t:'R',p:['mat','fiz','inf','ang','obcy2']}]},
      {n:'Elektronika i telekomunikacja', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz','inf']},{w:2,t:'R',p:['mat','fiz','inf','ang','obcy2']}]},
      {n:'Elektrotechnika', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz','inf','ang','obcy2']},{w:2,t:'R',p:['mat','fiz','inf','ang','obcy2']}]},
      {n:'Informatyka i ekonometria', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz','chem','inf']},{w:2,t:'R',p:['mat','fiz','chem','inf','ang','obcy2']}]},
      {n:'Cyberbezpieczeństwo', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz']},{w:2,t:'R',p:['mat','fiz','inf','ang','obcy2']}]},
      {n:'Informatyka stosowana', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz','inf']},{w:2,t:'R',p:['mat','fiz']}]},
      {n:'Informatyka techniczna', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz','inf']},{w:2,t:'R',p:['mat','fiz','inf']}]},
      {n:'Teleinformatyka', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz']},{w:2,t:'R',p:['mat','fiz','inf','ang','obcy2']}]},
      {n:'Technologia chemiczna', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz','chem','inf','bio']},{w:2,t:'R',p:['mat','fiz','chem','inf','bio','ang','obcy2']}]},
      {n:'Geodezja i kartografia', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz','inf','geo']},{w:2,t:'R',p:['mat','fiz','inf','geo','ang','obcy2']}]},
      {n:'Inżynieria materiałowa', suma:'suma', rozne:true, prog:300, sk:[
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz','chem','inf','bio']},{w:2,t:'R',p:['mat','fiz','chem','inf','bio','ang','obcy2']}]}
    ]},
  { id:'pw', nazwa:'Politechnika Warszawska', skrot:'PW',
    zrodlo:'https://www.bip.pw.edu.pl/var/pw/storage/original/application/cb795d397e309dd949d450a52a690266.pdf',
    akt:'Uchwała nr 294/LI/2026 Senatu PW z 24.06.2026, zał. 2 (§ 2, tabela 2.1)', skala:'0–225 pkt', max:225,
    uwaga:'PK = Pmat·Wmat + Pwyb·W + Pjo·Wjo. Punkty z przedmiotu: wynik rozszerzony, a bez rozszerzenia 0,5 wyniku podstawowego. Przedmiotem do wyboru może być też matematyka. Kierunki w Warszawie.',
    kierunki:[
      {n:'Automatyka i robotyka', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.25:0.5:r','inf:0.375:0.75:r','bio:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Biotechnologia', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.5:1:r','inf:0.25:0.5:r','bio:0.5:1:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Budownictwo', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.375:0.75:r','inf:0.375:0.75:r','bio:0.25:0.5:r','geo:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Cyberbezpieczeństwo', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.375:0.75:r','inf:0.5:1:r','bio:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Elektronika', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.5:1:r','inf:0.5:1:r','bio:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Elektronika i telekomunikacja', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.375:0.75:r','inf:0.375:0.75:r','bio:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Elektrotechnika', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.25:0.5:r','inf:0.375:0.75:r','bio:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Energetyka', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.375:0.75:r','inf:0.375:0.75:r','bio:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Geodezja i kartografia', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.25:0.5:r','inf:0.375:0.75:r','bio:0.25:0.5:r','geo:0.375:0.75:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Gospodarka przestrzenna', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.375:0.75:r','inf:0.375:0.75:r','bio:0.375:0.75:r','geo:0.5:1:r','wos:0.5:1:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Informatyka', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.375:0.75:r','inf:0.5:1:r','bio:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Informatyka i systemy informacyjne', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.375:0.75:r','inf:0.5:1:r','bio:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Informatyka stosowana', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.375:0.75:r','inf:0.5:1:r','bio:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Inżynieria biomedyczna', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.375:0.75:r','inf:0.375:0.75:r','bio:0.375:0.75:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Inżynieria chemiczna i procesowa', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.5:1:r','inf:0.5:1:r','bio:0.5:1:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Inżynieria i analiza danych', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.625:1.25:r']},{w:1,t:'W',p:['mat:0.375:0.75:r','fiz:0.375:0.75:r','chem:0.25:0.5:r','inf:0.375:0.75:r','bio:0.25:0.5:r','geo:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Inżynieria materiałowa', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.5:1:r','inf:0.375:0.75:r','bio:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Inżynieria środowiska', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.5:1:r','inf:0.375:0.75:r','bio:0.375:0.75:r','geo:0.375:0.75:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Inżynieria zarządzania', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.25:0.5:r','inf:0.5:1:r','bio:0.25:0.5:r','geo:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Lotnictwo i kosmonautyka', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.375:0.75:r','inf:0.375:0.75:r','bio:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Mechanika i budowa maszyn', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.25:0.5:r','inf:0.375:0.75:r','bio:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Mechatronika', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.25:0.5:r','inf:0.375:0.75:r','bio:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Ochrona środowiska', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.5:1:r','inf:0.5:1:r','bio:0.5:1:r','geo:0.5:1:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Technologia chemiczna', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.5:1:r','inf:0.25:0.5:r','bio:0.5:1:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Telekomunikacja', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.375:0.75:r','inf:0.5:1:r','bio:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Transport', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.5:1:r','fiz:0.5:1:r','chem:0.25:0.5:r','inf:0.375:0.75:r','bio:0.25:0.5:r','geo:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Matematyka', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.75:1.5:r']},{w:1,t:'W',p:['mat:0.25:0.5:r','fiz:0.25:0.5:r','chem:0.25:0.5:r','inf:0.25:0.5:r','bio:0.25:0.5:r','geo:0.25:0.5:r']},{w:1,t:'W',p:['ang:0.125:0.25:r','obcy2:0.125:0.25:r']}]},
      {n:'Zarządzanie', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.5:1:r']},{w:1,t:'W',p:['mat:0.375:0.75:r','fiz:0.375:0.75:r','chem:0.375:0.75:r','inf:0.375:0.75:r','bio:0.375:0.75:r','geo:0.375:0.75:r']},{w:1,t:'W',p:['ang:0.25:0.5:r','obcy2:0.25:0.5:r']}]},
      {n:'Administracja zarządcza', suma:'suma', rozne:false, sk:[
        {w:1,t:'W',p:['mat:0.375:0.75:r']},{w:1,t:'W',p:['mat:0.375:0.75:r','fiz:0.25:0.5:r','chem:0.25:0.5:r','inf:0.375:0.75:r','bio:0.25:0.5:r','geo:0.375:0.75:r','wos:0.375:0.75:r','pol:0.375:0.75:r','his:0.375:0.75:r']},{w:1,t:'W',p:['ang:0.375:0.75:r','obcy2:0.375:0.75:r']}]}
    ]},
  { id:'pwr', nazwa:'Politechnika Wrocławska', skrot:'PWr',
    zrodlo:'https://rekrutacja.pwr.edu.pl/wp-content/uploads/2026/06/WIR-2027_2028-Zalacznik-nr-1-dokument-glowny.pdf',
    zrodlo2:'https://rekrutacja.pwr.edu.pl/wp-content/uploads/2026/06/WIR-2027_2028-Zalacznik-nr-3-przedmioty-maturalne.pdf',
    akt:'Uchwała nr 384/26/2024-2028 Senatu PWr z 11.06.2026, zał. 1 (§ 9) i zał. 3', skala:'0–535 pkt', max:535,
    uwaga:'WI = M + PD + 0,1·JO + 0,1·JP; M, PD, JO = max(P; P+1,5R; 2,5R), JP = max(P; R).',
    kierunki:[
      {n:'Automatyka i robotyka', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','inf','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Informatyka stosowana', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','inf'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Inżynieria biomedyczna', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['bio','chem','fiz','inf'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Cyberbezpieczeństwo', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','inf'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Automatyka przemysłowa', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','inf','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Biomechanika inżynierska', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['bio','chem','fiz','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Biotechnologia', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['bio','chem','fiz','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Bezpieczeństwo i higiena pracy', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['bio','chem','fiz','geo','inf'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Chemia i analityka przemysłowa', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['chem','fiz','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Chemia i inżynieria materiałów', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['chem','fiz','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Elektronika', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','inf','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Elektrotechnika', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','inf','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Geodezja i kartografia', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','geo','inf'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Informatyka algorytmiczna', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','inf'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Informatyka techniczna', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','inf'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Inżynieria chemiczna i procesowa', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['chem','fiz','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Inżynieria środowiska', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Inżynieria zarządzania', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','inf','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Logistyka przemysłowa', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Matematyka i algorytmy sztucznej inteligencji', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','inf','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Matematyka stosowana i sztuczna inteligencja', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','inf','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Mechanika i budowa maszyn', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Mechatronika', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Sztuczna inteligencja', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','inf'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Teleinformatyka', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','inf'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Transport', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz','mat'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Zarządzanie', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['biz','fiz','inf'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]},
      {n:'Budownictwo', suma:'suma', rozne:false, sk:[
        {w:1,t:'PWR',p:['mat'],wolny:true},{w:1,t:'PWR',p:['fiz'],wolny:true},
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]}
    ]},
  { id:'uam', nazwa:'Uniwersytet im. Adama Mickiewicza', skrot:'UAM',
    zrodlo:'https://bip.amu.edu.pl/__data/assets/pdf_file/0030/672555/US-218-2025-2026-Zal.1.pdf',
    akt:'Uchwała nr 218/2025/2026 Senatu UAM z 29.06.2026, zał. 1', skala:'0–100 pkt', max:100,
    uwaga:'Każdy przedmiot ma osobną wagę dla podstawy i rozszerzenia; liczy się korzystniejsza.',
    kierunki:[
      {n:'Prawo', suma:'suma', rozne:true, sk:[
        {w:1,t:'W',p:['pol:0.15:0.3']},{w:1,t:'W',p:['ang:0.15:0.3','obcy2:0.15:0.3']},{w:1,t:'W',p:['his:0.2:0.4','mat:0.2:0.4','wos:0.2:0.4']}]},
      {n:'Administracja', suma:'suma', rozne:true, sk:[
        {w:1,t:'W',p:['pol:0.15:0.3']},{w:1,t:'W',p:['ang:0.15:0.3','obcy2:0.15:0.3']},{w:1,t:'W',p:['his:0.2:0.4','mat:0.2:0.4','wos:0.2:0.4']}]},
      {n:'Psychologia', suma:'suma', rozne:true, sk:[
        {w:1,t:'W',p:['ang:0.1:0.3','obcy2:0.1:0.3']},{w:1,t:'W',p:['pol:0.1:0.3']},{w:1,t:'W',p:['bio:0.2:0.4','chem:0.2:0.4','filoz:0.2:0.4','fiz:0.2:0.4','geo:0.2:0.4','his:0.2:0.4','inf:0.2:0.4','gre:0.2:0.4','lac:0.2:0.4','mat:0.2:0.4','wos:0.2:0.4']}]},
      {n:'Informatyka', suma:'suma', rozne:true, sk:[
        {w:1,t:'W',p:['mat:0:0.8']},{w:1,t:'W',p:['inf:0:0.2','chem:0:0.1','fiz:0:0.1']}]},
      {n:'Filologia angielska', suma:'suma', rozne:true, sk:[
        {w:1,t:'W',p:['pol:0:0.2']},{w:1,t:'W',p:['ang:0:0.8']}]},
      {n:'Biologia', suma:'suma', rozne:true, sk:[
        {w:1,t:'W',p:['ang:0.1:0.2','obcy2:0.1:0.2']},{w:1,t:'W',p:['bio:0.4:0.8','chem:0.35:0.7','fiz:0.3:0.6','geo:0.3:0.6','mat:0.3:0.6']}]},
      {n:'Chemia', suma:'suma', rozne:true, sk:[
        {w:1,t:'W',p:['pol:0.1:0.2']},{w:1,t:'W',p:['ang:0.1:0.2']},{w:1,t:'W',p:['chem:0.3:0.6','bio:0.25:0.5','fiz:0.25:0.5','mat:0.25:0.5','geo:0.2:0.4']}]}
    ]},
  { id:'sgh', nazwa:'Szkoła Główna Handlowa', skrot:'SGH',
    zrodlo:'https://www.otouczelnie.pl/uczelnia_dzial/11467/Zasady-rekrutacji-na-SGH-20272028', zrodloNazwa:'tekst uchwały (otouczelnie.pl)',
    akt:'Uchwała nr 223 Senatu SGH (rekrutacja 2027/2028), § 26–27 i zał. 3 — tekst za otouczelnie.pl i przelicznik SGH', skala:'0–333 pkt z matury', max:333,
    uwaga:'Matematyka R + jeden z: biznes i zarządzanie, fizyka, informatyka, geografia, historia, WOS (R) + język obcy R + drugi język (P lub R) × 1/3. Liczy się tylko poziom rozszerzony (poza drugim językiem). Na studia stacjonarne dochodzi test SGH (do 100 pkt) — kalkulator go nie liczy. Bez dodatków za matury dwujęzyczne.',
    kierunki:[
      {n:'Ekonomia stosowana', suma:'suma', rozne:true, sk:[
        {w:1,t:'W',p:['mat:0:1']},{w:1,t:'W',p:['biz:0:1','fiz:0:1','inf:0:1','geo:0:1','his:0:1','wos:0:1']},
        {w:1,t:'W',p:['ang:0:1','obcy2:0:1']},{w:1,t:'W',opc:true,p:['ang:0.3333:0.3333','obcy2:0.3333:0.3333']}]},
      {n:'Finanse i rachunkowość', suma:'suma', rozne:true, sk:[
        {w:1,t:'W',p:['mat:0:1']},{w:1,t:'W',p:['biz:0:1','fiz:0:1','inf:0:1','geo:0:1','his:0:1','wos:0:1']},
        {w:1,t:'W',p:['ang:0:1','obcy2:0:1']},{w:1,t:'W',opc:true,p:['ang:0.3333:0.3333','obcy2:0.3333:0.3333']}]},
      {n:'Globalny biznes, finanse i zarządzanie', suma:'suma', rozne:true, sk:[
        {w:1,t:'W',p:['mat:0:1']},{w:1,t:'W',p:['biz:0:1','fiz:0:1','inf:0:1','geo:0:1','his:0:1','wos:0:1']},
        {w:1,t:'W',p:['ang:0:1','obcy2:0:1']},{w:1,t:'W',opc:true,p:['ang:0.3333:0.3333','obcy2:0.3333:0.3333']}]},
      {n:'Logistyka', suma:'suma', rozne:true, sk:[
        {w:1,t:'W',p:['mat:0:1']},{w:1,t:'W',p:['biz:0:1','fiz:0:1','inf:0:1','geo:0:1','his:0:1','wos:0:1']},
        {w:1,t:'W',p:['ang:0:1','obcy2:0:1']},{w:1,t:'W',opc:true,p:['ang:0.3333:0.3333','obcy2:0.3333:0.3333']}]},
      {n:'Metody ilościowe w ekonomii i systemy informacyjne', suma:'suma', rozne:true, sk:[
        {w:1,t:'W',p:['mat:0:1']},{w:1,t:'W',p:['biz:0:1','fiz:0:1','inf:0:1','geo:0:1','his:0:1','wos:0:1']},
        {w:1,t:'W',p:['ang:0:1','obcy2:0:1']},{w:1,t:'W',opc:true,p:['ang:0.3333:0.3333','obcy2:0.3333:0.3333']}]},
      {n:'Zarządzanie', suma:'suma', rozne:true, sk:[
        {w:1,t:'W',p:['mat:0:1']},{w:1,t:'W',p:['biz:0:1','fiz:0:1','inf:0:1','geo:0:1','his:0:1','wos:0:1']},
        {w:1,t:'W',p:['ang:0:1','obcy2:0:1']},{w:1,t:'W',opc:true,p:['ang:0.3333:0.3333','obcy2:0.3333:0.3333']}]},
      {n:'Zrównoważony biznes i finanse', suma:'suma', rozne:true, sk:[
        {w:1,t:'W',p:['mat:0:1']},{w:1,t:'W',p:['biz:0:1','fiz:0:1','inf:0:1','geo:0:1','his:0:1','wos:0:1']},
        {w:1,t:'W',p:['ang:0:1','obcy2:0:1']},{w:1,t:'W',opc:true,p:['ang:0.3333:0.3333','obcy2:0.3333:0.3333']}]}
    ]},
  { id:'wum', nazwa:'Warszawski Uniwersytet Medyczny', skrot:'WUM',
    zrodlo:'https://rekrutacja-info.wum.edu.pl/sites/rekrutacja-info.wum.edu.pl/files/uchwala_senatu_42-2026_zalacznik.pdf',
    akt:'Uchwała nr 42/2026 Senatu WUM, załączniki 6–14 (każdy kierunek osobno)',
    progiZrodlo:'https://rekrutacja-info.wum.edu.pl/progi-punktowe', skala:'punkty', max:300,
    uwaga:'Bez Egzaminu Wstępnego WUM (można go zdawać zamiast matury z biologii, chemii, matematyki, polskiego i angielskiego).',
    kierunki:[
      {n:'Kierunek lekarski', max:300, suma:'suma', rozne:true, zal:9, sk:[
        {w:1,t:'R',p:['bio']},{w:1,t:'R',p:['chem']},{w:1,t:'R',p:['fiz','mat~0.5']}],
        progi:[[2022,231,2882,550],[2023,237.2,3136,550],[2024,213,3042,550],[2025,221,3401,550],[2026,229,3861,550]]},
      {n:'Kierunek lekarsko-dentystyczny', max:300, suma:'suma', rozne:true, zal:10, sk:[
        {w:1,t:'R',p:['bio']},{w:1,t:'R',p:['chem']},{w:1,t:'R',p:['fiz','mat~0.5']}],
        progi:[[2022,225.8,664,82],[2023,238,839,84],[2024,218,831,84],[2025,210,787,84],[2026,228.8,1137,84]]},
      {n:'Farmacja', max:200, suma:'suma', rozne:true, zal:6, sk:[
        {w:1,t:'R',p:['bio','chem']},{w:1,t:'R',p:['bio','chem','fiz','mat~0.7']}],
        progi:[[2022,104,490,190],[2023,114.9,478,190],[2024,42,536,190],[2025,71.4,611,180],[2026,83,732,180]]},
      {n:'Fizjoterapia', max:300, suma:'suma', rozne:true, zal:7, sk:[
        {w:1,t:'R',p:['ang~0.8','obcy2~0.8']},{w:1,t:'R',p:['bio']},{w:1,t:'R',p:['fiz','chem','mat']}],
        progi:[[2022,202.8,498,150],[2023,206,539,150],[2024,207.8,799,150],[2025,221.2,846,150],[2026,226.8,1069,150]]},
      {n:'Ratownictwo medyczne', max:200, suma:'suma', rozne:true, zal:14, sk:[
        {w:1,t:'R',p:['ang~0.8','obcy2~0.8']},{w:1,t:'R',p:['bio','chem','fiz','wos']}],
        progi:[[2022,120.8,324,74],[2023,138,291,74],[2024,50,398,120],[2025,119.8,568,120],[2026,149.8,769,120]]},
      {n:'Pielęgniarstwo', max:200, suma:'suma', rozne:true, zal:12, sk:[
        {w:1,t:'R',p:['ang~0.8','obcy2~0.8']},{w:1,t:'R',p:['pol','mat','ang','obcy2','bio','chem','fiz','inf','his','wos','geo','filoz','lac','biz','hsz','hmu','gre']}],
        progiUwaga:'W poprzednich latach WUM liczył punkty na pielęgniarstwo inaczej (progi przekraczały dzisiejsze maksimum 200 pkt), więc nie da się ich porównać z nowym wzorem.'}
    ]},
  { id:'umw', nazwa:'Uniwersytet Medyczny we Wrocławiu', skrot:'UMW',
    zrodlo:'https://rekrutacja.umw.edu.pl/wp-content/uploads/2026/06/2918_1.pdf',
    akt:'Uchwała nr 2918 Senatu UMW z 27.05.2026, zał. 1 (tabela 1)',
    progiZrodlo:'https://rekrutacja.umw.edu.pl/statystyki/', skala:'0–200 pkt', max:200,
    uwaga:'Lekarski i lekarsko-dentystyczny: minimum 100 pkt łącznie i co najmniej 30% z każdego przedmiotu. Pozostałe: co najmniej 30% z każdego przedmiotu.',
    kierunki:[
      {n:'Kierunek lekarski', suma:'suma', rozne:true, sk:[
        {w:1,t:'R',p:['bio']},{w:1,t:'R',p:['chem','mat','fiz']}],
        progi:[[2024,159,4166,310],[2025,165,4233,335],[2026,165,5218,360]],
        progiUwaga:'W 2023 r. obowiązywał inny wzór (próg 242 pkt, ponad dzisiejsze maksimum), więc pokazujemy lata 2024–2026.'},
      {n:'Kierunek lekarsko-dentystyczny', suma:'suma', rozne:true, sk:[
        {w:1,t:'R',p:['bio']},{w:1,t:'R',p:['chem','mat','fiz']}],
        progi:[[2024,158,1367,53],[2025,158,1550,53],[2026,165,1960,53]],
        progiUwaga:'W 2023 r. obowiązywał inny wzór (próg 243 pkt), więc pokazujemy lata 2024–2026.'},
      {n:'Farmacja', suma:'suma', rozne:true, sk:[
        {w:1,t:'R',p:['chem~0.8','bio~0.8','mat~0.8']},{w:1,t:'R',p:['chem~0.8','bio~0.8','mat~0.8']}],
        progi:[[2023,67,443,171],[2024,70,410,171],[2025,79,407,151],[2026,68,615,155]]},
      {n:'Analityka medyczna', suma:'suma', rozne:true, sk:[
        {w:1,t:'R',p:['bio~0.8']},{w:1,t:'R',p:['chem~0.8','mat~0.8']}],
        progi:[[2023,72,374,90],[2024,89,520,90],[2025,117,677,102],[2026,129,1257,100]]},
      {n:'Fizjoterapia', suma:'suma', rozne:true, sk:[
        {w:1,t:'R',p:['bio~0.8']},{w:1,t:'R',p:['chem~0.8','mat~0.8','fiz~0.8']}],
        progi:[[2023,60,498,102],[2024,135,1133,102],[2025,132,1080,102],[2026,123,1573,110]]}
    ]}
  ],
  wkrotce: ['Uniwersytet Łódzki','Gdański, Śląski i Łódzki Uniwersytet Medyczny','Uniwersytet Medyczny w Poznaniu']
};
