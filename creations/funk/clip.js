// Clip « Patins de minuit » : tout est dessiné à partir de la partition (P). image(i) dessine l'image i à 30 i/s.
const cv=document.getElementById('c'),W=1920,H=1080;let c=cv.getContext('2d');
const K={n:'#1C0D28',p:'#4B1A4E',r:'#E5361C',o:'#F67C28',m:'#FBBE38',c:'#FFEED0',t:'#0C9A95',s:'#FF8DAE',b:'#7A3B22',bd:'#5C2917',h:'#24101A'};
const STR=[K.r,K.o,K.m,K.c,K.t],PI=Math.PI,sin=Math.sin,cos=Math.cos,abs=Math.abs,max=Math.max,min=Math.min,fl=Math.floor;
const cl=(x,a=0,b=1)=>max(a,min(b,x)),mix=(a,b,k)=>a+(b-a)*k,ss=x=>{x=cl(x);return x*x*(3-2*x)},back=x=>{x=cl(x);const s=1.9;x-=1;return x*x*((s+1)*x+s)+1};
const rnd=n=>{const x=sin(n*127.1+311.7)*43758.5453;return x-fl(x)};
let P,BAR,E;
const last=(L,t)=>{let a=0,b=L.length;while(a<b){const m=(a+b)>>1;L[m][0]<=t?a=m+1:b=m}return a-1};
const env=(k,t,d=9)=>{const i=last(E[k],t);return i<0?0:Math.exp(-(t-E[k][i][0])*d)*(k==='snare'||k==='kick'?E[k][i][1]:1)};
const snr=(t,d=9)=>{let i=last(E.snare,t);while(i>=0&&E.snare[i][1]<.5)i--;return i<0?0:Math.exp(-(t-E.snare[i][0])*d)};
const spec=t=>P.sp[cl(fl(t*30),0,P.sp.length-1)];
const poly=(a,f)=>{c.beginPath();a.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();if(f){c.fillStyle=f;c.fill()}};
const circ=(x,y,r,f)=>{c.beginPath();c.arc(x,y,max(0,r),0,7);c.fillStyle=f;c.fill()};
const ell=(x,y,a,b,f,r=0)=>{c.beginPath();c.ellipse(x,y,max(0,a),max(0,b),r,0,7);c.fillStyle=f;c.fill()};
const rr=(x,y,w,h,r,f)=>{c.beginPath();c.roundRect(x,y,w,h,r);if(f){c.fillStyle=f;c.fill()}};
const bg=f=>{c.fillStyle=f;c.fillRect(-200,-200,W+400,H+400)};
const line=(a,w,col,cap='round')=>{c.beginPath();a.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.lineWidth=w;c.strokeStyle=col;c.lineCap=cap;c.lineJoin='round';c.stroke()};
const txt=(s,x,y,z,f,al='center',ft='Shrikhand')=>{c.font=`${ft==='Shrikhand'?400:700} ${z}px ${ft==='Shrikhand'?'Shrikhand':'"Archivo Narrow"'}`;c.textAlign=al;c.textBaseline='alphabetic';c.fillStyle=f;c.fillText(s,x,y)};
// ---------------- personnage ----------------
const LOOK=[{sh:K.r,pa:K.c,sk:K.b,sd:K.bd,ha:K.h,bo:K.m,wh:K.r,ba:K.m,co:K.m},{sh:K.t,pa:K.m,sk:'#A5603A',sd:'#834727',ha:'#1a0c14',bo:K.c,wh:K.t,ba:K.r,co:K.c},{sh:K.m,pa:K.r,sk:'#5E2F1D',sd:'#472112',ha:'#170a10',bo:K.t,wh:K.c,ba:K.t,co:K.r},{sh:K.s,pa:K.t,sk:'#8A4A2C',sd:'#6b361e',ha:'#200f17',bo:K.r,wh:K.m,ba:K.c,co:K.c},{sh:K.o,pa:K.p,sk:'#6B3520',sd:'#4f2514',ha:'#190b12',bo:K.c,wh:K.s,ba:K.s,co:K.m}];
const ik=(a,b,l1,l2,d)=>{let dx=b[0]-a[0],dy=b[1]-a[1],D=Math.hypot(dx,dy)||1,m=l1+l2-.5;if(D>m){b=[a[0]+dx*m/D,a[1]+dy*m/D];dx=b[0]-a[0];dy=b[1]-a[1];D=m}
 const q=(l1*l1-l2*l2+D*D)/(2*D),h=Math.sqrt(max(0,l1*l1-q*q));return[[a[0]+dx*q/D+d*dy*h/D,a[1]+dy*q/D-d*dx*h/D],b]};
