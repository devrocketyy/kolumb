/* Kalkulator punktów rekrutacyjnych — dane (rekrutacja 2027/2028).
   Każdy kierunek przepisany ręcznie z uchwały uczelni; link w polu `zrodlo`.
   Tryby wyniku: P = tylko podstawa, R = tylko rozszerzenie, PR = max(0,6·P; R),
   PR1 = max(P; R), PWR = max(P; P+1,5R; 2,5R) (Politechnika Wrocławska).
   suma: 'suma' = Σ waga·wynik; 'srednia' = Σ waga·wynik / Σ wag (0–100); 'procent' = Σ waga%·wynik / 100. */
window.KALK = {
  stan: '5 grudnia 2026',
  przedmioty: [
    ['pol','Język polski'],['mat','Matematyka'],['ang','Język angielski'],['obcy2','Drugi język obcy'],
    ['bio','Biologia'],['chem','Chemia'],['fiz','Fizyka'],['inf','Informatyka'],
    ['his','Historia'],['wos','WOS'],['geo','Geografia'],['filoz','Filozofia'],['lac','Język łaciński']
  ],
  uczelnie: [
  { id:'uw', nazwa:'Uniwersytet Warszawski', skrot:'UW',
    zrodlo:'https://rekrutacja.uw.edu.pl/files/pdf/Zal_1_uchwala_278_rekrutacja_2027-28.pdf',
    akt:'Uchwała nr 278 Senatu UW z 20.05.2026, zał. 1', skala:'0–100 pkt', max:100,
    kierunki:[
      {n:'Prawo', suma:'procent', rozne:true, prog:60, s:386, sk:[
        {w:15,t:'PR',p:['pol']},{w:15,t:'PR',p:['mat']},{w:10,t:'PR',p:['ang','obcy2']},
        {w:30,t:'R',p:['bio','chem','filoz','fiz','geo','his','inf','lac','wos','obcy2']},
        {w:30,t:'R',p:['bio','chem','filoz','fiz','geo','his','inf','lac','wos']}]},
      {n:'Psychologia', suma:'procent', rozne:true, prog:50, s:398, sk:[
        {w:25,t:'PR',p:['pol']},{w:25,t:'PR',p:['mat']},{w:25,t:'PR',p:['ang','obcy2']},
        {w:25,t:'R',p:['obcy2','bio','chem','filoz','fiz','geo','his','inf','wos','lac']}]},
      {n:'Informatyka', suma:'procent', rozne:false, prog:55, s:228, sk:[
        {w:5,t:'PR',p:['pol']},{w:15,t:'R',p:['mat']},{w:10,t:'PR',p:['ang','obcy2']},
        {w:50,t:'R',p:['mat','inf']},
        {w:20,t:'R',p:['pol','mat','ang','obcy2','bio','chem','fiz','inf','his','wos','geo','filoz','lac']}]},
      {n:'Stosunki międzynarodowe', suma:'procent', rozne:true, prog:50, s:436, sk:[
        {w:25,t:'PR',p:['pol']},{w:20,t:'PR',p:['mat']},{w:20,t:'PR',p:['ang','obcy2']},
        {w:35,t:'R',p:['obcy2','his','wos','geo','filoz','lac','bio','chem','fiz','inf']}]},
      {n:'Finanse, biznes i rachunkowość', suma:'procent', rozne:true, prog:50, s:172, sk:[
        {w:10,t:'PR',p:['pol']},{w:40,t:'PR',p:['mat']},{w:30,t:'PR',p:['ang','obcy2']},
        {w:20,t:'R',p:['bio','chem','filoz','fiz','geo','his','inf','obcy2','wos']}]}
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
      {n:'Informatyka', suma:'srednia', rozne:true, sk:[{w:1,t:'R',p:['inf','mat']}]}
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
        {w:2,t:'P',p:['mat'],wolny:true},{w:6,t:'R',p:['mat','fiz','chem','inf']},{w:2,t:'R',p:['mat','fiz','chem','inf']}]}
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
        {w:.1,t:'PWR',p:['ang','obcy2'],wolny:true},{w:.1,t:'PR1',p:['pol'],wolny:true}]}
    ]}
  ],
  wkrotce: ['Politechnika Warszawska','SGH','Warszawski Uniwersytet Medyczny','Uniwersytet im. Adama Mickiewicza','Uniwersytet Łódzki','Uniwersytet Medyczny we Wrocławiu']
};
