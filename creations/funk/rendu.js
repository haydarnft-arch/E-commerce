// node rendu.js DOSSIER            -> 4 morceaux en parallèle : DOSSIER/part0..3.mp4
// node rendu.js DOSSIER img 3.2,7  -> images fixes aux mesures données
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process'),path=require('path');
const [,,W,mode,list]=process.argv,N=5400,J=4;
(async()=>{const br=await chromium.launch({args:['--allow-file-access-from-files']}),P=JSON.parse(fs.readFileSync(W+'/partition.json'));
const page=async()=>{const p=await br.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>{console.error('ERREUR',e.message);process.exitCode=1});await p.goto('file://'+path.resolve(__dirname,'clip.html'));await p.evaluate(x=>init(x),P);return p};
const shot=(p,i)=>p.evaluate(i=>{image(i);return cv.toDataURL('image/jpeg',.94).slice(23)},i).then(s=>Buffer.from(s,'base64'));
if(mode==='img'){const p=await page();for(const m of list.split(',')){const t0=Date.now();fs.writeFileSync(`${W}/img_${(+m).toFixed(2).padStart(5,'0')}.jpg`,await shot(p,Math.floor(m*P.bar*30)))}}
else await Promise.all([...Array(J).keys()].map(async j=>{const p=await page(),a=N/J*j,b=N/J*(j+1),f=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','14','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',`${W}/part${j}.mp4`],{stdio:['pipe','inherit','inherit']});
 for(let i=a;i<b;i++){if(!f.stdin.write(await shot(p,i)))await new Promise(r=>f.stdin.once('drain',r));if((i-a)%300===0)console.log('morceau',j,i-a,'/',b-a)}f.stdin.end();await new Promise(r=>f.on('close',r))}));
await br.close()})();