const limb=(a,b,w1,w2,f,r2=1)=>{const an=Math.atan2(b[1]-a[1],b[0]-a[0]),nx=-sin(an),ny=cos(an);poly([[a[0]+nx*w1/2,a[1]+ny*w1/2],[b[0]+nx*w2/2,b[1]+ny*w2/2],[b[0]-nx*w2/2,b[1]-ny*w2/2],[a[0]-nx*w1/2,a[1]-ny*w1/2]],f);circ(a[0],a[1],w1/2,f);if(r2)circ(b[0],b[1],w2/2,f)};
const shade=(h,k)=>{const v=parseInt(h.slice(1),16);return'#'+[v>>16,v>>8&255,v&255].map(x=>fl(x*k).toString(16).padStart(2,'0')).join('')};
// pose : [hancheX, hancheY, inclinaison, pied1 x,y, pied2 x,y, main1 x,y, main2 x,y, tête, genou1, genou2, coude1, coude2, angle pied1, angle pied2, profil]
function fig(x,y,s,p,L,o={}){
 const f=o.flat,q=k=>f||k,fp=o.flip||1;c.save();c.translate(x,y);if(o.rot)c.rotate(o.rot);c.scale(fp*s,s);
 const pr=p[18],hip=[p[0],-236+p[1]],l=p[2],up=[sin(l),-cos(l)],rt=[cos(l),sin(l)],at=(u,r)=>[hip[0]+up[0]*u+rt[0]*r,hip[1]+up[1]*u+rt[1]*r];
 const sw=mix(38,15,pr),hw=mix(17,6,pr),s1=at(118,-sw),s2=at(118,sw),h1=at(2,-hw),h2=at(2,hw);
 const leg=(h,fx,fy,kn,an,dark)=>{const[k,e]=ik(h,[fx,-46+fy],98,98,kn),pa=q(dark?shade(L.pa,.8):L.pa),bo=q(dark?shade(L.bo,.8):L.bo);
  c.save();c.translate(e[0],e[1]);c.rotate(an);
  for(const wx of[-20,20]){circ(wx,36,12,q(dark?shade(L.wh,.8):L.wh));if(!f)circ(wx,36,4,K.n)}
  if(!f){c.fillStyle='#d9c7a8';c.fillRect(-30,20,62,7)}
  c.beginPath();c.moveTo(-20,-22);c.lineTo(14,-22);c.lineTo(17,-4);c.quadraticCurveTo(46,0,45,21);c.lineTo(-23,21);c.closePath();c.fillStyle=bo;c.fill();
  if(!f){line([[16,-3],[27,3]],3,K.n);line([[11,-10],[23,-4]],3,K.n);ell(47,24,8,7,q(L.wh))}c.restore();
  limb(h,k,50,37,pa);const e2=[mix(k[0],e[0],1.02),mix(k[1],e[1],1.02)];limb(k,e2,37,66,pa,0);
  if(!f){const a=Math.atan2(e2[1]-k[1],e2[0]-k[0]);line([[mix(h[0],k[0],.2),mix(h[1],k[1],.2)],k,e2],4,shade(L.pa,dark?.66:.84))}};
 const arm=(a,hx,hy,el,dark)=>{const[e,h]=ik(a,[a[0]+hx,a[1]+hy],70,66,el),sh=q(dark?shade(L.sh,.78):L.sh),sk=q(dark?L.sd:L.sk);
  limb(e,h,20,15,sk);circ(h[0],h[1],12,sk);const an=Math.atan2(h[1]-e[1],h[0]-e[0]);line([[h[0],h[1]],[h[0]+cos(an)*19,h[1]+sin(an)*19]],9,sk);
  limb(a,e,32,30,sh);const c2=[mix(e[0],h[0],.35),mix(e[1],h[1],.35)];limb(e,c2,30,40,sh,0);if(!f)circ(mix(e[0],h[0],.82),mix(e[1],h[1],.82),9.5,L.ba)};
 arm(s1,p[7],p[8],p[14],1);leg(h1,p[3],p[4],p[12],p[16],1);leg(h2,p[5],p[6],p[13],p[17],0);
 // buste
 c.save();c.translate(hip[0],hip[1]);c.rotate(l);const bw=mix(1,.68,pr);
 c.beginPath();c.moveTo(-29*bw,10);c.quadraticCurveTo(-28*bw,-50,-53*bw,-112);c.quadraticCurveTo(-46*bw,-136,-16,-137);c.lineTo(16,-137);c.quadraticCurveTo(46*bw,-136,53*bw,-112);c.quadraticCurveTo(28*bw,-50,29*bw,10);c.closePath();c.fillStyle=q(L.sh);c.fill();
 if(!f){c.fillStyle=K.n;c.fillRect(-29*bw,-2,58*bw,13);c.fillStyle=K.m;c.fillRect(-8+pr*14,-4,17,17);const ox=pr*16;
  poly([[ox-14,-137],[ox+14,-137],[ox+2,-72]],L.sk);poly([[ox-14,-140],[ox-36+pr*14,-116],[ox-9,-98]],L.co);poly([[ox+14,-140],[ox+36,-116],[ox+9,-98]],L.co);circ(ox+2,-88,6,K.m)}
 c.translate(pr*7,-137);c.rotate(p[11]);
 limb([0,4],[0,-16],24,22,q(L.sd));const af=q(L.ha),hy=-52;
 circ(-pr*9,hy-15,61,af);for(let i=0;i<13;i++){const a=PI*.82+i*PI*1.36/12;circ(-pr*9+cos(a)*52,hy-15+sin(a)*52,17,af)}
 if(!f){ell(pr*13,hy+5,30,38,L.sk);if(pr>.5){ell(41,hy+11,8,6,L.sk);ell(-12,hy+10,7,10,L.sd)}else{ell(-30,hy+8,6,9,L.sd);ell(30,hy+8,6,9,L.sd)}
  c.save();c.beginPath();c.ellipse(pr*13,hy+5,31,39,0,0,7);c.clip();c.fillStyle=L.ba;c.fillRect(-60,hy-26,130,13);c.restore();
  const g=pr*15;rr(g-29,hy-7,26,19,7,K.n);rr(g+3,hy-7,26,19,7,K.n);line([[g-5,hy],[g+5,hy]],4,K.n);line([[g-23,hy-1],[g-16,hy-1]],3,K.s);line([[g+9,hy-1],[g+16,hy-1]],3,K.s);
  c.beginPath();c.arc(g,hy+20,13,.15,PI-.15);c.closePath();c.fillStyle=K.c;c.fill()}
 c.restore();arm(s2,p[9],p[10],p[15],0);c.restore()}
const pz=(o)=>[o.hx||0,o.hy||0,o.l||0,...(o.a||[-46,0]),...(o.b||[46,0]),...(o.c||[-60,70]),...(o.d||[60,70]),o.t||0,o.k1??-1,o.k2??1,o.e1??1,o.e2??-1,o.r1||0,o.r2||0,0];
const D0={A:pz({hx:-20,hy:16,l:-.12,a:[-58,0],b:[70,0],c:[-26,96],d:[88,-108],t:.16,e1:1}),B:pz({hx:20,hy:16,l:.12,a:[-70,0],b:[58,0],c:[-88,-108],d:[26,96],t:-.16}),
 C:pz({hy:66,a:[-92,0],b:[92,0],c:[-104,32],d:[104,32],t:0}),D:pz({hy:2,a:[-30,0],b:[30,0],c:[-52,-124],d:[52,-124]}),
 E:pz({hx:-14,hy:14,l:-.2,a:[-20,0],b:[146,-104],c:[-124,-30],d:[96,-70],t:.1,r2:-.55}),e:pz({hx:14,hy:14,l:.2,a:[-146,-104],b:[20,0],c:[-96,-70],d:[124,-30],t:-.1,r1:.55}),
 F:pz({hx:12,hy:34,l:.05,a:[-56,0],b:[50,0],c:[66,62],d:[-34,42],e1:1,e2:-1,t:-.08}),G:pz({hx:-12,hy:34,l:-.05,a:[-50,0],b:[56,0],c:[34,42],d:[-66,62],t:.08}),
 H:pz({hx:0,hy:20,l:0,a:[-60,0],b:[60,0],c:[-130,-12],d:[130,-12]})};
const CHOR='AFBGCDEe',SOLOD='EeCDHAHB';
function dance(t,seq=CHOR,rate=1){const b=t/BAR*4*rate,i=fl(b),u=b-i,k=back(u/.5),n=seq.length,A=D0[seq[((i-1)%n+n)%n]],B=D0[seq[(i%n+n)%n]],p=A.map((v,j)=>mix(v,B[j],k));
 for(const j of[12,13,14,15])p[j]=B[j];const bob=10*(1-cos(b*4*PI))/2;p[1]+=bob;return p}
function roll(t,sp=1){const u=(t/BAR*sp)%1,q=u<.5?0:1,v=(u*2)%1,push=sin(PI*v),A=[-10-118*push,-34*max(0,sin(PI*cl((v-.35)/.65)))],B=[22,0],r=.55*push,sg=q?1:-1,sw=push*sg;
 const f1=q?A:B,f2=q?B:A;return[0,26+10*push,.2+.07*push,f1[0]-8,f1[1],f2[0]+8,f2[1],-30-62*sw,72-18*abs(sw),26+66*sw,72-22*abs(sw),-.12,-1,-1,-1,-1,q?r:0,q?0:r,1]}
