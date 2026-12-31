import cv2,sys,json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
# montage25.py plan.json sortie.mp4   (0 crédit) : slaloms courts + ralentis avec profondeur + caméra qui tremble
P=json.load(open(sys.argv[1]));W,H,F,SR=1080,1920,24,48000
COL=[(50,88,92),(44,28,92),(70,38,30),(98,103,108)]
rng=np.random.default_rng(7);N0=600
def bruit(f1,f2):
    x=sosfilt(butter(2,[f1,f2],'band',fs=F,output='sos'),rng.normal(0,1,N0+200))[200:];return x/x.std()
B=[bruit(1.2,3.2)+.45*bruit(4,9) for _ in range(3)]
ease=lambda t:float(np.clip(t,0,1)**2*(3-2*np.clip(t,0,1)))
sortie=lambda t:1-(1-float(np.clip(t,0,1)))**3
def back(t):
    t=min(max(t,0),1);s=1.9;return 1+(s+1)*(t-1)**3+s*(t-1)**2
def mat(z,rot=0,dx=0,dy=0,cx=W/2,cy=H/2,w=W,h=H):
    # image source (w,h) -> sortie, zoom z autour de (cx,cy) en pixels sortie
    M=cv2.getRotationMatrix2D((cx,cy),rot,z);M[:,2]+=(dx,dy)
    S=np.array([[W/w,0,0],[0,H/h,0],[0,0,1.]]);return M@S
