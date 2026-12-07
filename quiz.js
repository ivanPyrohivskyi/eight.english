// Рушій тесту: рендер питань, підрахунок балів за двома шкалами, розбір відповідей.
(function(){
const T=window.TEST, F=window.FIGS;
const W={1:0.5,2:1,3:1.5};            // шкала А (12 балів)
const LV={1:'початковий',2:'достатній',3:'високий'};
const $=(t,a={},...k)=>{const e=document.createElement(t);for(const x in a){if(x==='class')e.className=a[x];else if(x==='html')e.innerHTML=a[x];else e.setAttribute(x,a[x]);}k.forEach(c=>e.append(c));return e;};
const sorted=a=>[...a].sort((x,y)=>x.localeCompare(y,'uk'));
function seeded(s){let h=0;for(const c of s)h=(h*31+c.charCodeAt(0))|0;return()=>{h=(h*1103515245+12345)|0;return((h>>>0)%10000)/10000;};}
function shuffleNot(a,key){const r=seeded(key);let b;do{b=[...a];for(let i=b.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[b[i],b[j]]=[b[j],b[i]];}}while(b.length>1&&b.every((x,i)=>x===a[i]));return b;}
function sel(opts,name){const s=$('select',{name});s.append($('option',{value:''},'— оберіть —'));opts.forEach(o=>s.append($('option',{value:o},o)));return s;}

const root=document.getElementById('app');
root.append($('a',{class:'home',href:'index.html'},'← На головну'),$('h1',{},T.title),$('div',{class:'sub',html:`12 завдань: 1–4 — початковий рівень, 5–8 — достатній, 9–12 — високий. Питання можна пропускати. Наприкінці натисніть <b>«Завершити тест»</b>.`}));
const resBox=$('div');root.append(resBox);

T.questions.forEach((q,qi)=>{
  const id='q'+qi, box=$('div',{class:'q',id});
  box.append($('div',{class:'qh'},$('span',{class:'qn'},`${qi+1}.`),$('span',{class:'lvl l'+q.level},LV[q.level]+' рівень'),$('span',{class:'pts'},`(${W[q.level]} б за шкалою А / 1 б за шкалою Б)`)));
  box.append($('div',{class:'qt',html:q.text}));
  const body=$('div');box.append(body);
  // рисунок до звичайного питання (карта, схема, портрет): дотик — збільшити / зменшити
  if(q.fig&&q.type!=='label'){const fg=$('div',{class:'fig'}),inn=$('div',{class:'fin'});inn.append($('img',{src:F[q.fig].img,alt:'рисунок'}));fg.append(inn);fg.onclick=()=>fg.classList.toggle('zoom');
    box.insertBefore(fg,body);box.insertBefore($('div',{class:'zhint'},'🔍 Торкніться рисунка, щоб збільшити / зменшити'),body);}
  if(q.type==='single'||q.type==='multi'){
    if(q.type==='multi')box.insertBefore($('div',{class:'hint'},'Оберіть усі правильні відповіді (їх може бути кілька).'),body);
    q.options.forEach((o,i)=>body.append($('label',{class:'opt'},$('input',{type:q.type==='single'?'radio':'checkbox',name:id,value:i}),$('span',{html:o}))));
  } else if(q.type==='tf'){
    const t=$('table',{class:'rows'});
    q.items.forEach((it,i)=>{t.append($('tr',{},$('td',{html:it.t}),$('td',{},$('span',{class:'tfbtn'},$('label',{},$('input',{type:'radio',name:id+'_'+i,value:'1'}),' Так'),$('label',{},$('input',{type:'radio',name:id+'_'+i,value:'0'}),' Ні')))));});
    body.append(t);
  } else if(q.type==='match'){
    const opts=sorted([...new Set(q.items.map(x=>x.a).concat(q.extra||[]))]);
    const t=$('table',{class:'rows'});
    q.items.forEach((it,i)=>t.append($('tr',{},$('td',{html:it.t}),$('td',{},sel(opts,id+'_'+i)))));
    body.append(t);
  } else if(q.type==='order'){
    box.insertBefore($('div',{class:'hint'},'Поставте біля кожного елемента його номер у правильній послідовності.'),body);
    const sh=shuffleNot(q.items,T.id+qi); q._sh=sh;
    const nums=q.items.map((_,i)=>String(i+1));
    const t=$('table',{class:'rows'});
    sh.forEach((it,i)=>{const s=$('select',{name:id+'_'+i});s.append($('option',{value:''},'—'));nums.forEach(n=>s.append($('option',{value:n},n)));t.append($('tr',{},$('td',{html:it}),$('td',{},s)));});
    body.append(t);
  } else if(q.type==='pick'){
    // слова речення — торкнутися, щоб позначити
    box.insertBefore($('div',{class:'hint'},'Торкніться потрібних слів, щоб позначити їх. Повторний дотик знімає позначку.'),body);
    const p=$('div',{class:'sent'});
    q.sentence.split(' ').forEach((w,i)=>{const t=$('span',{class:'tok','data-i':i},w);t.onclick=()=>{if(!t.closest('.q').classList.contains('done'))t.classList.toggle('on');};p.append(t,' ');});
    body.append(p);
  } else if(q.type==='fill'){
    const t=$('table',{class:'rows'});
    q.items.forEach((it,i)=>t.append($('tr',{},$('td',{html:it.t}),$('td',{},sel(it.opts,id+'_'+i)))));
    body.append(t);
  } else if(q.type==='label'){
    // рисунок: дотик — збільшити (горизонтальна прокрутка), ще дотик — зменшити
    const f=F[q.fig], fig=$('div',{class:'fig'}), inner=$('div',{class:'fin'});
    inner.append($('img',{src:f.img,alt:'рисунок'}));
    if(!f.numbered) f.markers.filter(m=>q.ask.includes(m.n)).forEach(m=>{const k=$('div',{class:'mk'},String(q.ask.indexOf(m.n)+1));k.style.left=m.x+'%';k.style.top=m.y+'%';inner.append(k);});
    fig.append(inner);
    fig.onclick=()=>fig.classList.toggle('zoom');
    body.append(fig,$('div',{class:'zhint'},'🔍 Торкніться рисунка, щоб збільшити / зменшити'));
    const ans=q.ask.map(n=>f.markers.find(m=>m.n===n).answer);
    const opts=sorted([...new Set(ans.concat(q.extra||[]))]);
    const t=$('table',{class:'rows'});
    q.ask.forEach((n,i)=>t.append($('tr',{},$('td',{},$('span',{class:'num'+(f.numbered?' plain':'')},f.numbered?String(n):String(i+1)),' це…'),$('td',{},sel(opts,id+'_'+i)))));
    body.append(t);
    q._ans=ans;
  }
  root.append(box);
});
const bar=$('div',{class:'bar'});const fin=$('button',{},'Завершити тест');bar.append($('a',{class:'btn sec',href:'index.html'},'На головну'),fin);document.body.append(bar);

function val(n){const els=document.getElementsByName(n);for(const e of els){if((e.type==='radio'||e.type==='checkbox')){if(e.checked)return e.value;}else return e.value;}return '';}
function mark(el,ok){const tgt=el.closest('label')||el;tgt.classList.add(ok?'ok-i':'bad-i');}
function grade(q,qi){
  const id='q'+qi;let frac=0,answered=false,correctText='';const given=[];
  if(q.type==='single'){const v=val(id);answered=v!=='';frac=(v!==''&&+v===q.answer)?1:0;
    document.getElementsByName(id).forEach(e=>{if(+e.value===q.answer)mark(e,true);else if(e.checked)mark(e,false);});
    correctText=q.options[q.answer];given.push(v);}
  else if(q.type==='multi'){const ch=[...document.getElementsByName(id)].filter(e=>e.checked).map(e=>+e.value);answered=ch.length>0;
    const hit=ch.filter(x=>q.answer.includes(x)).length, wrong=ch.length-hit;frac=Math.max(0,(hit-wrong)/q.answer.length);
    document.getElementsByName(id).forEach(e=>{const c=q.answer.includes(+e.value);if(c){if(e.checked)mark(e,true);else e.closest('label').classList.add('miss');}else if(e.checked)mark(e,false);});
    correctText=q.answer.map(i=>q.options[i]).join('; ');given.push(ch);}
  else if(q.type==='pick'){const toks=[...document.querySelectorAll('#'+id+' .tok')];const ch=toks.filter(t=>t.classList.contains('on')).map(t=>+t.dataset.i);answered=ch.length>0;
    const hit=ch.filter(x=>q.answer.includes(x)).length, wrong=ch.length-hit;frac=Math.max(0,(hit-wrong)/q.answer.length);
    toks.forEach(t=>{const i=+t.dataset.i,c=q.answer.includes(i),on=t.classList.contains('on');if(c)t.classList.add(on?'ok-i':'miss');else if(on)t.classList.add('bad-i');});
    correctText=q.answer.map(i=>q.sentence.split(' ')[i].replace(/[.,!?;:…»«]/g,'')).join(' ');given.push(ch);}
  else{
    const n=q.type==='tf'?q.items.length:q.type==='label'?q.ask.length:q.items.length;let ok=0,cnt=0;
    for(let i=0;i<n;i++){const nm=id+'_'+i,v=val(nm);if(v!=='')cnt++;let right;
      if(q.type==='tf')right=q.items[i].a?'1':'0';
      else if(q.type==='match'||q.type==='fill')right=q.items[i].a;
      else if(q.type==='label')right=q._ans[i];
      else right=String(q.items.indexOf(q._sh[i])+1);
      const good=v===right;if(good)ok++;given.push(v);
      const el=document.getElementsByName(nm);
      if(q.type==='tf'){el.forEach(e=>{if(e.value===right)mark(e,true);else if(e.checked)mark(e,false);});}
      else{const s=el[0];mark(s,good);if(!good){const lbl=q.type==='order'?right:right;s.parentNode.append($('span',{class:'corr'},'✔ '+lbl));}}
    }
    answered=cnt>0;frac=ok/n;
    correctText=q.type==='order'?q.items.map((x,i)=>`${i+1}) ${x}`).join(' → '):'';
  }
  return{frac,answered,correctText,given};
}
fin.onclick=()=>{
  if(fin.dataset.done)return;
  fin.dataset.done=1;
  let A=0,B=0;const per=[];
  T.questions.forEach((q,qi)=>{
    const g=grade(q,qi);A+=g.frac*W[q.level];B+=g.frac;per.push({n:qi+1,level:q.level,frac:+g.frac.toFixed(3),answered:g.answered,par:q.par,given:g.given});
    const box=document.getElementById('q'+qi);
    const cls=g.frac===1?'ok':g.frac>0?'part':'bad';
    const st=!g.answered?'Без відповіді — 0 балів':g.frac===1?'Правильно':g.frac>0?`Частково правильно (${Math.round(g.frac*100)}%)`:'Неправильно';
    const fb=$('div',{class:'fb '+cls});fb.append($('b',{class:'st'},`${st} · шкала А: ${(g.frac*W[q.level]).toFixed(2)} з ${W[q.level]} · шкала Б: ${g.frac.toFixed(2)} з 1`));
    if(g.correctText)fb.append($('div',{html:'<b>Правильна відповідь:</b> '+g.correctText}));
    fb.append($('div',{html:'<b>Пояснення:</b> '+q.expl}));
    fb.append($('div',{html:`Перечитати: <span class="par">${q.par}</span>`}));
    box.append(fb);
    box.querySelectorAll('input,select').forEach(e=>e.disabled=true);box.classList.add('done');
  });
  const lv=[1,2,3].map(l=>{const qs=per.filter(p=>p.level===l);return{l,got:qs.reduce((s,p)=>s+p.frac,0),max:qs.length};});
  const rec={test:T.id,title:T.title,date:new Date().toISOString(),scaleA:+A.toFixed(2),scaleB:+B.toFixed(2),perQuestion:per};
  try{const k='engl8gr_results',arr=JSON.parse(localStorage.getItem(k)||'[]');arr.push(rec);localStorage.setItem(k,JSON.stringify(arr));}catch(e){}
  const wrongPars=[...new Set(per.filter(p=>p.frac<1).map(p=>p.par))];
  resBox.className='res';
  resBox.innerHTML=`<div>Результат</div>
  <div class="big">Шкала А: ${A.toFixed(1)} з 12<br>Шкала Б: ${B.toFixed(1)} з 12</div>
  <div style="color:var(--muted);font-size:14px">Шкала А: початковий 0,5 б, достатній 1 б, високий 1,5 б. Шкала Б: кожне питання 1 бал. Часткові відповіді рахуються частково.</div>
  <table><tr><th>Рівень</th><th>Набрано (питань)</th></tr>${lv.map(x=>`<tr><td>${LV[x.l]}</td><td>${x.got.toFixed(2)} з ${x.max}</td></tr>`).join('')}</table>
  ${wrongPars.length?`<p><b>Варто повторити:</b> ${wrongPars.join(', ')}</p>`:'<p><b>Усе правильно!</b></p>'}
  <p>Нижче біля кожного питання показано правильну відповідь і пояснення.</p>`;
  const dl=$('button',{class:'sec'},'Зберегти результат у файл');
  dl.onclick=()=>{const b=new Blob([JSON.stringify(rec,null,1)],{type:'application/json'});const a=$('a',{href:URL.createObjectURL(b),download:`engl8gr_${T.id}_${rec.date.slice(0,16).replace(/[:T]/g,'-')}.json`});document.body.append(a);a.click();a.remove();};
  resBox.append(dl);
  fin.textContent='Тест завершено';fin.className='sec';
  window.scrollTo({top:0,behavior:'smooth'});
};
})();