// ---------------- décors ----------------
function rays(x,y,n,a,b,r){for(let i=0;i<n;i++){const s=PI*2/n,q=r+i*s;poly([[x,y],[x+cos(q)*2600,y+sin(q)*2600],[x+cos(q+s)*2600,y+sin(q+s)*2600]],i%2?a:b)}}
function cassette(t,open=1){
 const tw=t*2.2;c.save();rr(-640,-405,1280,810,46,'rgba(28,13,40,.35)');c.translate(-16,-18);
 rr(-640,-405,1280,810,46,K.n);rr(-622,-387,1244,774,34,'#33193F');for(const[x,y]of[[-590,-355],[590,-355],[-590,355],[590,355],[0,330]]){circ(x,y,13,K.n);line([[x-6,y-6],[x+6,y+6]],4,'#6a4a74')}
 rr(-545,-335,1090,520,24,K.c);STR.forEach((k,i)=>{if(i!==3){c.fillStyle=k;c.fillRect(-545,-20+[0,1,2,0,3][i]*38,1090,38)}});
 txt('Patins de minuit',-505,-205,96,K.n,'left');line([[-505,-172],[505,-172]],3,'#caa');txt('A',455,-218,110,K.r,'center');
 txt('FUNK · 112 BPM',-505,-122,38,K.p,'left','x');txt('3 MIN',505,-122,38,K.p,'right','x');
 rr(-330,-95,660,215,107,K.n);const f=t/180;c.save();rr(-150,-62,300,150,12);c.clip();c.fillStyle='#120718';c.fillRect(-150,-62,300,150);circ(-215,13,mix(190,120,f),'#6B3A26');circ(215,13,mix(120,190,f),'#6B3A26');c.restore();
 for(const x of[-215,215]){circ(x,13,78,K.c);c.save();c.translate(x,13);c.rotate(-tw);circ(0,0,46,K.n);for(let i=0;i<6;i++){c.rotate(PI/3);c.fillStyle=K.c;c.fillRect(-7,-50,14,22)}c.restore()}
 poly([[-400,387],[-360,235],[360,235],[400,387]],K.n);for(const x of[-270,-130,130,270])circ(x,335,18,'#33193F');c.restore()}
function sIntro(t,b){bg(K.o);rays(960,540,28,K.o,'#F98E3C',t*.06);const z=mix(1.5,.92,ss(b/3.6))+.03*env('kick',t),k=env('cow',t,14);
 c.save();c.translate(960,555);c.scale(z,z);c.rotate(mix(-.16,-.035,ss(b/3.6))+.012*k*(last(E.cow,t)%2?1:-1)+.01*snr(t));cassette(t);c.restore()}
function moon(x,y,r){circ(x,y,r,K.m);circ(x,y,r*.0,K.m);c.save();c.beginPath();c.arc(x,y,r,0,7);c.clip();c.globalAlpha=.35;circ(x-r*.35,y-r*.2,r*.22,K.o);circ(x+r*.3,y+r*.35,r*.3,K.o);circ(x+r*.25,y-r*.45,r*.13,K.o);c.restore()}
function stars(t,n=110,dx=0){for(let i=0;i<n;i++){const x=((rnd(i)*2100-dx*(.3+rnd(i+9)))%2100+2100)%2100-90,y=rnd(i+50)*900,a=.35+.65*abs(sin(t*2+i));c.globalAlpha=a;circ(x,y,1.5+rnd(i+7)*2.6,K.c)}c.globalAlpha=1}
function word(s,x,y,z,t0s,t,k){c.font=`400 ${z}px Shrikhand`;c.textAlign='left';let w=c.measureText(s).width,X=x-w/2;[...s].forEach((ch,i)=>{const a=c.measureText(ch).width,u=(t-t0s[i%t0s.length|0])/.28;if(i<t0s.length&&u>0||i>=t0s.length&&t>t0s[t0s.length-1]){const v=back(u);c.save();c.translate(X+a/2,y);c.scale(v,v);c.textAlign='center';for(let j=5;j>0;j--){c.fillStyle=STR[(j+4)%5===3?0:(j+4)%5];c.fillText(ch,j*9*k,j*9*k)}c.fillStyle=K.c;c.fillText(ch,0,0);c.restore()}X+=a;c.textAlign='left'})}
function sTitle(t,b){bg(K.n);stars(t);moon(1430,400,250+12*env('kick',t));const n0=4*BAR,L=E.bass.filter(e=>e[0]>=n0-.01&&e[3]!=='g').map(e=>e[0]);
 // rubans au sol
 STR.forEach((k,i)=>line([[-50,880+i*40],[W+50,880+i*40]],41,k,'butt'));
 word('Patins',610,400,300,L.slice(0,6),t,1);word('de minuit',820,680,300,L.slice(6,15),t,1);
 if(b>1.9){const x=mix(-250,2200,(b-1.9)/2.1);for(let i=4;i>0;i--)fig(x-i*52,1000,1.12,roll(t-i*.05),LOOK[0],{flat:STR[i%5===3?4:i%5]});fig(x,1000,1.12,roll(t),LOOK[0])}}
function build(i,L){const w=150+rnd(i+L*70)*150,h=(L===0?330:L===1?430:300)+rnd(i*3+L*31)*(L===2?330:260);return[w,h]}
function city(t,b,dawn=0){
 const sp=900,x0=t*sp;const g=c.createLinearGradient(0,0,0,860);dawn?(g.addColorStop(0,'#3F2A6B'),g.addColorStop(.45,'#E8556B'),g.addColorStop(.8,K.o),g.addColorStop(1,K.m)):(g.addColorStop(0,K.n),g.addColorStop(1,'#6A2158'));c.fillStyle=g;c.fillRect(-200,-200,2400,1200);
 if(!dawn){stars(t,90,x0*.01);moon(1500,300,150)}else{const r=230;circ(1540,mix(760,400,ss(b/3)),r+70+10*env('kick',t),'rgba(255,238,208,.25)');circ(1540,mix(760,400,ss(b/3)),r,K.c)}
 const S=spec(t),co=dawn?['#A8476E','#7A2C5C','#3E1743']:['#4A1C52','#371442','#220E30'];
 for(let L=0;L<3;L++){const v=[.1,.24,.5][L],P0=300,off=x0*v,i0=fl(off/P0)-1;
  for(let i=i0;i<i0+10;i++){const[w,h]=build(i,L),x=i*P0-off+rnd(i+L)*60,y=880-h,ww=w+(L===2?60:80);c.fillStyle=co[L];c.fillRect(x,y,ww,h+10);
   if(rnd(i*7+L)>.6){c.fillRect(x+ww*.4,y-60,6,60);if(L>0)circ(x+ww*.4+3,y-62,5,K.r)}else if(rnd(i*5+L)>.6){c.fillRect(x+ww*.25,y-46,58,36);poly([[x+ww*.25-6,y-46],[x+ww*.25+29,y-74],[x+ww*.25+64,y-46]],co[L])}
   if(L>0){const nc=fl(ww/34),nr=fl(h/40);for(let k=0;k<nc;k++){const lv=S[(k*2+abs(i)*5)%24]*(L===2?nr*.95:nr*.5);for(let r=0;r<nr-1;r++){const on=L===2?r<lv:rnd(i*91+k*13+r*7)>.62;if(!on&&L===1)continue;
     c.fillStyle=on?(L===2?(r>nr*.72?K.r:r>nr*.45?K.o:K.m):(dawn?'#C77A4E':'#8d4a55')):(dawn?'#542150':'#2f1540');c.fillRect(x+12+k*34,880-34-r*40,20,24)}}}}
  if(L===1&&!dawn){const y=560;c.fillStyle='#1a0a24';c.fillRect(-10,y,W+20,20);for(let q=-1;q<9;q++){const x=q*260-(x0*.36)%260;c.fillRect(x,y,18,320);line([[x,y+90],[x+90,y+14]],9,'#1a0a24')}
   const u=(b%8-3.6)/2.6;if(u>0&&u<1){const X=mix(W+50,-1900,u);for(let q=0;q<4;q++){rr(X+q*440,y-122,425,116,16,K.c);STR.slice(0,3).forEach((k,j)=>{c.fillStyle=k;c.fillRect(X+q*440,y-44+j*10,425,10)});for(let w=0;w<5;w++)rr(X+q*440+24+w*79,y-104,60,48,8,'#33193F');circ(X+q*440+80,y-3,13,K.n);circ(X+q*440+345,y-3,13,K.n)}}}}
 c.fillStyle=dawn?'#5b2350':'#150820';c.fillRect(-200,880,2400,400);c.fillStyle=dawn?'#8b3a5e':'#2d1540';c.fillRect(-200,880,2400,26);
 for(let q=-1;q<8;q++){c.fillStyle=K.m;const x=q*320-(x0%320);poly([[x,1032],[x+150,1032],[x+138,1046],[x-12,1046]],K.m)}}
