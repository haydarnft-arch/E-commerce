const t=require('topojson-client'),fs=require('fs'),G=t.feature(...(w=>[w,w.objects.countries])(JSON.parse(fs.readFileSync('../geo/package/countries-50m.json'))));
const N={sn:'Senegal',ml:'Mali',cm:'Cameroon',cd:'Dem. Rep. Congo',cg:'Congo',gn:'Guinea',ht:'Haiti',it:'Italy',es:'Spain',fr:'France',pt:'Portugal',ci:"Côte d'Ivoire"};const o={};
for(const k in N){const f=G.features.find(f=>f.properties.name===N[k]);if(!f){console.log('??',k);continue}
let P=f.geometry.type=='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates;const A=p=>Math.abs(p[0].reduce((s,q,i,a)=>{const r=a[(i+1)%a.length];return s+q[0]*r[1]-r[0]*q[1]},0));P.sort((a,b)=>A(b)-A(a));
if(k=='fr')P=[P[0],...P.slice(1).filter(p=>p[0][0][0]>8&&p[0][0][0]<10&&p[0][0][1]>41)];else P=P.filter(p=>A(p)>A(P[0])*(k=='es'?.2:.02));
o[k]=P.map(p=>p[0])}fs.writeFileSync('cartes.json',JSON.stringify(o));
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1000,height:1000}});
const g=require('../ic/_iconify-json_game-icons/package/icons.json').icons,F=require('../ic/_iconify-json_fluent-emoji-high-contrast/package/icons.json').icons;
console.log(Object.keys(g).filter(x=>/elephant|olive|sphere|shield-/.test(x)).join(' '),Object.keys(F).filter(x=>/eleph|key|olive/.test(x)).join(' '));
for(const [n,b2,v] of [['ele1',g.elephant?.body,512],['ele3',g['elephant-head']?.body,512],['ele2',F.elephant?.body,32]])if(b2){await p.setContent(`<body style="margin:0;background:#000;color:#fff"><svg width="1000" height="1000" viewBox="0 0 ${v} ${v}">${b2}</svg>`);await p.screenshot({path:'i_'+n+'.png'})}
const al=fs.readFileSync('node_modules/flag-icons/flags/1x1/al.svg','utf8').replace(/fill="#e41e20"/gi,'fill="#000"').replace(/fill="red"/g,'fill="#000"');console.log(al.slice(0,300));
await p.setContent(`<body style="margin:0;background:#fff">${fs.readFileSync('node_modules/flag-icons/flags/1x1/al.svg','utf8').replace('<svg','<svg width=1000 height=1000')}`);await p.screenshot({path:'al.png'});await b.close()})()
