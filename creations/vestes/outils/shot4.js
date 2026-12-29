const{chromium}=require('playwright');const D='/tmp/claude-0/s/318548702275/scratchpad/v3/',U='file:///home/user/E-commerce/creations/vestes/personnalisateur.html';
const BG='background:radial-gradient(90% 75% at 32% 18%,#dedad4,#b5b0a9 52%,#7f7a73)';
(async()=>{const b=await chromium.launch();
const ouvrir=async o=>{const p=await b.newPage(o);p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log('CON',m.text()));await p.goto(U);await p.waitForFunction(()=>document.querySelector('#veste').dataset.pret);return p};
const etat=async(p,c,v,f)=>{await p.evaluate(([c,v,f])=>{const e=veste.lire();document.querySelector('#veste').dataset.pret='';e.c=c;e.v=v;e.F[v]={...e.F[v],d:'',ink:'',z:100,dx:0,dy:0,rot:0,haut:'',bas:'',font:'Dos',tink:'',tt:100,arc:0,...f};veste.mettre(e)},[c,v,f]);await p.waitForFunction(()=>document.querySelector('#veste').dataset.pret)};
const planche=async(L,out,W,n)=>{const p=await ouvrir({viewport:{width:1300,height:900}}),R=[];for(const x of L){await etat(p,...x);R.push(await p.evaluate(()=>document.querySelector('#veste').toDataURL('image/webp',.92)))}
await p.setViewportSize({width:W*n,height:Math.round(W*1.05*Math.ceil(L.length/n))});await p.setContent(`<body style="margin:0;display:grid;grid-template-columns:repeat(${n},${W}px)">`+R.map(x=>`<div style="${BG};height:${W*1.05}px;display:grid;place-items:center"><img src="${x}" style="width:96%"></div>`).join(''));await p.waitForTimeout(300);await p.screenshot({path:D+out,type:'jpeg',quality:90});await p.close()};
const k='k_'+'龍'.codePointAt(0);
const A=[[0,'back',{d:'roi',haut:'La Jungle',font:'Got',ink:'#ffd21f',tink:'#ffd21f'}],[3,'back',{d:'albanie',haut:'ARDIT'}],[3,'back',{d:'turquie',haut:'EMRE'}],[1,'back',{d:'g_cobra',haut:'VENIN',font:'Tag',ink:'#1fae4b'}],
[0,'back',{d:'equipage',haut:'MON ÉQUIPAGE',font:'Man',arc:1}],[2,'back',{d:'g_mighty_force',haut:'AURA',font:'Man',ink:'#ffd21f',tink:'#ffd21f'}],[0,'back',{d:k,haut:'RYU',ink:'#d81e2c'}],[4,'back',{d:'g_heart_on_fire',haut:'Sans coeur',font:'Got'}]];
const B=[[5,'back',{d:'g_gorilla',haut:'BESTIAL',bas:'93',font:'Col'}],[6,'back',{d:'quartier',haut:'BLOC',bas:'13'}],[0,'back',{haut:'Papa',bas:'10',font:'Col'}],[1,'back',{d:'g_oni',haut:'KENZO',bas:'最強'.slice(0,0)+'SHONEN'}],[0,'front',{d:'roi',haut:'YANIS',bas:'JUNGLE',ink:'#ffd21f'}],[0,'left',{d:k,ink:'#d81e2c',bas:'RYU'}],[0,'right',{bas:'13',font:'Col'}],[3,'back',{d:'g_burning_skull',haut:'ENFER',arc:1,z:120}]];
await Promise.all([planche(A,'p4a.jpg',620,4),planche(B,'p4b.jpg',620,4),(async()=>{const p=await ouvrir({viewport:{width:390,height:844},deviceScaleFactor:2});
const pret=async()=>{await p.waitForTimeout(700)};
await p.screenshot({path:D+'m1.png'});
await p.check('[name=cat][value=manga]',{force:true}).catch(()=>{});await p.evaluate(()=>document.querySelector('[name=cat][value=manga]').click());await p.evaluate(()=>document.querySelector('[name=d][value=g_oni]').click());await p.fill('#haut','YANIS');await p.fill('#r-z','120');await pret();
await p.evaluate(()=>scrollTo(0,430));await p.waitForTimeout(100);await p.screenshot({path:D+'m2.png'});
await p.evaluate(()=>scrollTo(0,1150));await p.waitForTimeout(100);await p.screenshot({path:D+'m3.png'});
await p.setInputFiles('#file','/home/user/E-commerce/creations/vestes/zoom-v3.jpg');await pret();await p.click('text=Valider ma veste');console.log(await p.textContent('#recap'));
await p.check('#droit');await p.click('text=Valider ma veste');console.log(await p.textContent('#recap'));
await p.setInputFiles('#file',{name:'x.png',mimeType:'image/png',buffer:Buffer.from('nul')});await pret();console.log('err:',await p.textContent('#err'));
await p.evaluate(()=>scrollTo(0,0));for(let i=0;i<12;i++)await p.click('#hasard');await pret();console.log('w',await p.evaluate(()=>[document.documentElement.scrollWidth,Object.keys(veste.lire().F).length]));
const s=await p.evaluate(async()=>{const e=[];for(const c of document.querySelectorAll('[name=cat]')){c.click();e.push(c.value+':'+(document.querySelectorAll('[name=d]').length-1))}return e.join(' ')});console.log(s)})(),
(async()=>{const p=await ouvrir({viewport:{width:1280,height:860}});await p.screenshot({path:D+'d1.png'})})()]);await b.close()})()