warp=lambda f,M,b=cv2.BORDER_REFLECT:cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=b)
def trem(n,a):return a*7*B[0][n%N0],a*8*B[1][n%N0],a*.32*B[2][n%N0]
def flou(im,k,cx,cy):
    if k<.004:return im
    s=cv2.resize(im,(W//2,H//2)).astype(np.float32);o=np.zeros_like(s)
    for i in range(7):
        o+=cv2.warpAffine(s,cv2.getRotationMatrix2D((cx/2,cy/2),0,1+k*(i-3)/3),(W//2,H//2),borderMode=cv2.BORDER_REFLECT)
    return cv2.resize((o/7).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)
def net(f,a=.45):
    g=cv2.GaussianBlur(f,(0,0),1.3);return cv2.addWeighted(f,1+a,g,-a,0)
def frames(p):
    c=cv2.VideoCapture(p);o=[]
    while 1:
        r,f=c.read()
        if not r:return o
        o.append(f)
def audio(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    a=np.frombuffer(r,np.float32).copy();return a*(.09/(np.sqrt((a**2).mean())+1e-6))
def disque(im,x,y,r,col,ep=-1,a=1.):
    ov=im if a>=1 else im.copy();cv2.circle(ov,(int(x*16),int(y*16)),int(r*16),col,ep,cv2.LINE_AA,4)
    return ov if a>=1 else cv2.addWeighted(ov,a,im,1-a,0)
def pastilles(im,t,T,D,de,vers,cx,cy,q):
    R,E=36*q,106*q;out=1-ease((t-(D-.22))/.16);xs=[cx+(i-1.5)*E for i in range(4)];t0=T-.85;D=T+1.0
    if t<t0 or out<=0:return im
    for i,x in enumerate(xs):
        k=back((t-t0-i*.04)/.2)*out
        if k<=.02:continue
        im=disque(im,x+2,cy+5,R*k+3,(0,0,0),-1,.3);disque(im,x,cy,R*k,COL[i]);disque(im,x,cy,R*k,(235,240,245),3)
    x=xs[de]+(xs[vers]-xs[de])*ease((t-T+.27)/.25);k=back((t-t0-.1)/.18)*out
    return disque(im,x,cy,(R+12*q)*k,(255,255,255),6) if k>.02 else im
def ralenti(s,n):
    D,T=s['duree'],s['change'];N=round(D*F);i=s['n']
    A=cv2.imread(f'a{i}.jpg');Bb=cv2.imread(s['apres']);P0=cv2.imread(f'p{i}.jpg');m=cv2.imread(f'm{i}.png',0)
    for x,y,w,h in s.get('logo',[]):A[y:y+h,x:x+w]=Bb[y:y+h,x:x+w]
    h,w=m.shape;a=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))).astype(np.float32)/255,(0,0),1.1)
    v=cv2.GaussianBlur((np.abs(A.astype(int)-Bb).max(2)>20).astype(np.float32),(0,0),9);yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
    # le décor vide ne sert que derrière le scooter
    fond=[]
    for I in (A,):
        k=cv2.GaussianBlur(cv2.dilate(m,np.ones((13,13))).astype(np.float32)/255,(0,0),3)[...,None];fond=(I*(1-k)+P0*k).astype(np.uint8)
    fx,fy=s['fuite'][0]*W/w,s['fuite'][1]*H/h;px,py=s['sujet'][0]*W/w,s['sujet'][1]*H/h;z0,z1=s['zoom']
    for j in range(N):
        t=j/F;u=j/(N-1);e=1-u
        Z=z0+(z1-z0)*u;g=1+.30*(1-sortie(t/.22))                     # arrivée rapide puis zoom très lent
        dx=dy=r=0.                                       # ralenti : caméra stable
        mc=float(np.clip((t-T)/.08,0,1));I=A if mc<=0 else Bb if mc>=1 else cv2.addWeighted(Bb,mc,A,1-mc,0)
        amp=2.0*min(1,e*4);ph=2*np.pi*(yy/70-t*.9)
        I=cv2.remap(I,xx+amp*v*np.sin(ph),yy+.5*amp*v*np.cos(ph*.8),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        C=np.vstack([mat(Z*g,r,dx,dy,px,py),[0,0,1]])
        rb=1+s['fond'][0]*e;Mf=np.array([[rb*W/w,0,fx*(1-rb)+s['fond'][1]*e],[0,rb*H/h,fy*(1-rb)],[0,0,1]])
        ro=.22*np.sin(2*np.pi*t*.28)*min(1,e*4);Ms=np.vstack([mat(1,ro,0,-1.5*min(1,e*4)*np.sin(t*2),px,H*.85,w,h),[0,0,1]])
        bg=warp(fond,(C@Mf)[:2]).astype(np.float32);fg=warp(I,(C@Ms)[:2]).astype(np.float32);al=warp(a,(C@Ms)[:2],cv2.BORDER_REPLICATE)[...,None]
        im=np.clip(fg*al+bg*(1-al),0,255).astype(np.uint8);im=flou(im,.10*(1-sortie(t/.2)),px,py)
        yield pastilles(im,t,T,D,s['de'],s['vers'],*s['pastilles'])
def suivi(s,n):
    fr=frames(s['clip']);h,w=fr[0].shape[:2];N=round(s['duree']*F);v=s.get('vitesse',1.);px,py=s.get('sujet',[W/2,H/2]);zi=s.get('z0',1.)
    for j in range(N):
        x=s.get('debut',0)+j*v;k=min(int(x),len(fr)-2);q=x-k;f=fr[min(int(round(x)),len(fr)-1)]
        if w<700:f=net(f,.6)
        t=j/F;R=(N-1-j)/F;a=.42*s.get('trem',1.)*min(1,R*4 if s.get('plonge') else 1);dx,dy,r=trem(n+j,a*ease(t/.6) if zi>1 else a)
        z=1.035+(zi-1.035)*(1-ease(t/.9)) if zi>1 else 1.035
        fin=max(0,1-R/.17)**2 if s.get('plonge') else 0
        im=warp(f,mat(z*(1+.28*fin),r,dx,dy,px,py,w,h));yield flou(im,.09*fin,px,py)
def bip(f,d,v):
    t=np.arange(int(d*SR))/SR;return v*np.sin(2*np.pi*f*t)*np.exp(-t*38)
def souffle(d,v,mont=True):
    n=int(d*SR);x=sosfilt(butter(2,[300,3200],'band',fs=SR,output='sos'),np.random.default_rng(3).normal(0,1,n))
    return v*x*(np.linspace(0,1,n)**2 if mont else np.linspace(1,0,n)**2)
def put(a,p,s):
    p=max(0,p);e=min(len(a),p+len(s));a[p:e]+=s[:e-p]
tot=sum(round(s['duree']*F) for s in P);son=np.zeros(int(tot/F*SR),np.float32);n=0;prec=None
SON=len(sys.argv)>3   # 3e argument : refaire seulement le son (garde _v.mp4)
vw=subprocess.Popen(['cat'],stdin=subprocess.PIPE,stdout=subprocess.DEVNULL) if SON else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','_v.mp4'],stdin=subprocess.PIPE)
for s in P:
    L=round(s['duree']*F);p=int(n/F*SR);l=int(L/F*SR);print(f"{n/F:5.2f}s  {s.get('clip') or 'ralenti '+str(s['n'])}  {L/F:.2f}s",flush=True)
    if not SON:
     for im in (ralenti if 'n' in s else suivi)(s,n):vw.stdin.write(im.tobytes())
    if 'clip' in s:
        v=s.get('vitesse',1.);a=audio(s['clip'])[int(s.get('debut',0)/F*SR):];a=np.interp(np.arange(l)*v,np.arange(len(a)),a).astype(np.float32);k=int(.02*SR)
        a[:k]*=np.linspace(0,1,k);a[-k:]*=np.linspace(1,0,k);put(son,p,a);prec=a
        if s.get('plonge'):put(son,p+l-int(.35*SR),souffle(.35,.16))
        if s.get('z0'):put(son,p,souffle(.4,.14,False))
    else:
        while len(prec)<l*.5+SR:prec=np.concatenate([prec,prec[::-1]])   # le son ne s'arrête jamais
        b=sosfilt(butter(4,380,'low',fs=SR,output='sos'),np.interp(np.arange(l)*.5,np.arange(len(prec)),prec[::1]));b=b[:l]*.7;put(son,p,b.astype(np.float32))
        put(son,p,souffle(.3,.12,False));T=s['change']
        for i in range(4):put(son,p+int((T-.85+i*.04)*SR),bip(900+140*i,.12,.09))
        put(son,p+int((T-.27)*SR),souffle(.27,.05));put(son,p+int(T*SR),bip(190,.3,.45));put(son,p+int(T*SR),bip(1500,.12,.16));put(son,p+l-int(.3*SR),souffle(.3,.12))
    n+=L
vw.stdin.close();vw.wait();a=np.tanh(son*1.1);k=int(.25*SR);a[-k:]*=np.linspace(1,0,k);a.astype(np.float32).tofile('_a.f32')
subprocess.run(['ffmpeg','-v','error','-y','-i','_v.mp4','-f','f32le','-ar',str(SR),'-ac','1','-i','_a.f32','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[2]],check=True);print('durée',n/F)
