/* Kalkulator punktów — silnik i widok. Dane w dane.js. */
(()=>{
const K=window.KALK, $=s=>document.querySelector(s);
const NAZWA=Object.fromEntries(K.przedmioty);
let wyn={};try{wyn=JSON.parse(localStorage.getItem('ixl-kalk')||'{}')}catch(e){}
const num=v=>{const x=parseFloat(v);return isFinite(x)?Math.max(0,Math.min(100,x)):null};

function wartosc(t,p){const P=wyn[p+'P'],R=wyn[p+'R'];
  const a=P??0,b=R??0;if(P==null&&R==null)return null;
  if(t==='P')return P;if(t==='R')return R;
  if(t==='PR')return Math.max(a*.6,b);if(t==='PR1')return Math.max(a,b);
  if(t==='PWR')return Math.max(a,R==null?0:a+1.5*b,2.5*b);}

function licz(k){ // najlepszy przydział przedmiotów do składników
  let best=null;
  const rek=(i,uz,sum,wyb)=>{
    if(i===k.sk.length){if(!best||sum>best.sum)best={sum,wyb:[...wyb]};return}
    const s=k.sk[i];let jest=false;
    for(const p of s.p){if(k.rozne&&!s.wolny&&uz.has(p))continue;
      const v=wartosc(s.t,p);if(v==null)continue;jest=true;
      if(!s.wolny)uz.add(p);wyb.push({p,v,s});rek(i+1,uz,sum+s.w*v,wyb);wyb.pop();if(!s.wolny)uz.delete(p);}
    if(!jest){wyb.push({p:null,v:0,s});rek(i+1,uz,sum,wyb);wyb.pop()}};
  rek(0,new Set(),0,[]);
  const W=k.sk.reduce((a,s)=>a+s.w,0);
  let pkt=k.suma==='srednia'?best.sum/W:k.suma==='procent'?best.sum/100:best.sum;
  const brak=best.wyb.filter(x=>!x.p).length;
  const wym=(k.wym||[]).filter(([p,m])=>(wyn[p+'R']??0)<m);
  return {pkt:Math.round(pkt*100)/100,wyb:best.wyb,brak,wym};}

const fmt=x=>x.toLocaleString('pl-PL',{maximumFractionDigits:2});
const TRYB={P:'podst.',R:'rozsz.',PR:'P×0,6 lub R',PR1:'P lub R',PWR:'max(P; P+1,5R; 2,5R)'};

function render(){
  const f=$('#filtr').value, lista=$('#wyniki');lista.innerHTML='';
  const wiersze=[];
  K.uczelnie.forEach(u=>{if(f!=='all'&&f!==u.id)return;u.kierunki.forEach(k=>{wiersze.push({u,k,r:licz(k)})})});
  const pusty=!Object.values(wyn).some(v=>v!=null);
  if($('#sort').value==='pct')wiersze.sort((a,b)=>b.r.pkt/b.u.max-a.r.pkt/a.u.max);
  wiersze.forEach(({u,k,r})=>{
    const pct=r.pkt/u.max*100, el=document.createElement('details');el.className='kier';
    const ok=k.prog!=null?(r.pkt>=k.prog):null;
    el.innerHTML=`<summary><span class="u">${u.skrot}</span><span class="n">${k.n}</span>
      <span class="pk"><b>${pusty?'—':fmt(r.pkt)}</b><small>/ ${u.max}</small></span>
      <span class="bar"><i style="width:${pusty?0:pct}%"></i>${k.prog!=null?`<em style="left:${k.prog/u.max*100}%" title="minimum z uchwały"></em>`:''}</span></summary>
      <div class="det">
        <table>${r.wyb.map(x=>`<tr><td>${x.p?NAZWA[x.p]:'<span class="mut">brak wyniku — '+x.s.p.map(p=>NAZWA[p]).join(', ')+'</span>'}</td><td class="mut">${TRYB[x.s.t]}</td><td>× ${fmt(x.s.w)}${k.suma==='procent'?'%':''}</td><td><b>${fmt(Math.round(x.v*100)/100)}</b></td></tr>`).join('')}</table>
        ${k.prog!=null?`<p class="${ok?'ok':'bad'}">${ok?'✓':'✗'} Minimum z uchwały: ${k.prog} pkt${ok?' — spełnione':''}. To nie jest próg przyjęcia z listy rankingowej.</p>`:''}
        ${r.wym.length?`<p class="bad">✗ Wymagane minimum: ${r.wym.map(([p,m])=>NAZWA[p]+' rozsz. '+m+'%').join(', ')}.</p>`:''}
        ${r.brak?`<p class="mut">Brakuje ${r.brak} ${r.brak>1?'przedmiotów':'przedmiotu'} — wpisz wynik, żeby wynik był pełny.</p>`:''}
        <p class="src">${u.akt}${k.s?`, s. ${k.s}`:''} · <a href="${u.zrodlo}" target="_blank" rel="noopener">uchwała (PDF)</a>${u.zrodlo2?` · <a href="${u.zrodlo2}" target="_blank" rel="noopener">zał. z przedmiotami</a>`:''}${u.uwaga?`<br>${u.uwaga}`:''}</p>
      </div>`;
    lista.append(el);});
}

// pola wyników
const box=$('#pola');
K.przedmioty.forEach(([id,n])=>{const r=document.createElement('div');r.className='pole';
  r.innerHTML=`<span>${n}</span>${['P','R'].map(l=>`<label><span class="sr">${n} ${l==='P'?'podstawowy':'rozszerzony'}</span><input inputmode="decimal" placeholder="${l}" data-k="${id+l}" value="${wyn[id+l]??''}" aria-label="${n} ${l==='P'?'poziom podstawowy':'poziom rozszerzony'} %"></label>`).join('')}`;
  box.append(r)});
box.addEventListener('input',e=>{const k=e.target.dataset.k;if(!k)return;const v=num(e.target.value.replace(',','.'));
  if(v==null)delete wyn[k];else wyn[k]=v;try{localStorage.setItem('ixl-kalk',JSON.stringify(wyn))}catch(e){}render()});
$('#wyczysc').onclick=()=>{wyn={};box.querySelectorAll('input').forEach(i=>i.value='');try{localStorage.removeItem('ixl-kalk')}catch(e){}render()};
$('#przyklad').onclick=()=>{wyn={polP:78,matP:92,matR:74,angP:96,angR:88,bioR:81,chemR:76,fizR:62,infR:70,wosR:68,hisR:64};
  box.querySelectorAll('input').forEach(i=>i.value=wyn[i.dataset.k]??'');render()};
const sel=$('#filtr');K.uczelnie.forEach(u=>sel.add(new Option(u.nazwa,u.id)));
sel.onchange=render;$('#sort').onchange=render;
$('#stan').textContent=K.stan;$('#ile').textContent=K.uczelnie.reduce((a,u)=>a+u.kierunki.length,0);
$('#wkr').textContent=K.wkrotce.join(', ');
render();
})();