function lamps(t){const sp=900,d=BAR/2*sp;for(let q=-2;q<4;q++){const n=Math.round(t/(BAR/2))+q,x=960+(n*BAR/2-t+BAR/4)*sp;if((n&1)>=0){c.fillStyle='#0d0414';c.fillRect(x-7,250,14,650);c.fillRect(x-7,250,120,11);const k=abs(x-960)<500?1:.8;
 c.save();c.globalCompositeOperation='screen';const g=c.createLinearGradient(0,270,0,980);g.addColorStop(0,`rgba(251,190,56,${.42*k})`);g.addColorStop(1,'rgba(251,190,56,0)');poly([[x+70,268],[x+130,268],[x+330,980],[x-130,980]],g);c.restore();rr(x+62,255,76,20,8,K.c)}}}
function sCity(t,b){city(t,b);lamps(t);const x=mix(620,1080,.5+.5*sin(b*PI/4-1.4)),B=b*4,j=b>7?sin(PI*cl((b-7.05)/.42)):0;c.globalAlpha=.4;ell(x+10,1006,150-60*j,13,'#000');c.globalAlpha=1;
 for(let i=3;i>0;i--){c.globalAlpha=.75;fig(x-i*46,1000-j*230,1.35,roll(t-i*.045),LOOK[0],{flat:[0,K.r,K.p,'#3a1546'][i]})}c.globalAlpha=1;fig(x,1000-j*230,1.35,roll(t),LOOK[0],{rot:-j*.25})}
function neck(t,y0,sp,yo=0){ // manche de basse en très gros plan
 const tun=[43,38,33,28],n=last(E.bass,t),e=E.bass[n]||[-9,28,0,'g'];const g=c.createLinearGradient(0,y0,0,y0+sp*4);g.addColorStop(0,'#7b3d24');g.addColorStop(1,'#4c2015');c.fillStyle=g;c.fillRect(-200,y0,2400,sp*4);
 for(let i=0;i<9;i++){const x=110+i*235;c.fillStyle='#d8b88a';c.fillRect(x-5,y0,10,sp*4);c.fillStyle='#8a6a48';c.fillRect(x+5,y0,4,sp*4);if([2,4,6,8].includes(i))circ(x-117,y0+sp*2,24,K.c)}
 const res=[];for(let s=0;s<4;s++){const y=y0+sp*(s+.5);let A=0,X=110,on=0;
  for(let q=n;q>max(-1,n-14);q--){const z=E.bass[q],st=z[1]>=43?0:z[1]>=38?1:z[1]>=33?2:3;if(st===s){const fr=min(8,z[1]-tun[s]),dt=t-z[0];A=(z[3]==='g'?12:46)*Math.exp(-dt*(dt>z[2]?16:3.2));X=110+(fr-.5)*235;if(fr<=0)X=-60;on=q===n&&z[3]!=='g'?Math.exp(-dt*5):0;break}}
  const w=[9,13,17,22][s],pt=[];for(let x=-60;x<=W+60;x+=20)pt.push([x,y+(x>X?A*sin(PI*(x-X)/(W+60-X))*sin(t*170+x*.004):0)]);
  const p2=pt.map(q=>[q[0],2*y-q[1]]);if(A>3){c.globalAlpha=.35;line(p2,w,K.m);c.globalAlpha=1}line(pt.map(q=>[q[0],q[1]+7]),w,'rgba(20,5,15,.45)');line(pt,w,on>.08?K.c:'#D9B26A');line(pt.map(q=>[q[0],q[1]-w*.2]),w*.25,'#fff3d8');
  if(X>0&&A>6){circ(X,y,34+34*on,[K.r,K.o,K.t,K.s][s]);circ(X,y,20,K.c)}res.push([y,A,X])}return res}
function sBass(t,b){const alt=fl(b/2)%2;bg(alt?K.t:K.r);rays(960,1200,40,alt?K.t:K.r,alt?'#12A8A2':'#EE4A2C',t*.1);const z=1+.03*env('kick',t);c.save();c.translate(960,540);c.rotate(-.055);c.scale(z,z);c.translate(-960,-540);
 neck(t,500,146);
 // la patineuse glisse sur le bord du manche
 const x=mix(-200,2150,(b%4)/4),fz=env('bass',t,10);c.fillStyle=K.n;c.fillRect(-200,488,2400,16);fig(x,488-fz*20,.84,roll(t),LOOK[fl(b/4)%2?1:0]);c.restore();
 const i=last(E.bass,t);if(i>=0){let q=i;while(q>0&&E.bass[q][3]!=='p')q--;const e=E.bass[q],u=(t-e[0])/.3;if(u<1&&b>1){const sx=[330,1530,960,1250][q%4],sy=[230,200,190,300][q%4];c.save();c.translate(sx,sy);c.rotate((rnd(q)-.5)*.3);const v=back(u*2.5)*(1-ss((u-.7)/.3));c.scale(v,v);txt('pop !',8,8,170,K.n);txt('pop !',0,0,170,K.m);c.restore()}}}
function sTunnel(t,b,v=0){const cols=v?[K.t,K.c,K.s,K.r,K.m]:[K.r,K.o,K.m,K.c,K.t],u=t/BAR*2+b*b*.35;bg(K.n);const cx=960+60*sin(b*1.6),cy=620;
 for(let i=15;i>=0;i--){const f=i-(u%1),r=70*Math.pow(1.42,f),j=((i+fl(u))%5+5)%5;c.beginPath();c.moveTo(cx-r*1.15,cy+1500);c.lineTo(cx-r*1.15,cy);c.arc(cx,cy,r*1.15,PI,0);c.lineTo(cx+r*1.15,cy+1500);c.closePath();c.fillStyle=cols[j];c.fill()}
 const jp=b>3?sin(PI*cl((b-3)/.95)):0;
 if(!v){const p=dance(t,'FGFG'),q=b>2.6?D0.C.map((z,k)=>mix(z,D0.D[k],ss((b-3)/.15))):p;const S=mix(1.15,1.5,b/4);for(let i=3;i>0;i--)fig(960,1010-jp*190+i*0,S+i*.06,q,LOOK[0],{flat:[0,K.n,K.p,K.n][i]});fig(960,1010-jp*190,S,q,LOOK[0])}
 else{const p=dance(t,'FeGE');fig(960,1050-jp*260,3.1,p,LOOK[1])}}
