// node creations/vander/carrousels/fabriquer.js  -> images 1080x1350 dans A, B, C
const fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const R=path.resolve(__dirname,'../../..'),G='photos/ensemble-gilet-reversible/ensemble-gilet-reversible-',V='photos/ensemble-veste-reversible/ensemble-veste-reversible-',T='boutique/theme-images/';
const D='Livré en 10 à 15 jours ouvrés.';
const C={
A:[[T+'vander-gilets-6-couleurs.jpg','Ces gilets ont une autre couleur à l’intérieur. Devine.'],[G+'kaki-6-gilet-seul.jpg','Kaki dehors. Et dedans ?'],[G+'kaki-3-cote-clair.jpg','Crème.'],[V+'marron-6-veste-seule.jpg','Et la veste marron ?'],[V+'marron-3-cote-clair.jpg','Camel. Tu l’avais ?'],[G+'bordeaux-7-gilet-ouvert.jpg','On retourne. On referme.'],[G+'bordeaux-5-a-plat.jpg','Ensemble hollandais 3 pièces.',D]],
B:[[[G+'noir-1-face.jpg','photos/ensemble-2-pieces/ensemble-2-pieces-noir-1-face.jpg'],'Ensemble hollandais : gilet ou veste ?'],[G+'noir-5-a-plat.jpg','3 pièces : gilet, haut, pantalon.'],[V+'gris-5-a-plat.jpg','2 pièces : veste, pantalon.','Le haut n’est pas compris.'],[G+'noir-3-cote-clair.jpg','Le gilet a deux faces.'],[V+'noir-3-cote-clair.jpg','La veste aussi.','Sans rembourrage : pour la mi-saison.'],[T+'vander-collection.jpg','Tu prends lequel ?',D]],
C:[[T+'vander-ensemble-kaki-porte.jpg','4 moments où un costume fait trop.'],[G+'marine-1-face.jpg','Le déjeuner chez ses parents.'],[G+'gris-1-face.jpg','Le bureau du vendredi.'],[G+'bordeaux-1-face.jpg','L’anniversaire au restaurant.'],[G+'marron-1-face.jpg','Le premier rendez-vous.'],[G+'kaki-2-ouvert.jpg','Le gilet a deux faces.',D+' Pense-y avant la date.']]};
const src=f=>{const p=path.join(R,f);if(!fs.existsSync(p))throw Error('Photo absente : '+f);return 'data:image/'+(p.endsWith('png')?'png':'jpeg')+';base64,'+fs.readFileSync(p).toString('base64')};
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});
for(const[k,L]of Object.entries(C)){fs.mkdirSync(path.join(__dirname,k),{recursive:true});
for(const[i,[f,t,s0]]of L.entries()){const s=i?s0:'Photos de présentation retouchées.';const im=[].concat(f);
await p.setContent(`<style>*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#f3efe8;font-family:Georgia,'DejaVu Serif',serif;color:#1d1b18;display:flex;flex-direction:column}
.i{flex:1;min-height:0;display:flex;gap:12px}.i img{flex:1;min-width:0;height:100%;object-fit:cover;object-position:${/collection|6-couleurs/.test(im[0])?'50% 50%':/1-face|porte|2-ouvert/.test(im[0])?'50% 0':'50% 30%'}}
.t{padding:44px 64px 120px}h1{font-size:62px;line-height:1.12;font-weight:600;text-wrap:balance}h2{font:400 36px/1.3 'DejaVu Sans',sans-serif;margin-top:16px;color:#5b554c}</style>
<div class=i>${im.map(x=>`<img src="${src(x)}">`).join('')}</div><div class=t><h1>${t.replace(/ ([:?!])/g,'\u00a0$1')}</h1>${s?`<h2>${s}</h2>`:''}</div>`);
await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode())));
await p.screenshot({path:path.join(__dirname,k,`${i+1}.jpg`),type:'jpeg',quality:88});}}
await b.close()})();
