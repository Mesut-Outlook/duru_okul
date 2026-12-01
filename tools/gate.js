/* Kabul kapisi — node gate.js <slug> [--only h2,h3]
   Sozlesme + icerik kalite kurallarini tek seferde dener. */
const fs=require('fs'),path=require('path');
const ROOT = process.env.DURU_ROOT || require('path').resolve(__dirname, '..');
const slug=process.argv[2];
const onlyArg=(process.argv.find(a=>a.startsWith('--only='))||'').split('=')[1];
const only=onlyArg?onlyArg.split(','):null;
const base=path.join(ROOT,'havo3',slug);
const html=fs.readFileSync(path.join(base,'index.html'),'utf8');
const refs=[...html.matchAll(/<script src="(js\/data\/[^"?]+)/g)].map(m=>m[1]);
const O=[],E=[];const src=new Map();
const DURU={hoofdstukken:[],onderwerpen:[],examens:[],
  register:o=>{O.push(o);src.set(o,cur)},registerExamen:e=>{E.push(e);src.set(e,cur)}};
global.DURU=DURU;global.window={DURU};
let cur='';
const files=fs.existsSync(path.join(base,'js/data'))?fs.readdirSync(path.join(base,'js/data')).filter(f=>f.endsWith('.js')):[];
for(const f of files){cur=f;try{new Function('DURU','window',fs.readFileSync(path.join(base,'js/data',f),'utf8'))(DURU,global.window);}
  catch(e){console.log(`  X ${f} calismadi: ${e.message}`)}}