const PAL=[[K.r,K.m,K.t],[K.s,K.o,K.c],[K.t,K.m,K.r],[K.m,K.r,K.s]];
function ball(x,y,r,t){line([[x,-50],[x,y-r]],7,K.c);circ(x,y,r,'#5d3a63');for(let i=0;i<11;i++){const a=-PI/2+(i+.5)*PI/11,y0=sin(a-PI/22+.02)*r,y1=sin(a+PI/22-.02)*r,R=cos(a)*r;for(let j=0;j<24;j++){let q=(j/24*2*PI+t*.8)%(2*PI);if(q>PI)continue;const x0=-cos(q)*R,x1=-cos(min(PI,q+2*PI/24*.86))*R,v=rnd(j*17+i*5+fl(t*5+rnd(i+j)*3));c.fillStyle=v>.83?'#fff':v>.62?K.c:v>.45?K.m:v>.3?K.s:v>.15?'#a8648f':'#6d3f77';c.fillRect(x+x0,y+y0,x1-x0,y1-y0)}}}
function rink(t,b,o={}){const gold=o.gold,pal=PAL[(fl(b)+(gold?1:0))%4],hor=560,cz=env('brass',t,5);const g=c.createLinearGradient(0,0,0,hor);g.addColorStop(0,gold?'#5A1030':K.n);g.addColorStop(1,gold?'#C2351F':'#5A1C5A');c.fillStyle=g;c.fillRect(-300,-300,2600,hor+320);
 // rubans au mur
 for(let i=0;i<4;i++)line([[-300,430+i*24],[2300,430+i*24]],25,[K.r,K.o,K.m,K.t][i],'butt');
 // public
 for(let i=0;i<46;i++){const x=i*44-30+rnd(i)*14,y=hor-28-14*abs(sin(t/BAR*4*PI+rnd(i+3)*1.2))-rnd(i+8)*22;c.fillStyle=gold?'#3d0c22':'#240d33';c.beginPath();c.arc(x,y,20+rnd(i+20)*10,0,7);c.fill();c.fillRect(x-26,y+14,52,80);if(rnd(i+40)>.6)line([[x+16,y+30],[x+28,y-34-10*sin(t*8+i)]],11,c.fillStyle)}
 c.save();c.beginPath();c.rect(-300,hor,2600,900);c.clip();c.fillStyle=K.n;c.fillRect(-300,hor,2600,900);
 const px=(X,z)=>960+X*820/z,py=z=>hor+520/z,bt=fl(t/BAR*8),fd=1-(t/BAR*8)%1;
 for(let r=0;r<9;r++){const z0=1/(.02+(9-r-1)*.0+.115*(r+.0)+.0),z1=1/(.02+.115*(r+1));const zz=[.9+r*.55,.9+(r+1)*.55];for(let q=-9;q<9;q++){const X0=q*.42+.012,X1=(q+1)*.42-.012,pt=fl(b)%4,di=pt===0?(q+r+bt)%4===0:pt===1?(max(abs(q+.5),r)-bt+99|0)%4===0:pt===2?rnd(q*31+r*17+bt)>.68:(abs(q+(q>=0?1:0))+r+bt)%3===0;
  poly([[px(X0,zz[0]),py(zz[0]-0.0)],[px(X1,zz[0]),py(zz[0])],[px(X1,zz[1]-.02),py(zz[1]-.02)],[px(X0,zz[1]-.02),py(zz[1]-.02)]],di?pal[((q+r)%3+3)%3]:(gold?'#4a1230':'#35163F'))}}c.restore();
 // faisceaux
 c.save();c.globalCompositeOperation='screen';for(let i=0;i<6;i++){const x=160+i*320,a=.42*sin(t/BAR*PI*1.0+i*1.1),L=1300;const k=pal[i%3];const gr=c.createLinearGradient(x,0,x+sin(a)*L,L);gr.addColorStop(0,k);gr.addColorStop(1,'rgba(0,0,0,0)');c.globalAlpha=.2+.38*cz;poly([[x-14,-40],[x+14,-40],[x+sin(a+.11)*L,cos(a+.11)*L],[x+sin(a-.11)*L,cos(a-.11)*L]],gr)}
 for(let i=0;i<60;i++){const a=rnd(i)*2*PI+t*.55,R=260+rnd(i+4)*900,x=960+cos(a)*R*1.2,y=330+sin(a)*R*.55;c.globalAlpha=.55;ell(x,y,15,9,[K.m,K.s,K.c][i%3],a)}c.restore();c.globalAlpha=1;
 ball(960,170,112+7*env('kick',t),t)}
function cam(z,x,y,fn,r=0){c.save();c.translate(960,540);c.scale(z,z);c.rotate(r);c.translate(-x,-y);fn();c.restore()}
const shadow=(x,y,s)=>{c.globalAlpha=.4;ell(x,y+4,130*s,15*s,'#000');c.globalAlpha=1};
function troupe(t,n){const T=t;if(n>3)for(const[x,k,d]of[[330,3,.0],[1590,4,.0]]){shadow(x,850,.85);fig(x,850,.85,dance(T),LOOK[k])}
 for(const[x,k]of[[590,1],[1330,2]]){shadow(x,915,1.08);fig(x,915,1.08,dance(T),LOOK[k])}shadow(960,1010,1.42);fig(960,1010,1.42,dance(T),LOOK[0])}
function confetti(t,t0){for(let i=0;i<170;i++){const v=170+rnd(i)*230,y=((t-t0)*v-rnd(i+5)*1100),x=rnd(i+2)*2000-40+50*sin(t*2+i);if(y<-20||y>1150&&0)continue;c.save();c.translate(x,((y%1180)+1180)%1180-40);c.rotate(t*3*(rnd(i)-.5)*4+i);c.fillStyle=[K.r,K.m,K.c,K.t,K.s][i%5];c.scale(1,cos(t*7+i));c.fillRect(-13,-7,26,14);c.restore()}}
function sChorus(t,b,o={}){const s=fl(b/2)%4,u=(b%2)/2,z=.012*env('kick',t);const d=()=>{rink(t,b,o);troupe(t,o.gold?5:3)};
 s===0?cam(1+.05*u+z,960,540,d):s===1?cam(1.62+z,mix(900,1010,u),715,d,.03):s===2?cam(1.12+z,mix(1010,910,u),570,d,-.03):cam(mix(1.02,1.3,ss(u))+z,960,mix(545,610,u),d);if(o.gold)confetti(t,72*BAR)}
