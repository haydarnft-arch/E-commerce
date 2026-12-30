"""Patins de minuit : funk 80 original, 112 BPM, 84 mesures = 3:00 pile.
Tout est synthétisé ici (aucun échantillon). Sorties : musique brute .wav + partition .json pour l'image.
Usage : python3 musique.py DOSSIER_SORTIE"""
import sys, json, numpy as np
from numba import njit
from scipy.signal import fftconvolve, butter, sosfilt
from scipy.io import wavfile
OUT=sys.argv[1]; SR=44100; BPM=112; BAR=240/BPM; S16=BAR/16; N=int(SR*(84*BAR))
rng=np.random.default_rng(80)
SW=.14                                            # léger swing sur les doubles-croches
def T(bar,st): 
    i=int(st); return bar*BAR+(st+(SW if i%2 else 0))*S16
hz=lambda m:440*2**((m-69)/12)
TAIL=SR*3
bus={k:np.zeros((N+TAIL,2)) for k in 'kick snare hat perc bass gtr ep brass str talk solo'.split()}
ev={k:[] for k in 'kick snare hat clap cow tom bass gtr chord brass talk solo'.split()}
def put(b,t,x,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N: return
    x=x[:N+TAIL-i]; a=(pan+1)*np.pi/4
    if x.ndim==1: x=np.stack([x*np.cos(a),x*np.sin(a)],1)*1.2
    bus[b][i:i+len(x)]+=x*g
@njit(cache=True)
def svf(x,fc,q,mode):
    lo=0.;bp=0.;y=np.empty_like(x)
    for i in range(len(x)):
        g=np.tan(np.pi*min(fc[i],18000.)/44100.);k=1./q
        a1=1./(1.+g*(g+k));v3=x[i]-lo;v1=a1*(bp+g*v3);v2=lo+g*v1
        bp=2*v1-bp;lo=2*v2-lo
        y[i]=v2 if mode==0 else (v1*k if mode==1 else x[i]-k*v1-v2)
    return y
@njit(cache=True)
def ks(noise,n,per,damp,bright):
    L=int(per);fr=per-L;buf=np.zeros(L+2);m=min(L,len(noise));buf[:m]=noise[:m];y=np.zeros(n);p=0;last=0.;ap=0.;px=0.
    for i in range(n):
        o=buf[p];f=bright*o+(1-bright)*last;last=o
        c=(1-fr)/(1+fr);a=c*f+px-c*ap;px=f;ap=a
        buf[p]=a*damp;y[i]=o;p=(p+1)%L
    return y
def F(x,fc,q=.7,m=0):
    fc=np.full(len(x),float(fc)) if np.isscalar(fc) else fc
    return svf(x,fc,q,m)
def tt(d): return np.arange(int(d*SR))/SR
def saw(f,t,ph=0):                                # dent de scie adoucie (polyBLEP)
    dt=f/SR;p=(f*t+ph)%1;y=2*p-1
    a=p<dt;y[a]-=(2*p[a]/dt-(p[a]/dt)**2-1);b=p>1-dt;q=(p[b]-1)/dt;y[b]-=q*q+2*q+1
    return y
def adsr(n,a,r,hold=None):
    e=np.ones(n);A=max(1,int(a*SR));R=max(1,int(r*SR));e[:A]=np.linspace(0,1,A)[:n]
    if R<n:e[-R:]*=np.linspace(1,0,R)**1.5
    return e
# ---------- batterie ----------
t=tt(.42);KICK=np.tanh(1.7*np.sin(2*np.pi*(50*t+ (135/38)*(1-np.exp(-38*t))))*np.exp(-t*8.5))+.35*F(rng.normal(size=len(t)),3500,1,1)*np.exp(-t*260)
t=tt(.5);nz=rng.normal(size=len(t))
SN=.7*np.sin(2*np.pi*(188*t+1.4*(1-np.exp(-45*t))))*np.exp(-t*19)+.62*F(nz,1500,.6,2)*np.exp(-t*15)
gate=np.where(t<.2,1,np.exp(-(t-.2)*70));g2=[F(rng.normal(size=len(t)),2600,.5,1)*gate*(1-np.exp(-t*90)) for _ in '12']
SNARE=np.stack([SN+.33*g for g in g2],1)
def clap():
    e=sum(np.where(t>=d,np.exp(-(t-d)*(200 if d<.03 else 21)),0) for d in(0,.011,.022,.033))
    return F(rng.normal(size=len(t)),1450,1.5,1)*e
CLAP=clap()
def hat(d,b): 
    t=tt(d*4);m=sum(np.sign(np.sin(2*np.pi*f*t)) for f in(2070,3030,3650,4190,5400,8210))/6
    return F(F(.55*m+.6*rng.normal(size=len(t)),7600,.7,2),b,.7)*np.exp(-t/d)
HC=[hat(.022,14000) for _ in range(4)];HO=hat(.11,13000);CR=hat(.75,11000)
TB=hat(.04,16000)
t=tt(.35);COW=F(np.sign(np.sin(2*np.pi*562*t))+np.sign(np.sin(2*np.pi*845*t)),1700,1.2,1)*(.75*np.exp(-t*30)+.25*np.exp(-t*9))
def tom(f):
    t=tt(.55);return np.tanh(1.5*np.sin(2*np.pi*(f*t+f*.055*(1-np.exp(-18*t))))*np.exp(-t*7))+.12*F(rng.normal(size=len(t)),1800,1,1)*np.exp(-t*30)
TOM={f:tom(f) for f in(210,155,108,78)}
def kick(b,s,v=1): put('kick',T(b,s),KICK,v);ev['kick'].append([T(b,s),v])
def snare(b,s,v=1):
    put('snare',T(b,s),SNARE if v>.5 else SNARE[:int(.12*SR)]*np.linspace(1,0,int(.12*SR))[:,None],v)
    if v>.5: put('snare',T(b,s)+.004,CLAP,.55*v,.15)
    ev['snare'].append([T(b,s),v])
def ht(b,s,v,o=0): put('hat',T(b,s),HO if o else HC[rng.integers(4)],v,.28);ev['hat'].append([T(b,s),v,o])
def cow(b,s,v=.5): put('perc',T(b,s),COW,v*.5,-.45);ev['cow'].append([T(b,s),v])
def tm(b,s,f,v=.9): put('perc',T(b,s),TOM[f],v*.8,{210:-.5,155:-.15,108:.2,78:.5}[f]);ev['tom'].append([T(b,s),f])
def crash(b): put('hat',T(b,0),CR,.6,-.3)
def beat(b,full=1,fill=0,hats=1):
    for s in ([0,3,10] if b%2==0 else [0,6,7,10]) : kick(b,s,1 if s in(0,10) else .78)
    snare(b,4);snare(b,12)
    if full: snare(b,(7 if b%2==0 else 9),.17);snare(b,15,.2)
    if hats:
        for s in range(16):
            if fill and s>=12: break
            if s in(2,14) and full: ht(b,s,.5,1)
            else: ht(b,s,[.5,.2,.4,.24][s%4])
    if full>1:
        for s in range(0,16,2): put('perc',T(b,s),TB,.3 if s%4 else .5,-.35)
    if fill==1:
        for s,f in((10,210),(11,210),(12,155),(13,155),(14,108),(15,78)): tm(b,s,f)
    if fill==2:
        for s in(13,14,15): snare(b,s,.6+.13*(s-13))
# ---------- basse slap + synthé ----------
cb={}
def bassn(m,d,k):
    key=(m,round(d,3),k)
    if key in cb:return cb[key]
    t=tt(d+.05);n=len(t);f=hz(m)
    if k=='g':
        x=ks(rng.uniform(-1,1,3000),n,SR/110,.9,.5);y=F(x,1300,1,1)*np.exp(-t*55)*1.5
    else:
        L=int(SR/f);nz=rng.uniform(-1,1,L);nz=np.convolve(nz,np.ones(3 if k=='p' else 6)/(3 if k=='p' else 6),'same')
        pl=ks(nz,n,SR/f-.5,.9955 if k=='t' else .990,.62)
        env=np.exp(-t*(9 if k=='t' else 13))
        sy=.6*saw(f,t)+.4*np.sign(np.sin(2*np.pi*f*t))
        sy=F(sy,140+f*2.2+(1700 if k=='t' else 2700)*env,2.1)
        y=.62*sy*(.45+.55*np.exp(-t*4))+.85*pl+.5*np.sin(2*np.pi*f*t)*np.exp(-t*2.5)
        y+=F(rng.normal(size=n),2600,1.2,1)*np.exp(-t*170)*(.9 if k=='p' else .45)
        y=np.tanh(y*1.25)
    y=y*adsr(n,.002,.04);cb[key]=y;return y
def bn(b,s,m,l,k='t',v=1):
    put('bass',T(b,s),bassn(m,l*S16*.93,k),v*(.55 if k=='g' else .82 if k=='p' else 1))
    ev['bass'].append([T(b,s),m,l*S16,k])
R1=[(0,0,2.6,'t'),(3,12,1,'p'),(4,0,1,'g'),(6,10,1,'p'),(7,12,1,'p'),(9,0,1,'g'),(10,0,1.6,'t'),(12,3,1,'t'),(13,0,1,'g'),(14,5,1,'t'),(15,7,1,'t')]
R2=[(0,0,1.6,'t'),(2,0,1,'t'),(3,12,1,'p'),(5,0,1,'g'),(6,7,1,'t'),(7,10,1,'p'),(8,12,1.4,'p'),(10,0,2,'t'),(12,0,1,'g'),(13,10,1,'p'),(14,7,1,'t'),(15,5,1,'t')]
RM=[(0,0,2.6,'t'),(3,12,1,'p'),(5,0,1,'g'),(6,7,1.6,'t'),(8,0,1.5,'t'),(10,12,1,'p'),(11,9,1,'p'),(12,7,1.5,'t'),(14,4,1,'t'),(15,12,1,'p')]
RC=[(0,0,1.6,'t'),(2,12,1,'p'),(3,0,1,'t'),(5,0,1,'g'),(6,12,1.4,'p'),(8,0,1.6,'t'),(10,12,1,'p'),(11,0,1,'g'),(12,7,1.4,'t'),(14,12,1,'p'),(15,0,1,'g')]
# ---------- accords ----------
CH={'Em9':(28,[55,59,62,66]),'A13':(33,[55,59,61,66]),'C9':(24+12,[55,59,62,64]),'B7':(35,[57,62,63,69-6]),
    'D':(26+12,[54,57,59,64]),'Bm':(35,[57,59,62,66]),'Am9':(33,[55,59,60,64]),'Bs':(35,[57,59,64,66])}
CH['B7']=(35,[57,62,63,66]) 
VERSE=['Em9','Em9','A13','A13','Em9','Em9','C9','B7'];CHO=['C9','D','Bm','Em9','C9','D','B7','Em9'];PRE=['Am9','Bm','C9','Bs']
cg={}
def gtr(b,s,ch,tr,l,v,mute=0):
    key=(ch,tr,l,mute)
    if key not in cg:
        n=int((l*S16+.06)*SR);y=np.zeros(n+900)
        for i,m in enumerate(CH[ch][1]):
            f=hz(m+tr+(12 if m<60 else 0));L=int(SR/f);nz=rng.uniform(-1,1,L)
            x=ks(nz,n,SR/f-.5,.90 if mute else .991,.55)
            y[i*190:i*190+n]+=x*adsr(n,.001,.03)
        cg[key]=F(F(y,500,.7,2),4200 if not mute else 2600,1.1)
    put('gtr',T(b,s),cg[key],v,-.42 if s%2==0 else -.36);ev['gtr'].append([T(b,s),v,mute])
GP=[(0,1,0),(2,.5,1),(3,1,0),(5,.4,1),(6,.9,0),(7,.4,1),(9,.45,1),(10,1,0),(11,.4,1),(13,.9,0),(14,.5,1),(15,.4,1)]
def epn(m,d,v):                                   # piano électrique FM
    t=tt(d+.25);f=hz(m);mod=np.sin(2*np.pi*f*14*t)*np.exp(-t*22)*.5*v+np.sin(2*np.pi*f*t)*(1.6*v*np.exp(-t*3.2)+.25)
    x=np.sin(2*np.pi*f*t+mod)*np.exp(-t*1.7)*adsr(len(t),.002,.22);trm=.22*np.sin(2*np.pi*4.6*t)
    return np.stack([x*(1+trm),x*(1-trm)],1)
def ep(b,s,ch,tr,l,v=.8):
    for m in CH[ch][1]: put('ep',T(b,s),epn(m+tr,l*S16,v),.16*v)
def pads(name,b,s,ch,tr,l,br,v=1):
    t=tt(l*S16+(.08 if br else .5));n=len(t);o=np.zeros((n,2));ms=CH[ch][1]+([CH[ch][1][0]+12] if br else [CH[ch][1][1]+12,CH[ch][1][2]+12])
    for m in ms:
        for j,dt in enumerate((-.09,.0,.085)):
            x=saw(hz(m+tr+dt),t,rng.random());o[:,0]+=x*(1-.33*j);o[:,1]+=x*(.34+.33*j)
    e=(700+4600*np.minimum(t/.03,1)*(.35+.65*np.exp(-t*6))) if br else np.full(n,2900.)
    for c in 0,1:o[:,c]=F(F(o[:,c],e,1.1 if br else .6),260,.7,2)*adsr(n,.012 if br else .28,.07 if br else .45)
    put(name,T(b,s),o,(.075 if br else .03)*v)
    if br: ev['brass'].append([T(b,s),l*S16,v])
def chord(b,ch): ev['chord'].append([T(b,0),ch])
# ---------- mélodies ----------
talk=[];solo=[]
def mel(L,b,notes,tr=0):
    for s,m,l,*vw in notes: L.append((T(b,s),m+tr,l*S16*.94,vw[0] if vw else 'a'))
H1={0:[(0,71,2.6,'u'),(3,71,2,'a'),(6,74,1.8,'i'),(8,71,3,'a'),(12,69,1.8,'o'),(14,67,1.8,'u')],
    1:[(0,69,5.5,'a'),(8,66,1.8,'o'),(10,69,4.5,'i')],
    2:[(0,71,2.6,'a'),(3,69,2,'o'),(6,66,1.8,'u'),(8,74,3.4,'a'),(12,71,3.4,'e')],
    3:[(0,71,2.6,'o'),(3,67,2,'u'),(6,64,6,'a')]}
H2={0:H1[0],1:[(0,69,3,'a'),(4,71,1.8,'e'),(6,74,1.8,'a'),(8,76,6,'i')],
    2:[(0,75,2.6,'a'),(3,74,2,'o'),(6,71,1.8,'u'),(8,69,2.6,'a'),(11,66,1.6,'o'),(13,69,2,'e')],
    3:[(0,71,2.6,'a'),(3,74,2,'i'),(6,76,8,'a')]}
V1={0:[(4,64,1.6,'u'),(6,67,1.6,'a'),(7.99,69,2.6,'o'),(11,67,1.5,'e'),(13,64,2,'a')],1:[(6,62,1.6,'o'),(8,64,4.5,'a')],
    2:[(4,67,1.6,'i'),(6,69,1.6,'a'),(8,73,2.6,'a'),(11,71,1.5,'e'),(13,69,2,'o')],3:[(4,67,1.7,'u'),(6,69,1.7,'a'),(8,64,5,'a')]}
V2={0:[(2,71,1.6,'a'),(4,71,1.6,'a'),(6,74,1.7,'i'),(8,71,2.6,'a'),(11,69,1.5,'o'),(13,67,2,'u')],1:[(4,69,1.6,'e'),(6,67,1.6,'a'),(8,64,5,'o')],
    2:[(0,64,1.8,'u'),(2,67,1.8,'a'),(4,71,5,'a'),(11,74,3.5,'i')],3:[(0,75,3,'a'),(4,74,1.8,'e'),(6,71,1.8,'o'),(8,69,2,'a'),(10,71,5,'a')]}
SOLO=[[(0,76,3),(3,79,1),(4,81,1),(5,82,1),(6,83,3.5),(10,81,1),(11,79,1),(12,81,1),(13,79,1),(14,76,1),(15,74,1)],
 [(0,76,5),(6,71,1),(7,74,1),(8,76,1),(9,74,1),(10,71,1),(11,69,1),(12,67,1),(13,69,1),(14,71,2)],
 [(0,73,3),(3,76,1),(4,78,1),(5,81,2.6),(8,83,1),(9,81,1),(10,78,1),(11,76,1),(12,78,2),(14,73,2)],
 [(0,76,1),(1,73,1),(2,69,1),(3,76,1),(4,73,1),(5,69,1),(6,78,1),(7,73,1),(8,69,1),(9,79,1),(10,76,1),(11,73,1),(12,81,4)],
 [(0,83,6),(6,86,1.8),(8,88,5),(13,86,1),(14,83,1),(15,81,1)],
 [(0,83,1),(1,81,1),(2,79,1),(3,81,1),(4,79,1),(5,76,1),(6,79,1),(7,76,1),(8,74,1),(9,76,1),(10,74,1),(11,71,1),(12,74,1),(13,76,1),(14,79,2)],
 [(0,79,3),(3,83,3),(6,86,2),(8,88,2),(10,86,1),(11,83,1),(12,79,2),(14,76,2)],
 [(0,75,3),(3,78,1),(4,81,2),(6,83,2),(8,87,7)]]
# ================= ARRANGEMENT =================
def groove(b,ch,tr=0,g=1,e=1,bs=1,chorus=0):
    chord(b,ch);r=CH[ch][0]
    if bs:
        rr=r+tr-(12 if r>=36 else 0)
        rr=rr+12 if rr<26 else rr
        for s,o,l,k in (RC if chorus else RM if ch in('C9','D') else (R1 if b%2==0 else R2)): bn(b,s,rr+o,l,k)
    if g:
        for s,v,m in GP: gtr(b,s,ch,tr,1.4 if not m else .7,v*.8,m)
    if e:
        ep(b,0,ch,tr,5);ep(b,6,ch,tr,1.5,.6);ep(b,10,ch,tr,5,.7)
for b in range(8):                                 # intro : batterie, puis basse, puis guitare
    beat(b,1 if b>=2 else 0,{3:2,7:1}.get(b,0));chord(b,VERSE[b])
    if b>=4: groove(b,VERSE[b],0,b>=6,0)
    elif b>=2: 
        for s in(0,3,6,10): cow(b,s)
crash(4)
for b in range(8,24):                              # couplet 1
    i=b-8;beat(b,1,{7:2,15:1}.get(i,0));groove(b,VERSE[i%8],e=i>=4)
    if i>=8 and i%2==1: pads('brass',b,6,VERSE[i%8],0,1,1,.8);pads('brass',b,7,VERSE[i%8],0,1.6,1)
    if i>=8 and (i-8)%8<4: mel(talk,b,V1[i%4])
    if i>=12: mel(talk,b,V2[i%4])
crash(8);crash(16)
def pre(b0,tr=0):
    for i in range(4):
        b=b0+i;beat(b,1,1 if i==3 else 0);groove(b,PRE[i],tr,1,1);pads('str',b,0,PRE[i],tr,16,0,1+.25*i)
        for s in range(0,16,4): snare(b,s+2,.12+.05*i)
        for s in(0,3,6): pads('brass',b,s+8 if i<3 else s,PRE[i],tr,1.3,1,.6+.1*i)
    mel(talk,b0,[(0,64,6,'u'),(8,67,6,'o')],tr);mel(talk,b0+1,[(0,66,6,'o'),(8,69,6,'a')],tr);mel(talk,b0+2,[(0,67,6,'a'),(8,71,6,'a')],tr);mel(talk,b0+3,[(0,71,3,'a'),(4,74,3,'e'),(8,76,2.5,'i')],tr)
def chorus(b0,tr=0,big=0):
    crash(b0);crash(b0+4)
    for i in range(8):
        b=b0+i;c=CHO[i];beat(b,2,{3:2,7:1}.get(i,0));groove(b,c,tr,chorus=1);pads('str',b,0,c,tr,16,0,1.25)
        pads('brass',b,0,c,tr,2.4,1);pads('brass',b,3,c,tr,1.2,1,.8)
        if i%2: pads('brass',b,11,c,tr,1,1,.8);pads('brass',b,13,c,tr,1,1,.8);pads('brass',b,14,c,tr,1.8,1)
        mel(talk,b,(H1 if i<4 else H2)[i%4],tr)
        if big:
            for s in(0,3,6,8,11,14): cow(b,s,.45)
            if i%2==1: mel(solo,b,[(8,83,1),(9,81,1),(10,79,1),(11,81,1),(12,83,1),(13,86,1),(14,88,2)],tr)
pre(24);chorus(28)
crash(36)
for b in range(36,48):                             # couplet 2
    i=b-36;c=VERSE[i%8] if i<8 else PRE[i-8]
    if i<8:
        beat(b,1,2 if i==7 else 0);groove(b,c)
        mel(talk,b,V1[i%4] if i<4 else V2[i%4])
        for s in(0,3,6,10): cow(b,s,.35)
        if i%2: pads('brass',b,14,c,0,1.7,1)
pre(44);chorus(48)
crash(56)
for b in range(56,64):                             # pont : batterie + basse, breaks
    i=b-56;c='Em9' if i<6 else('A13' if i==6 else 'B7');chord(b,c)
    beat(b,1,1 if i in(3,7) else 0,hats=i!=0);r=CH[c][0]
    if i>=2:
        L=[(0,0,1,'t'),(1,12,1,'p'),(3,0,1,'t'),(4,12,1,'p'),(5,0,1,'g'),(6,10,1,'p'),(7,12,1,'p'),(8,0,1,'t'),(9,3,1,'t'),(10,15,1,'p'),(11,12,1,'p'),(12,5,1,'t'),(13,6,1,'t'),(14,19,1,'p'),(15,15,1,'p')] if i%2 else R1
        for s,o,l,k in L: bn(b,s,r+o,l,k)
    for s in(0,3,6,8,10,12,15): cow(b,s,.6)
    if i>=4:
        for s,v,m in GP: gtr(b,s,c,0,1.2 if not m else .7,v*.7,m)
    if i in(1,3,5,7): pads('brass',b,0,c,0,1,1);pads('brass',b,3,c,0,1.5,1)
    if i%2==1:
        for s,f in((8,210),(9,155),(11,155)): tm(b,s,f,.7)
crash(64);crash(68)
for b in range(64,72):                             # solo de synthé
    i=b-64;c=VERSE[i];beat(b,2,{3:2,7:1}.get(i,0));groove(b,c);pads('str',b,0,c,0,16,0,1);mel(solo,b,SOLO[i])
    if i%2: pads('brass',b,14,c,0,1.7,1,.8)
chorus(72,2,1)                                     # dernier refrain, un ton plus haut
crash(80)
for b in range(80,83):
    i=b-80;c=['Em9','A13','C9'][i];beat(b,1,1 if i==2 else 0);groove(b,c,2);pads('str',b,0,c,2,16,0,.9)
    if i<2: mel(talk,b,H1[3],2)
chord(83,'Em9');crash(83);kick(83,0);snare(83,0);bn(83,0,30,12);ep(83,0,'Em9',2,14,1);pads('brass',83,0,'Em9',2,3,1);pads('str',83,0,'Em9',2,9,0,1.3)
# ---------- voix talkbox et solo : oscillateur continu avec glissé ----------
VOW={'a':(760,1220,2550),'e':(480,1900,2550),'i':(300,2250,3000),'o':(470,860,2450),'u':(330,780,2300)}
def mono(L,glide,vib):
    L=sorted(L);n=N+TAIL;p=np.zeros(n);g=np.zeros(n);fm=np.zeros((3,n));cur=L[0][1];p[:]=cur
    for f in range(3):fm[f]=VOW['a'][f]
    for i,(t0,m,d,v) in enumerate(L):
        a=int(t0*SR);e=min(n,int(L[i+1][0]*SR) if i+1<len(L) else n);k=np.arange(e-a)/SR
        p[a:e]=m+(cur-m)*np.exp(-k/glide)+vib*np.clip((k-.16)/.25,0,1)*np.sin(2*np.pi*5.7*k);cur=m
        z=min(e,a+int(d*SR));g[a:z]=1
        prev=VOW['u']
        for f in range(3):fm[f][a:e]=VOW[v][f]+(prev[f]-VOW[v][f])*np.exp(-k/.045)
    s=np.exp(-1/(SR*.007));g=sosfilt(butter(1,28,fs=SR,output='sos'),g);return p,np.clip(g,0,1),fm
p,g,fm=mono(talk,.022,.22);f=hz(p-12);ph=np.cumsum(f)/SR
def bl(ph): 
    q=ph%1;d=np.maximum(np.gradient(ph),1e-6);d=np.where(d>.4,1e-3,d);y=2*q-1;a=q<d;y[a]-=(2*q[a]/d[a]-(q[a]/d[a])**2-1);b=q>1-d;z=(q[b]-1)/d[b];y[b]-=z*z+2*z+1;return y
c=bl(ph)+.8*bl(ph*1.006+.3)+.5*bl(ph*2.0+.1)+.05*rng.normal(size=len(ph))
v=sum(F(F(c,fm[i],q,1),fm[i],q*.55,1)*a for i,(q,a) in enumerate(((5,1.),(7,.85),(8,.5))))+.10*F(c,1100,.7)
bus['talk'][:]=(np.tanh(v*1.5)*g)[:,None]*.5
ev['talk']=[list(x) for x in sorted(talk)]
p,g,_=mono(solo,.018,.3);ph=np.cumsum(hz(p))/SR
x=.7*bl(ph)+.6*bl(ph*1.004+.4)+.35*np.sign(np.sin(np.pi*ph));x=F(x,1300+hz(p)*2.1+900*g,1.7)*g
bus['solo'][:]=np.tanh(x*.9)[:,None]*.36
ev['solo']=[list(x[:3]) for x in sorted(solo)]
# ================= MIXAGE =================
def ir(d,lo,hi,pre=.012):
    t=tt(d);o=np.zeros((len(t)+int(pre*SR),2))
    for c in 0,1:o[int(pre*SR):,c]=F(F(rng.normal(size=len(t)),hi*np.exp(-t/d*1.2)+500,.6),lo,.7,2)*np.exp(-t*6.5/d)
    return o/np.sqrt((o**2).sum(0))
def conv(x,h): return np.stack([fftconvolve(x[:,c],h[:,c])[:len(x)] for c in(0,1)],1)
plate=ir(1.7,320,7500);room=ir(.5,250,6000,.004)
def chorusfx(x,dep=.0028,rate=.55,mix=.5):
    n=np.arange(len(x));o=x.copy()
    for c in 0,1:
        d=(.009+dep*np.sin(2*np.pi*rate*n/SR+c*np.pi/2))*SR;o[:,c]=(1-mix*.4)*x[:,c]+mix*np.interp(n-d,n,x[:,1-c]*.4+x[:,c]*.6)
    return o
def delay(x,d,fb=.36):
    o=np.zeros_like(x);D=int(d*SR);w=x.mean(1)
    for k in range(1,5):
        o[D*k:,k%2]+=F(w[:-D*k]*fb**k,3200,.6)
    return o
bus['gtr']=chorusfx(bus['gtr']);bus['ep']=chorusfx(bus['ep'],mix=.6);bus['str']=chorusfx(bus['str'],.004,.35,.7)
sc=np.ones(N+TAIL)                                 # la grosse caisse creuse un peu nappes et basse
for t0,v_ in ev['kick']:
    i=int(t0*SR);k=np.arange(int(.2*SR))/SR;z=1-.45*v_*np.exp(-k*17);sc[i:i+len(z)]=np.minimum(sc[i:i+len(z)],z[:len(sc)-i])
for b,a in(('bass',.6),('str',1),('ep',.6),('brass',.4)): bus[b]*=(1-a+a*sc)[:,None]
def rms(x): 
    e=np.abs(x).max(1);x=x[e>1e-3];return np.sqrt((x**2).mean()) if len(x) else 1
LV=dict(kick=-14,snare=-16.5,hat=-29,perc=-25,bass=-15.5,gtr=-24.5,ep=-26,brass=-23,str=-28,talk=-18.5,solo=-19.5)
mx=np.zeros((N+TAIL,2))
for k,db in LV.items():
    x=bus[k]*10**(db/20)/rms(bus[k]);bus[k]=x;mx+=x
wet=conv(bus['snare']*.30+bus['talk']*.24+bus['solo']*.3+bus['brass']*.28+bus['str']*.4+bus['ep']*.2+bus['perc']*.25+bus['hat']*.08,plate)
mx+=wet*.9+conv(bus['kick']*.06+bus['snare']*.3+bus['gtr']*.35+bus['hat']*.2+bus['perc']*.2,room)*.6
mx+=delay(bus['talk']*.55+bus['solo']*.7,S16*3)
mx=mx-np.stack([F(mx[:,c],30,.7)+.22*F(mx[:,c],62,.7) for c in(0,1)],1)
mx+=.22*np.stack([F(mx[:,c],7000,.7,2) for c in(0,1)],1)
k=int(SR*.4);env=np.sqrt(fftconvolve((mx**2).mean(1),np.ones(k)/k,'same').clip(1e-9));th=10**(-15/20)  # compression douce de bus
mx*=(np.where(env>th,(env/th)**-.25,1))[:,None]
auto=np.interp(np.arange(len(mx))/SR/BAR,[0,4,4.05,8,16,24,27.9,28,36,36.1,44,47.9,48,56,56.1,60,64,72,80,84],[.62,.68,.74,.78,.82,.84,.95,1,1,.8,.86,.95,1,1,.76,.84,.94,1.04,.92,.9])
mx=np.tanh(mx*auto[:,None]*.98)                    # relief entre sections, puis saturation légère
mx=mx[:N];n=int(.35*SR);mx[-n:]*=np.linspace(1,0,n)[:,None]
wavfile.write(OUT+'/brut.wav',SR,(mx*.93*32767).astype(np.int16))
for k in bus:
    if len(sys.argv)>2: np.save(OUT+'/st_'+k,bus[k].astype(np.float32))
    print(k,'crête',round(float(np.abs(bus[k]).max()),2))
# spectre par image, 24 bandes
fr=5400;e=np.geomspace(45,12000,25);W=2048;m=mx.mean(1);sp=[]
for i in range(fr):
    a=int(i/30*SR);w=m[a:a+W];w=np.pad(w,(0,W-len(w)))*np.hanning(W);A=np.abs(np.fft.rfft(w));q=np.fft.rfftfreq(W,1/SR)
    sp.append([float(np.sqrt((A[(q>=e[j])&(q<max(e[j+1],e[j]+22))]**2).mean())) for j in range(24)])
sp=np.array(sp);sp=np.clip(sp/np.percentile(sp,97,0),0,1.2)
for k in ev: ev[k].sort(key=lambda z:z[0])
json.dump(dict(bar=BAR,ev=ev,sp=np.round(sp,2).tolist()),open(OUT+'/partition.json','w'),default=float)
