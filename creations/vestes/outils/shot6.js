const{chromium}=require('playwright');const D='/tmp/claude-0/s/318548702275/scratchpad/v3/',U='file:///home/user/E-commerce/creations/vestes/personnalisateur.html';
const BG='background:radial-gradient(90% 75% at 32% 18%,#dedad4,#b5b0a9 52%,#7f7a73)';
(async()=>{const b=await chromium.launch();
const ouvrir=async o=>{const p=await b.newPage(o);p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log('CON',m.text()));await p.goto(U);await p.waitForFunction(()=>document.querySelector('#veste').dataset.pret);return p};
const etat=async(p,c,v,f)=>{await p.evaluate(([c,v,f])=>{const e=veste.lire();document.querySelector('#veste').dataset.pret='';e.c=c;e.v=v;e.F[v]={...e.F[v],ink:'',...f};veste.mettre(e)},[c,v,f]);await p.waitForFunction(()=>document.querySelector('#veste').dataset.pret)};
const planche=async(L,out,W,n)=>{const p=await ouvrir({viewport:{width:1300,height:900}}),R=[];for(const x of L){await etat(p,...x);R.push(await p.evaluate(()=>document.querySelector('#veste').toDataURL('image/webp',.92)))}
await p.setViewportSize({width:W*n,height:Math.round(W*1.05*Math.ceil(L.length/n))});await p.setContent(`<body style="margin:0;display:grid;grid-template-columns:repeat(${n},${W}px)">`+R.map(x=>`<div style="${BG};height:${W*1.05}px;display:grid;place-items:center"><img src="${x}" style="width:96%"></div>`).join(''));await p.waitForTimeout(300);await p.screenshot({path:D+out,type:'jpeg',quality:90});await p.close()};
const k='k_'+'龍'.codePointAt(0);
const N=(c,d,o)=>[c,'back',{g:14,d,...o}];
const A=[[0,'back',{g:27,d:'c13',t1:'MARSEILLE'}],N(0,'c95'),N(0,'c94',{ink:'#ff7a1a'}),N(1,'c93'),N(0,'rien100'),N(0,'v2v'),N(1,'maghrebi'),N(0,'orbi')];
const B=[N(2,'c75'),N(4,'rien100'),N(3,'v2v'),N(0,'c91'),N(6,'c78'),N(5,'c92'),[0,'front',{g:4,d:'maghrebi',t1:'YANIS'}],[0,'left',{g:1,d:'c95'}]];
await Promise.all([planche(A,'p6a.jpg',620,4),planche(B,'p6b.jpg',620,4),(async()=>{const p=await ouvrir({viewport:{width:390,height:844},deviceScaleFactor:2});
const pret=async()=>{await p.waitForTimeout(700)};
await p.screenshot({path:D+'m1.png'});
await p.check('[name=cat][value=manga]',{force:true}).catch(()=>{});await p.evaluate(()=>document.querySelector('[name=cat][value=manga]').click());await p.evaluate(()=>document.querySelector('[name=d][value=g_oni]').click());await p.fill('#t1','YANIS');await pret();
await p.evaluate(()=>scrollTo(0,250));await p.waitForTimeout(100);await p.screenshot({path:D+'m2.png'});
await p.evaluate(()=>scrollTo(0,1080));await p.waitForTimeout(100);await p.screenshot({path:D+'m3.png'});
await p.setInputFiles('#file','/home/user/E-commerce/creations/vestes/zoom-v3.jpg');await pret();await p.click('text=Valider ma veste');console.log(await p.textContent('#recap'));
await p.check('#droit');await p.click('text=Valider ma veste');console.log(await p.textContent('#recap'));
await p.setInputFiles('#file',{name:'x.png',mimeType:'image/png',buffer:Buffer.from('nul')});await pret();console.log('err:',await p.textContent('#err'));
await p.evaluate(()=>scrollTo(0,0));for(let i=0;i<12;i++)await p.click('#hasard');await pret();console.log('w',await p.evaluate(()=>[document.documentElement.scrollWidth,Object.keys(veste.lire().F).length]));
const s=await p.evaluate(async()=>{const e=[];for(const c of document.querySelectorAll('[name=cat]')){c.click();e.push(c.value+':'+(document.querySelectorAll('[name=d]').length-1))}return e.join(' ')});console.log(s)})(),
(async()=>{const p=await ouvrir({viewport:{width:1280,height:860}});await p.screenshot({path:D+'d1.png'})})()]);await b.close()})()