const MO={a:[150,96],e:[172,52],i:[186,30],o:[98,92],u:[66,50],x:[142,3]};
function face(t,b){const alt=fl(b)%2,A=[K.m,'#F9B22C'],B=[K.s,'#FA7FA3'],[k1,k2]=fl(b/2)%2?B:A;bg(k1);rays(960,560,30,k1,k2,-t*.12);
 const i=last(E.talk,t);let m=MO.x,L;if(i>=0){const e=E.talk[i],pv=i>0&&e[0]-(E.talk[i-1][0]+E.talk[i-1][2])<.08?MO[E.talk[i-1][3]]:MO.x,k=ss((t-e[0]+.02)/.07),q=ss((t-e[0]-e[2])/.08);m=[0,1].map(j=>mix(mix(pv[j],MO[e[3]][j],k),MO.x[j],q))}
 const B4=t/BAR*4,tl=.07*sin(B4*PI/2)+.02*snr(t),z=1+.02*env('kick',t);c.save();c.translate(960,640+14*abs(sin(B4*PI)));c.rotate(tl);c.scale(z,z);
 c.translate(0,-60);rr(-130,330,260,500,40,K.bd);poly([[-620,900],[-330,610],[-120,560],[0,720],[120,560],[330,610],[620,900]],K.r);poly([[-120,560],[-330,560],[-200,760],[-10,720]],K.m);poly([[120,560],[330,560],[200,760],[10,720]],K.m);
 circ(0,-190,540,K.h);for(let j=0;j<26;j++){const a=PI*.9+j*PI*1.2/25;circ(cos(a)*505,-190+sin(a)*505,78+14*sin(j*2.3),K.h)}
 for(const s of[-1,1]){ell(s*338,40,46,74,K.bd);c.beginPath();c.ellipse(s*362,185,62,78,0,0,7);c.lineWidth=17;c.strokeStyle=K.m;c.stroke()}
 c.beginPath();c.moveTo(-335,-150);c.bezierCurveTo(-350,250,-215,470,0,470);c.bezierCurveTo(215,470,350,250,335,-150);c.bezierCurveTo(300,-330,-300,-330,-335,-150);c.fillStyle=K.b;c.fill();
 c.save();c.clip();c.fillStyle=K.r;c.fillRect(-400,-262,800,34);c.fillStyle=K.m;c.fillRect(-400,-228,800,34);c.fillStyle=K.c;c.fillRect(-400,-194,800,34);c.globalAlpha=.35;ell(-330,200,120,360,K.bd);c.restore();
 // lunettes : égaliseur dans les verres
 const S=spec(t);for(const s of[-1,1]){c.save();c.translate(s*172,-22);c.beginPath();c.moveTo(-150,-92);c.lineTo(150,-92);c.bezierCurveTo(168,60,96,112,0,112);c.bezierCurveTo(-96,112,-168,60,-150,-92);c.closePath();c.fillStyle=K.n;c.fill();c.lineWidth=18;c.strokeStyle=K.c;c.stroke();c.clip();
  for(let q=0;q<9;q++){const h=30+S[(s<0?q:q+11)%24]*125;for(let r=0;r<h/22;r++){c.fillStyle=r>5?K.r:r>3?K.o:K.m;c.fillRect(-140+q*32,84-r*22,25,16)}}c.globalAlpha=.16;poly([[-100,-100],[-30,-100],[-110,120],[-180,120]],'#fff');c.restore()}
 line([[-22,-62],[22,-62]],20,K.c);
 c.beginPath();c.moveTo(-58,150);c.quadraticCurveTo(-70,196,-28,190);c.quadraticCurveTo(0,212,28,190);c.quadraticCurveTo(70,196,58,150);c.lineWidth=11;c.strokeStyle=K.bd;c.lineCap='round';c.stroke();
 const[w,o]=m,y=302;const lip=(e,f)=>{c.beginPath();c.moveTo(-w-e,y);c.bezierCurveTo(-w*.55,y-o*.75-e*1.25,-w*.18,y-o*.75-e*1.45,0,y-o*.7-e*.95);c.bezierCurveTo(w*.18,y-o*.75-e*1.45,w*.55,y-o*.75-e*1.25,w+e,y);c.bezierCurveTo(w*.6,y+o+e*1.5,-w*.6,y+o+e*1.5,-w-e,y);c.closePath();c.fillStyle=f;c.fill()};
 lip(27,'#C22B3C');lip(2,'#2a0710');c.save();c.clip();rr(-w*.72,y-o*.78-20,w*1.44,o*.42+22,12,K.c);ell(0,y+o*1.02,w*.6,o*.5,K.s);c.restore();
 // tuyau de talkbox
 c.beginPath();c.moveTo(w*.62,y+o*.2);c.bezierCurveTo(w+170,y+60,250,560,430,900);c.lineWidth=40;c.strokeStyle='rgba(255,238,208,.55)';c.lineCap='round';c.stroke();c.lineWidth=13;c.strokeStyle='#fff';c.globalAlpha=.6;c.stroke();c.globalAlpha=1;c.restore()}
function sMachine(t,b){bg(K.t);for(let i=-3;i<30;i++){const x=i*90+(t*90)%180;if(i%2)poly([[x,0],[x+90,0],[x-300,H],[x-390,H]],'#10A6A0')}
 const z=mix(1.0,1.13,ss(b/4))+.02*env('kick',t);c.save();c.translate(960,545);c.rotate(mix(-.05,.03,b/4));c.scale(z,z);rr(-790,-430,1600,900,44,'rgba(28,13,40,.4)');rr(-810,-455,1600,900,44,K.c);rr(-810,-455,1600,120,[44,44,0,0],K.n);
 txt('Minuit',-765,-368,74,K.m,'left');txt('BOÎTE À RYTHMES  ·  112',745,-380,40,K.c,'right','x');
 rr(-765,-300,560,190,16,'#33193F');const S=spec(t);for(let i=0;i<24;i++){const h=S[i]*150;c.fillStyle=i%2?K.o:K.m;c.fillRect(-750+i*22.3,-122-h,17,h)}
 for(let i=0;i<8;i++){const x=-140+i*118;rr(x+34,-300,14,190,7,'#cdb48c');const y=-140-140*cl(S[i*3]*.9);rr(x,y,82,34,8,K.n);c.fillStyle=STR[i%3];c.fillRect(x+8,y+14,66,6)}
 const N=[['GROSSE CAISSE','kick',K.r],['CAISSE CLAIRE','snare',K.o],['CHARLEY','hat',K.m],['CLOCHE','cow',K.t],['BASSE','bass',K.t],['GUITARE','gtr',K.m],['CUIVRES','brass',K.o],['VOIX','talk',K.r]];
 N.forEach(([n,k,f],i)=>{const x=-765+(i%4)*383,y=-75+fl(i/4)*160,e=k==='snare'?snr(t,8):env(k,t,8);rr(x,y+10,360,136,18,'#a98f69');const d=8*e;rr(x,y+d,360,136,18,f);if(e>.05){c.globalAlpha=.85*e;rr(x,y+d,360,136,18,'#fff');c.globalAlpha=1}txt(n,x+22,y+d+112,34,K.n,'left','x')});
 const st=fl(t/BAR*16)%16;for(let i=0;i<16;i++){const x=-765+i*95.6,on=i===st;rr(x,268,82,128,10,STR[[0,1,2,4][fl(i/4)]]);rr(x+26,284,30,20,6,on?'#fff':'#5b2a2a');if(on){c.lineWidth=8;c.strokeStyle=K.n;rr(x-2,266,86,132,12);c.stroke()}txt(i+1,x+41,374,38,K.n,'center','x')}c.restore()}
