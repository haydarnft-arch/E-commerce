import cv2,sys,json,subprocess,numpy as np,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from teinte import teinte,masque
from scipy.signal import butter,sosfilt
# matrix.py plan.json sortie.mp4 : UN plan continu, l'habit change par balayage de 0,2 s
P=json.load(open(sys.argv[1]));W,H,F,SR=1080,1920,24,48000
PA={'kaki':(38,70,72),'bordeaux':(48,22,84),'marine':(42,31,24),'gris':(68,68,68)};O=list(PA)
def frames(p,a,b):
    c=cv2.VideoCapture(p);i=0
    while 1:
        r,f=c.read()
        if not r or (b and i>=b):return
        if i>=a:yield f
        i+=1
def back(t):
    t=min(max(t,0),1);return 1+2.7*(t-1)**3+1.7*(t-1)**2
ease=lambda t:float(np.clip(t,0,1)**2*(3-2*np.clip(t,0,1)))
def disque(im,x,y,r,col,ep=-1,a=1.):
    if r<=.5:return im
    ov=im.copy() if a<1 else im;cv2.circle(ov,(int(x*16),int(y*16)),int(r*16),col,ep,cv2.LINE_AA,4);return ov if a>=1 else cv2.addWeighted(ov,a,im,1-a,0)
def pastilles(im,t,i,cx,cy):          # t=0 au changement
    if not -1.0<t<1.15:return im
    out=1-ease((t-.95)/.2);R,E=40,116;xs=[cx+(k-1.5)*E for k in range(4)]
    for k,x in enumerate(xs):
        q=back((t+1-k*.05)/.25)*out
        im=disque(im,x+2,cy+5,R*q+3,(0,0,0),-1,.3);im=disque(im,x,cy,R*q,PA[O[k]]);im=disque(im,x,cy,R*q,(235,240,245),3)
    x=xs[i-1]+(xs[i]-xs[i-1])*ease((t+.25)/.25);return disque(im,x,cy,(R+13)*max(0,back((t+.85)/.2))*out,(255,255,255),6)
ch=P['changements'];rng=np.random.default_rng(1);GR=[rng.normal(0,2.2,(H//2,W//2)).astype(np.float32) for _ in range(6)]
son=[];n=0
vw=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',f'_m{os.getpid()}.mp4'],stdin=subprocess.PIPE)
for s in P['prises']:
    d=0
    for f in frames(s['clip'],s['de'],s.get('a')):
        i=sum(n>=c['image'] for c in ch);t=min(((n-c['image'])/F for c in ch),key=abs)
        if s['bleu']:
            L=cv2.cvtColor(f.astype(np.float32)/255,cv2.COLOR_BGR2LAB);m=masque(L);g=teinte(f,O[i],m)
            k=[c for c in ch if 0<=n-c['image']<5]
            if k:                                   # balayage de haut en bas
                y=np.nonzero(m.max(1)>.5)[0];y0,y1=y.min(),y.max();v=y0+(y1-y0+120)*(n-k[0]['image']+1)/5-60
                w=1/(1+np.exp((np.arange(f.shape[0])-v)/14))[:,None,None];g=(g*w+teinte(f,O[i-1],m)*(1-w)).astype(np.uint8)
            f=g
        im=cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(im,(0,0),1.6);im=cv2.addWeighted(im,1.35,b,-.35,0)
        im=np.clip(im+cv2.resize(GR[n%6],(W,H))[...,None],0,255).astype(np.uint8)
        k=min(range(len(ch)),key=lambda j:abs(n-ch[j]['image']));im=pastilles(im,(n-ch[k]['image'])/F,k+1,*ch[k]['pastilles'])
        vw.stdin.write(im.tobytes());n+=1;d+=1
    r=subprocess.run(['ffmpeg','-v','error','-i',s['clip'],'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    a=np.frombuffer(r,np.float32).copy();a*=.09/(np.sqrt((a**2).mean())+1e-6);p=int(s['de']/F*SR);l=int(d/F*SR);a=np.pad(a[p:p+l+4800],(0,max(0,l+4800-len(a[p:]))));son.append((l,a))
vw.stdin.close();vw.wait();T=int(n/F*SR);A=np.zeros(T+9600,np.float32);p=0;x=4800
for j,(l,a) in enumerate(son):
    e=a[:l+x].copy()
    if j:e[:x]*=np.linspace(0,1,x)
    e[-x:]*=np.linspace(1,0,x);A[p:p+len(e)]+=e;p+=l
def put(t,s):
    q=max(0,int(t*SR));e=min(len(A),q+len(s));A[q:e]+=s[:e-q].astype(np.float32)
bip=lambda f,d,v,k=38:v*np.sin(2*np.pi*f*np.arange(int(d*SR))/SR)*np.exp(-np.arange(int(d*SR))/SR*k)
z=sosfilt(butter(2,[300,3200],'band',fs=SR,output='sos'),rng.normal(0,1,SR))
for c in ch:
    t=c['image']/F
    for i in range(4):put(t-1+i*.05,bip(900+140*i,.12,.07))
    put(t-.3,.10*z[:int(.3*SR)]*np.linspace(0,1,int(.3*SR))**2);put(t,bip(58,.7,.5,6));put(t,bip(1500,.12,.13))
A=np.tanh(A[:T]*1.1);A[-12000:]*=np.linspace(1,0,12000);A.astype(np.float32).tofile(f'_m{os.getpid()}.f32')
subprocess.run(['ffmpeg','-v','error','-y','-i',f'_m{os.getpid()}.mp4','-f','f32le','-ar',str(SR),'-ac','1','-i',f'_m{os.getpid()}.f32','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[2]],check=True);print('durée',n/F)