const SJABLON_OPT=/De historische ontwikkeling van|Het begrip verbonden aan/i;
const SJABLON=/hoofdonderwerp van|historisch begrip staat centraal|beoordelen historici|In welk tijdvak \(1900-1950|bronnen in Geschiedeniswerkplaats|Het begrip verbonden aan/i;
const norm=s=>String(s||'').toLowerCase().replace(/<[^>]+>/g,' ').replace(/\s+/g,' ').trim();
let fails=0,passes=0;
/* Bilincli istisnalar: tools/gate_uitzonderingen.json → {<slug>:{<kural-no>:{"<id>#<n>":"gerekce"}}}.
   Yalnizca DEGISTIRILEMEYEN (yayinda, Duru'nun gecmisi olan) sorular icin; yeni icerige istisna yazilmaz. */
const UITZ=(()=>{try{return JSON.parse(fs.readFileSync(path.join(__dirname,'gate_uitzonderingen.json'),'utf8'))[slug]||{}}catch(e){return {}}})();
const vrij=(nr,keys)=>{const u=UITZ[nr]||{};return keys.filter(k=>u[k]).length};
let istisna=0;
const check=(naam,bad,detail)=>{
  if(bad.length){fails++;console.log(`  ✗ ${naam}: ${bad.length} ihlal`);bad.slice(0,6).forEach(b=>console.log('      · '+b));if(bad.length>6)console.log(`      … +${bad.length-6}`);}
  else{passes++;console.log(`  ✓ ${naam}${detail?' — '+detail:''}`)}};

const inScope=x=>!only||only.some(h=>String(src.get(x)||'').startsWith(h+'_')||(x.hoofdstuk&&('h'+x.hoofdstuk)===h));
const OO=O.filter(inScope),EE=E.filter(inScope);
const alle=[];OO.forEach(o=>(o.vragen||[]).forEach((v,i)=>alle.push({owner:o.id,file:src.get(o),n:i+1,v,exam:false})));
EE.forEach(e=>(e.vragen||[]).forEach((v,i)=>alle.push({owner:e.id,file:src.get(e),n:i+1,v,exam:true})));

console.log(`\n=== KABUL KAPISI · ${slug}${only?' ('+only.join(',')+')':''} ===`);
console.log(`  onderwerp ${OO.length} · proeftoets ${EE.length} · toplam ${alle.length} vraag\n`);

const sjab=alle.filter(a=>SJABLON.test(a.v.vraag)||(a.v.opties||[]).some(o=>SJABLON.test(o)||SJABLON_OPT.test(o)));
const sjabVrij=sjab.filter(a=>vrij('1',[a.owner+'#'+a.n]));istisna+=sjabVrij.length;
check('1. Sablon soru yok', sjab.filter(a=>!sjabVrij.includes(a)).map(a=>`${a.owner}#${a.n}: ${a.v.vraag.slice(0,70)}`), sjabVrij.length?`${sjabVrij.length} bilincli istisna`:'');

const byT={};alle.forEach(a=>{const k=norm(a.v.vraag);if(k)(byT[k]=byT[k]||[]).push(a)});
const dubbel=Object.values(byT).filter(v=>v.length>1);
/* grup muaf yalniz TUM gecisleri listedeyse — listedeki bir soruyla ayni metne sahip yeni bir soru sessizce muaf olmasin */
const dubbelVrij=dubbel.filter(v=>vrij('2',v.map(x=>x.owner+'#'+x.n))===v.length);istisna+=dubbelVrij.length;
check('2. Tekrar eden soru yok', dubbel.filter(v=>!dubbelVrij.includes(v)).map(v=>`${v.length}x "${v[0].v.vraag.slice(0,60)}" (${v.map(x=>x.owner+'#'+x.n).join(', ')})`), dubbelVrij.length?`${dubbelVrij.length} bilincli istisna`:'');

const bias=[];[...OO,...EE].forEach(x=>{const mc=(x.vragen||[]).filter(v=>v.type==='mc');if(mc.length<4)return;
  const p={};mc.forEach(v=>p[v.antwoord]=(p[v.antwoord]||0)+1);
  const max=Math.max(...Object.values(p));
  if(max/mc.length>0.4)bias.push(`${x.id}: ${max}/${mc.length} ayni sikta (%${(100*max/mc.length).toFixed(0)}) → ${JSON.stringify(p)}`)});
const mcAll=alle.filter(a=>a.v.type==='mc');const pAll={};mcAll.forEach(a=>pAll[a.v.antwoord]=(pAll[a.v.antwoord]||0)+1);
check('3. mc cevap dagilimi dengeli (dosya basi ≤%40)', bias, `genel ${JSON.stringify(pAll)}`);

const wow=alle.filter(a=>a.v.type==='waaronwaar');const wf=wow.filter(a=>a.v.antwoord===false).length;
check('4. waaronwaar ≥%35 onwaar', wow.length&&wf/wow.length<0.35?[`${wf}/${wow.length} onwaar (%${(100*wf/wow.length).toFixed(0)})`]:[], `${wf}/${wow.length} onwaar`);

check('5a. Sinavda invoer yok', alle.filter(a=>a.exam&&a.v.type==='invoer').map(a=>`${a.owner}#${a.n}`));
check('5b. Oefende invul/open yok', alle.filter(a=>!a.exam&&['invul','open'].includes(a.v.type)).map(a=>`${a.owner}#${a.n} (${a.v.type})`));
check('6. Soru metninde numara oneki yok', alle.filter(a=>/^\s*\d+\.\s/.test(a.v.vraag)).map(a=>`${a.owner}#${a.n}: ${a.v.vraag.slice(0,50)}`));
check('7. Her soruda uitleg var', alle.filter(a=>norm(a.v.uitleg).length<15).map(a=>`${a.owner}#${a.n}`));

const yapi=[];alle.forEach(a=>{const v=a.v,tag=`${a.owner}#${a.n}`;
  if(v.type==='mc'){if(!Array.isArray(v.opties)||v.opties.length<2)yapi.push(tag+': opties eksik');
    else{if(!Number.isInteger(v.antwoord)||v.antwoord<0||v.antwoord>=v.opties.length)yapi.push(tag+': antwoord index gecersiz');
      const s=v.opties.map(x=>String(x).replace(/<[^>]+>/g,'').toLowerCase().trim());
      if(new Set(s).size!==s.length)yapi.push(tag+': ayni sik iki kez')}}
  else if(v.type==='waaronwaar'){if(typeof v.antwoord!=='boolean')yapi.push(tag+': antwoord boolean degil')}
  else if(v.type==='invoer'||v.type==='invul'){if(typeof v.antwoord!=='string'||!v.antwoord.trim())yapi.push(tag+': antwoord string degil')}
  else if(v.type==='open'){if(!Array.isArray(v.sleutelwoorden)||!v.sleutelwoorden.length)yapi.push(tag+': sleutelwoorden yok');
    if(!Number.isInteger(v.minTreffers)||v.minTreffers<1)yapi.push(tag+': minTreffers gecersiz');
    else if(Array.isArray(v.sleutelwoorden)&&v.minTreffers>v.sleutelwoorden.length)yapi.push(tag+': minTreffers > sleutelwoorden');
    (v.sleutelwoorden||[]).forEach(s=>{const w=norm(String(s).split('/')[0]);if(w.length>4&&norm(v.vraag).includes(w))yapi.push(tag+`: sleutelwoord "${s}" soruda geciyor`)})
    // nakijken maakt van "21.000" "21 000": wie "21000" typt, mist de sleutel zonder puntloze variant
    ;(v.sleutelwoorden||[]).forEach(s=>{const alts=String(s).split('/').map(x=>x.trim());alts.forEach(x=>{
      if(/^\d{1,3}(\.\d{3})+$/.test(x)&&!alts.includes(x.replace(/\./g,'')))yapi.push(tag+`: sleutelwoord "${x}" noktasiz "${x.replace(/\./g,'')}" olmadan`)})})}
  else yapi.push(tag+`: bilinmeyen type '${v.type}'`)});
/* kural 8 istisnasi yalniz "soruda geciyor" uyarisi icin (okuduğunu anlama: cevap alintidaki metinde) */
const yapiVrij=yapi.filter(t=>/soruda geciyor$/.test(t)&&vrij('8',[t.split(':')[0]]));istisna+=yapiVrij.length;
check('8. Soru yapisi sozlesmeye uygun', yapi.filter(t=>!yapiVrij.includes(t)), yapiVrij.length?`${yapiVrij.length} bilincli istisna`:'');

// onderwerp = EN AZ 8 soru (fazlasi serbest: ekstra alistirma sorusu silinmez);
// proeftoets = TAM 20 soru (sinav uzunlugu her derste ayni kalmali — 2026-09-13 karari, gevsetme geri alindi).
check('9. Soru sayilari (onderwerp \u2265 8 / proeftoets = 20)',
  [...OO.filter(o=>(o.vragen||[]).length<8).map(o=>`${o.id}: ${(o.vragen||[]).length} vraag (min 8)`),
   ...EE.filter(e=>(e.vragen||[]).length!==20&&!vrij('9',[e.id])).map(e=>`${e.id}: ${(e.vragen||[]).length} vraag (moet 20 zijn)`)]);
check('10. theorie ≥1500 karakter', OO.filter(o=>String(o.theorie||'').length<1500).map(o=>`${o.id}: ${String(o.theorie||'').length}b`));
// registerExamen exams.js'te tanimli: ondan ONCE yuklenen sinav dosyasi sessizce kaybolur (2026-12-01: frans 41–80 iki hafta gorunmedi)
const examsPos=html.search(/<script src="js\/exams\.js/);
check('11. index.html bagli', [...files.filter(f=>!refs.includes('js/data/'+f)).map(f=>'bagli degil: '+f),
  ...(examsPos<0?[]:files.filter(f=>{const i=html.indexOf('"js/data/'+f);return i>=0&&i<examsPos&&/registerExamen\(/.test(fs.readFileSync(path.join(base,'js','data',f),'utf8'))}).map(f=>'exams.js\'ten once yukleniyor: '+f))]);

// 12-15: 2026-09-12 denetiminde bulunan, 1-11'in yakalamadigi kusurlar (bkz. tools/README.md)
const teksten=[];[...OO,...EE].forEach(x=>{const walk=(o,p)=>{if(typeof o==='string')teksten.push({tag:x.id,p,s:o});
  else if(Array.isArray(o))o.forEach((y,i)=>walk(y,p+'['+i+']'));else if(o&&typeof o==='object')for(const k in o)walk(o[k],p?p+'.'+k:k)};walk(x,'')});
const kort=(t,m)=>`${t.tag} ${t.p}: …${t.s.slice(Math.max(0,m.index-25),m.index+45).replace(/[\x00-\x1f]/g,'¿')}…`;
// Projede KaTeX/MathJax yok: "$F_{res}$" ogrenciye aynen gorunur. Duz metin + <sub>/<sup> kullan.
const LATEX=/\$[^$]*(?:\\[a-zA-Z]+|[_^]\{)[^$]*\$|\\(?:frac|text|cdot|times|Delta|approx)\b/;
check('12. Ham LaTeX yok', teksten.filter(t=>LATEX.test(t.s)).map(t=>kort(t,t.s.match(LATEX))));
// Uretec shell'de "$1", "$F_z", "$$" gibi ifadeleri degisken sanip yutunca: "( = 900 N)", "($)", "bash{", \t/\f kalintisi
const BOZUK=/[\x00-\x08\x0b-\x0c\x0e-\x1f\t]|\(\s*\$\s*\)|\(\s+=\s|\bbash\{/;
check('13. Bozuk metin yok (stuurteken / yutulmus $-degisken)', teksten.filter(t=>BOZUK.test(t.s)).map(t=>kort(t,t.s.match(BOZUK))));
// Motor [..] isaretini bosluga cevirmez: "heet de [restwaarde]" cevabi ekrana basar
// 2026-09-24: ayni sizinti duz (haakjes) ile de: "'____ (praat) français!' (parle)", "(met lidwoord, la crêpe)".
// Parantez "x of y" / "x/y" secimi sunuyorsa sayilmaz. Yanlis pozitif (NL=DE "rechts", "(to turn)") → istisna, kural 14.
const lekHaakjes=v=>{if(!['invul','invoer'].includes(v.type))return null;const q=norm(v.vraag).replace(/[‘’]/g,"'");
  const groepen=[...q.matchAll(/\(([^()]*)\)/g)].map(m=>m[1]).filter(g=>!/\bof\b|\bor\b|\/|\bou\b|\boder\b/.test(g));
  return String(v.antwoord).split('|').map(a=>norm(a).replace(/[‘’]/g,"'")).filter(a=>a.length>=3&&!/^[\d.,\s]+$/.test(a))
    .find(a=>groepen.some(g=>new RegExp("(^|[^\\p{L}'])"+a.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+"($|[^\\p{L}])",'u').test(g)))||null};
const lek=[...alle.filter(a=>a.v.type==='invul'&&/\[[^\]]+\]/.test(a.v.vraag)).map(a=>({k:`${a.owner}#${a.n}`,t:a.v.vraag.match(/\[[^\]]+\]/)[0]})),
  ...alle.map(a=>({a,h:lekHaakjes(a.v)})).filter(x=>x.h).map(({a,h})=>({k:`${a.owner}#${a.n}`,t:`(… ${h} …)`}))];
const lekVrij=lek.filter(x=>vrij('14',[x.k]));istisna+=lekVrij.length;
check('14. invul/invoer: cevap soruda [haken] ya da (haakjes) icinde degil', lek.filter(x=>!lekVrij.includes(x)).map(x=>`${x.k}: ${x.t}`), lekVrij.length?`${lekVrij.length} bilincli istisna`:'');
// Kapidan gecmek icin ifadeyi degistirmeden antwoord'u cevirmek: uitleg "Onwaar: Waar." ile ele verir
const ZEGT_WAAR=/^(waar|juist|true|right|correct|richtig|vrai)\b/i, ZEGT_ONWAAR=/^(onwaar|niet waar|fout|false|wrong|incorrect|falsch|faux)\b/i;
check('15. waaronwaar: uitleg antwoord ile celismiyor', wow.filter(a=>{const u=norm(a.v.uitleg);
  return /^(onwaar|waar)\s*[:.]\s*(waar|onwaar)\b/i.test(u)||(ZEGT_WAAR.test(u)&&a.v.antwoord===false)||(ZEGT_ONWAAR.test(u)&&a.v.antwoord===true)})
  .map(a=>`${a.owner}#${a.n} (antwoord ${a.v.antwoord}): ${norm(a.v.uitleg).slice(0,50)}`));
// Betikle toplu uretimde cevap sirasi sablondan gelir: "012301230123" kural 3'u (dagilim) gecer ama sira kalipli.
// (2026-09-23: aardrijkskunde H3-H5 ve frans U4-U7.) Yalniz ≥6 mc'li dosyalar; kisa dizide rastlanti cok.
// Iki motor da siklari karistirir (oefen: 2026-09-24, engine.js schudOpties); kural veri temizligi icin.
// Istisna (id bazli) yalniz yayindaki eski SINAVLAR icin: denemeler orijinal indeksle kayitli, sira degisirse review bozulur.
// Onderwerp'e istisna yazma: oefenmotor soru basina cevap saklamaz, sirasi her zaman duzeltilebilir.
const KALIP_MIN=6,sirasi=x=>(x.vragen||[]).filter(v=>v.type==='mc').map(v=>v.antwoord);
const kalip=[],perSira={},kalipVrij=[...OO,...EE].filter(x=>vrij('16',[x.id])).length;istisna+=kalipVrij;
[...OO,...EE].filter(x=>!vrij('16',[x.id])).forEach(x=>{const s=sirasi(x);if(s.length<KALIP_MIN)return;
  const n=Math.max(...(x.vragen||[]).filter(v=>v.type==='mc').map(v=>(v.opties||[]).length));
  const per=[2,3,4].find(p=>s.every((a,i)=>i<p||a===s[i-p]));
  const stap=s.slice(1).filter((a,i)=>a===(s[i]+1)%n).length/(s.length-1);
  if(per)kalip.push(`${x.id}: ${s.join('')} (periyot ${per})`);
  else if(stap>=0.6)kalip.push(`${x.id}: ${s.join('')} (gecislerin %${(100*stap).toFixed(0)}'i +1)`);
  (perSira[s.join('')]=perSira[s.join('')]||[]).push(x.id)});
Object.entries(perSira).filter(([,ids])=>ids.length>=3).forEach(([s,ids])=>kalip.push(`${ids.length} dosyada ayni sira ${s}: ${ids.slice(0,4).join(', ')}${ids.length>4?' …':''}`));
check('16. mc cevap sirasi kalipsiz (0123-dongusu / ayni sira yok)', kalip, kalipVrij?`${kalipVrij} yayindaki eski sinav istisna`:'');

// Uretilen mc'de dogru sik cogu zaman en uzun sik oluyor (2026-09-25: aardrijkskunde %90, engels %85):
// Duru soruyu okumadan en uzunu secerek yuksek not alir. Karistirma bunu gizlemez. Yalniz ≥6 mc'li dosyalar;
// dogru sik TEK BASINA en uzunsa sayilir, esik dosya basi %50 (rastlantida ~%25).
// Istisna (id bazli) yayindaki eski sinavlar + 2026-09-25'teki onderwerp birikimi (TASK-22) icin.
const strip=s=>String(s||'').replace(/<[^>]+>/g,'').trim();
const langVrij=[...OO,...EE].filter(x=>vrij('17',[x.id])).length;istisna+=langVrij;
const lang=[];[...OO,...EE].filter(x=>!vrij('17',[x.id])).forEach(x=>{const m=(x.vragen||[]).filter(v=>v.type==='mc'&&Array.isArray(v.opties));
  if(m.length<KALIP_MIN)return;
  const l=m.filter(v=>{const L=v.opties.map(o=>strip(o).length);return L.every((y,i)=>i===v.antwoord||y<L[v.antwoord])}).length;
  if(l/m.length>0.5)lang.push(`${x.id}: ${l}/${m.length} mc'de dogru sik en uzun`)});
check('17. dogru mc siki en uzun sik degil (dosya basi ≤%50)', lang, langVrij?`${langVrij} istisna (yayinda / TASK-22)`:'');

console.log(`\n  SONUC: ${passes} gecti, ${fails} kaldi`);
process.exit(fails?1:0);