function sVinyl(t,b,gold){const k=gold?K.r:K.m,g=gold?K.o:K.o;bg(k);STR.forEach((q,i)=>{c.beginPath();c.arc(960,640,1180-i*70+20*env('kick',t),PI,0);c.lineTo(2400,1300);c.lineTo(-400,1300);c.fillStyle=[g,K.r,K.p,'#35163F',K.n][i];c.fill()});
 const Z=mix(1,1.14,(b%4)/4),cx=960,cy=700,q=.4,rt=t*3.49*.4;c.save();c.translate(cx,cy);c.scale(Z,Z);c.save();c.scale(1,q);circ(0,46*2,890,'#07020b');circ(0,0,890,'#140a1c');
 const S=spec(t);for(let i=0;i<20;i++){c.beginPath();const R=330+i*27,A=S[i]*10;for(let a=0;a<=96;a++){const h=a/96*2*PI,r=R+A*sin(h*12+rt*3);a?c.lineTo(cos(h)*r,sin(h)*r):c.moveTo(cos(h)*r,sin(h)*r)}c.lineWidth=3+S[i]*7;c.strokeStyle=['#4a2358',K.r,K.o,K.m,K.t][S[i]>.35?1+i%4:0];c.stroke()}
 c.globalAlpha=.10;for(const a of[.5,.5+PI])poly([[0,0],[cos(a)*890,sin(a)*890],[cos(a+.35)*890,sin(a+.35)*890]],'#fff');c.globalAlpha=1;
 c.rotate(rt);circ(0,0,285,K.r);circ(0,0,285*.8,K.m);circ(0,0,285*.62,K.c);c.fillStyle=K.r;c.fillRect(-176,20,352,30);txt('Patins',0,-40,96,K.n);txt('de minuit',0,120,62,K.n);circ(0,0,17,K.n);c.restore();
 c.save();c.translate(-cx,-cy);line([[1980,250],[1760,330],[1440,640]],40,K.c);line([[1980,250],[1760,330],[1440,640]],14,'#cdb48c');c.save();c.translate(1440,640);c.rotate(.72);rr(-40,-30,80,120,12,K.r);c.restore();c.restore();
 const L=[];for(let i=0;i<9;i++){const r=[430,600,770][i%3],a=i*2*PI/9*1.0+rt*[1.25,1,.8][i%3];L.push([cos(a)*r,sin(a)*r*q,-sin(a),i])}
 L.push([0,30,0,-1]);L.sort((a,b)=>a[1]-b[1]);for(const[x,y,d,i]of L){const s=(i<0?1.05:.62)*(1+y/900);shadow(x,y,s);if(i<0)fig(x,y,s,dance(t,'HDHA'),LOOK[0]);else fig(x,y,s,i%2?dance(t+i*BAR/4,'AFBG'):roll(t+i*.3),LOOK[1+i%4],{flip:d>=0?1:-1})}
 c.restore()}
function sGrid(t,b){const N=['kick','snare','hat','cow','tom','bass'],C=[[K.r,K.m],[K.m,K.r],[K.t,K.c],[K.s,K.p],[K.o,K.n],[K.p,K.o]];bg(K.n);
 N.forEach((k,i)=>{const w=640,h=540,x=(i%3)*w,y=fl(i/3)*h,e=k==='snare'?snr(t,9):env(k,t,9),j=max(0,last(E[k],t)),fp=k==='hat'||k==='bass'?0:j%2,[A,B]=fp?[C[i][1],C[i][0]]:C[i];c.save();c.beginPath();c.rect(x+7,y+7,w-14,h-14);c.clip();c.fillStyle=A;c.fillRect(x,y,w,h);c.translate(x+w/2,y+h/2);const z=1+.13*e;
  if(k==='kick'){for(let q=0;q<4;q++)circ(0,0,(215-q*22)*(1+.14*e*(q+1)/2),q%2?A:q===0?K.n:B);circ(0,0,84*(1+.3*e),K.n);ell(-24,-28,20,13,B,-.7)}
  if(k==='snare'){for(let q=3;q>0;q--){c.globalAlpha=e;c.lineWidth=16;c.strokeStyle=B;c.beginPath();c.ellipse(0,-60,(190+q*46*(1.4-e)),(66+q*22*(1.4-e)),0,0,7);c.stroke()}c.globalAlpha=1;c.scale(z,z);c.fillStyle=K.n;c.fillRect(-190,-60,380,150);ell(0,90,190,66,K.n);for(let q=-3;q<4;q++)line([[q*54,-10+20*cos(q*.45)],[q*54,130*cos(q*.32)]],10,B);ell(0,-60,196,70,B);ell(0,-60,172,57,K.c);const st=min(1,1.3-e);for(const s of[-1,1])line([[s*28,-70-120*st*.7],[s*250,-190-80*st]],15,K.n)}
  if(k==='hat'){const o=E.hat[j]&&E.hat[j][2]?38*env('hat',t,5):8*(1-e);line([[0,-230],[0,280]],14,K.n);for(const s of[-1,1]){c.save();c.translate(0,s*(12+o));c.rotate(s*.05*e*(j%2?1:-1));poly([[-235,0],[-60,s*18],[-44,s*46],[44,s*46],[60,s*18],[235,0]],K.m);line([[-235,0],[235,0]],9,K.c);c.restore()}}
  if(k==='cow'){c.rotate(.28*e*(j%2?1:-1)-.1);c.scale(z,z);poly([[-80,-140],[80,-140],[150,150],[-150,150]],K.n);poly([[-80,-140],[20,-140],[50,150],[-150,150]],B);ell(0,150,150,38,K.h);rr(-46,-196,92,60,16,K.n)}
  if(k==='tom'){const f=E.tom[j]?E.tom[j][1]:0;[210,155,108,78].forEach((q,n)=>{const v=q===f?env('tom',t,7):0,X=[-150,150,-150,150][n],Y=[-120,-120,120,120][n];circ(X,Y,100+26*v,K.n);circ(X,Y,84+26*v,v>.1?K.c:B);circ(X,Y,30+16*v,A)})}
  if(k==='bass'){for(let s=0;s<4;s++){const z=E.bass[j],st=z?(z[1]>=43?0:z[1]>=38?1:z[1]>=33?2:3):-1,Ap=st===s?60*env('bass',t,5):0,pt=[];for(let X=-330;X<=330;X+=15)pt.push([X,-165+s*110+Ap*sin(PI*(X+330)/660)*sin(t*150+X*.02)]);line(pt,11+s*5,st===s&&e>.1?K.c:B)}}
  c.restore()})}
