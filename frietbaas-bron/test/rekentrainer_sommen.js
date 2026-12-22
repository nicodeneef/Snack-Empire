const fs=require('fs');const h=fs.readFileSync('frietbaas-rekentrainer.html','utf8');
const js=h.split('// ===================== HULPFUNCTIES')[1].split('// ===================== OPSLAG')[0];
const f=new Function('document','//'+js+';return {GEN,TOPICS,parseNum,fmtOk,eur,vE,numNL};');
const {GEN,TOPICS,parseNum,fmtOk,eur,vE,numNL}=f({getElementById:()=>null});
let bad=0, n=0;
for(const t of TOPICS) for(let lv=1;lv<=t.max;lv++) for(let k=0;k<3000;k++){
  const q=GEN[t.id](lv); n++;
  const txt=q.q+q.uitleg;
  if(/NaN|undefined|Infinity/.test(txt)){bad++; if(bad<5)console.log('TXT',t.id,lv,txt.slice(0,200));}
  for(const fl of q.fields){
    let ok;
    if(fl.kind==='mc'){ ok=fl.opts.includes(fl.ans) && new Set(fl.opts).size===fl.opts.length; }
    else if(fl.kind==='fmt'){ ok=fmtOk(fl.canon,fl.canon) && !fmtOk(fl.canon.replace(/€[\s\u00a0]/,''),fl.canon); }
    else { const want = fl.kind==='num'&&!fl.eur? numNL(fl.ans) : fl.tol&&fl.tol<0.005? vE(fl.ans): eur(fl.ans);
      const x=parseNum(want); ok=isFinite(fl.ans) && Math.abs(x-fl.ans)<=(fl.tol??0.005);
      if(fl.eur && fl.kind==='money' && fl.ans<0) ok=false; }
    if(!ok){bad++; if(bad<12) console.log('FLD',t.id,lv,JSON.stringify(fl).slice(0,200));}
  }
}
// parse checks
const cases=[['€ 1.234,50',1234.5],['1234,5',1234.5],['12.50',12.5],['€12,5',12.5],['3.500.000',3500000],['0,375',0.375],['abc',NaN],['7,3',7.3]];
for(const [s,v] of cases){const x=parseNum(s); if(!(x===v||(isNaN(x)&&isNaN(v)))){bad++;console.log('PARSE',s,x);}}
console.log('vragen',n,'fouten',bad);
// samples
for(const t of TOPICS) for(let lv=1;lv<=t.max;lv++){const q=GEN[t.id](lv);console.log('\n['+t.id+' L'+lv+'] '+q.q.replace(/<svg[\s\S]*?<\/svg>/g,'[tabel]').replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').slice(0,230),'||',q.fields.map(f=>f.label+'='+(f.canon||f.ans)).join(' ; '));}