function sSolo1(t,b){const n=fl(t/BAR*4),F=[[K.r,K.m,K.c],[K.t,K.c,K.n],[K.m,K.r,K.p],[K.s,K.p,K.r],[K.o,K.n,K.c]][n%5];bg(F[0]);const z=1.75+.12*env('kick',t),x=960;
 circ(960,560,470+50*env('snare',t),F[1]);for(let i=5;i>0;i--){const p=dance(t-i*.055,SOLOD);for(const s of[-1,1])fig(x+s*i*105,1035,z,p,LOOK[0],{flat:i%2?F[2]:(F[2]===K.c||F[1]===K.c?K.m:K.c)})}fig(x,1035,z,dance(t,SOLOD),LOOK[0])}
let curve;
function mkCurve(){const t0=62*BAR,n=3600,a=new Float64Array(n),L=E.solo;let cur=76;for(let i=0;i<n;i++){const j=last(L,t0+i/200);if(j>=0&&L[j][0]>=63.9*BAR)cur=L[j][1];if(t0+i/200>72*BAR)cur=83;a[i]=cur}let q=a;for(let r=0;r<3;r++){const z=new Float64Array(n);for(let i=0;i<n;i++){let s=0,k=0;for(let d=-9;d<=9;d++)if(q[i+d]!==undefined){s+=q[i+d];k++}z[i]=s/k}q=z}curve=t=>q[cl(Math.round((t-t0)*200),0,n-1)]}
function sSolo(t,b){const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#160A2A');g.addColorStop(1,'#7B1F55');c.fillStyle=g;c.fillRect(-200,-200,2400,1500);stars(t,160,t*300);moon(1560-b*50,240,120);
 const sp=560,X=700,yo=p=>575-(p-79)*17,f=x=>yo(curve(t+(x-X)/sp)),S=spec(t);
 for(let i=0;i<5;i++){c.beginPath();for(let x=-20;x<=W+20;x+=8){const y=f(x)+i*30+(x<X?sin(x*.012-t*9)*S[i*4]*9*(X-x)/700:0);x<0?c.moveTo(x,y):c.lineTo(x,y)}c.lineWidth=31;c.lineJoin='round';c.strokeStyle=STR[i];c.stroke()}
 // étincelles à chaque note
 const j=last(E.solo,t);for(let q=j;q>max(0,j-9);q--){const e=E.solo[q],x=X-(t-e[0])*sp,y=yo(e[1])-40,u=t-e[0];if(x<-50)break;const r=26*(1-u*.55);if(r>0){c.save();c.translate(x,y-u*90);c.rotate(u*4+q);poly([0,1,2,3,4,5,6,7].map(k=>{const R=k%2?r*.35:r*1.5;return[cos(k*PI/4)*R,sin(k*PI/4)*R]}),[K.m,K.c,K.s][q%3]);c.restore()}}
 const sl=(f(X+50)-f(X-50))/100,y=f(X)-12,an=cl(Math.atan(sl)*.6,-.55,.55),st=roll(t).slice();const low=pz({hx:-8,hy:62,l:.22,a:[-62,0],b:[60,0],c:[-108,-34+sl*50],d:[104,-20-sl*50],t:-.1,k1:1});low[18]=1;low[12]=-1;low[13]=-1;
 for(let i=4;i>0;i--){const xx=X-i*50;fig(xx,f(xx)-12,0.92,low,LOOK[0],{flat:STR[[0,1,2,4,0][i]],rot:an})}fig(X,y,0.92,low,LOOK[0],{rot:an});
 // clavier
 const wk=[0,2,4,5,7,9,11],e=E.solo[j],on=e&&t-e[0]<e[2]?e[1]:-1,n0=60,kw=W/21;let xs={};c.fillStyle=K.n;c.fillRect(-200,858,2400,300);c.fillStyle=K.r;c.fillRect(-200,858,2400,18);for(let k=0;k<21;k++){const m=n0+12*fl(k/7)+wk[k%7],d=m===on;xs[m]=k*kw;rr(k*kw+3,878+(d?10:0),kw-6,240,8,d?K.m:K.c)}for(let k=0;k<21;k++)if([0,1,3,4,5].includes(k%7)){const m=n0+12*fl(k/7)+wk[k%7]+1,d=m===on;rr((k+1)*kw-28,870+(d?8:0),56,125,6,d?K.r:K.n)}}
function sDawn(t,b){city(t,b,1);const x=mix(420,1560,ss(b/3.4)),s=1.35;c.globalAlpha=.35;ell(x+10,1006,150,13,'#000');c.globalAlpha=1;const p=b>2.95?D0.B.map((v,i)=>mix(roll(t)[i],v,ss((b-2.95)/.12))):roll(t);fig(x,1000,s,p,LOOK[0]);
 if(b>2.98){const u=ss((b-2.98)/.12);c.save();c.translate(730,330);c.scale(u,u);c.rotate(-.05);for(let j=5;j>0;j--)txt('Fin de la face A',j*6,j*6,150,[0,K.r,K.p,K.r,K.p,K.n][j]);txt('Fin de la face A',0,0,150,K.c);c.restore()}}
function sFinal(t,b){if(b<2)sChorus(t,b,{gold:1});else if(b<3)face(t,b);else if(b<4)sVinyl(t,b,1);else if(b<5.5)sChorus(t,b-4,{gold:1});else if(b<6)sSolo1(t,b);else sChorus(t,b,{gold:1})}
const SC=[[0,sIntro],[4,sTitle],[8,sCity],[16,sBass],[24,(t,b)=>sTunnel(t,b,0)],[28,sChorus],[36,face],[40,sMachine],[44,(t,b)=>sTunnel(t,b,1)],[48,sVinyl],[56,sGrid],[60,sSolo1],[64,sSolo],[72,sFinal],[80,sDawn],[84,0]];
let grain;
function mkGrain(){grain=[0,1,2].map(s=>{const q=document.createElement('canvas');q.width=q.height=480;const x=q.getContext('2d'),d=x.createImageData(480,480);let r=s*999+7;for(let i=0;i<d.data.length;i+=4){r=(r*16807)%2147483647;const v=r%2?255:0;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=r%19}x.putImageData(d,0,0);return q})}
function image(i){const t=i/30+1/60,b=t/BAR;let k=0;while(SC[k+1][0]<=b)k++;c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.save();SC[k][1](t,b-SC[k][0]);c.restore();
 // volet à rayures entre les scènes
 for(let q=1;q<SC.length-1;q++){const u=(b-SC[q][0]+.17)/.34;if(u>0&&u<1){const w=560;for(let j=0;j<5;j++){const x=mix(-3200,2500,u)+j*w*.98;poly([[x+420,-10],[x+420+w,-10],[x+w,H+10],[x,H+10]],STR[4-j])}}}
 c.fillStyle=c.createPattern(grain[fl(i/3)%3],'repeat');c.fillRect(0,0,W,H);
 if(t<.3){c.fillStyle=`rgba(28,13,40,${1-t/.3})`;c.fillRect(0,0,W,H)}if(t>179.2){c.fillStyle=`rgba(28,13,40,${cl((t-179.2)/.7)})`;c.fillRect(0,0,W,H)}}
async function init(p){P=p;BAR=p.bar;E=p.ev;mkGrain();mkCurve();await document.fonts.load('40px Shrikhand');await document.fonts.load('700 40px "Archivo Narrow"')}
