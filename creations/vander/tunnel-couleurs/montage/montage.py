import cv2,sys,json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
# montage.py plan.json sortie.mp4   (0 crédit : image figée + pastilles + son)
P=json.load(open(sys.argv[1]));W,H,F,SR=1080,1920,24,48000
COL=[(62,84,88),(44,28,92),(58,34,28),(96,92,90)]  # BGR kaki bordeaux marine gris
COL[0]=(50,88,92)
up=lambda f:cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4)
def frames(p):
    c=cv2.VideoCapture(p);o=[]
    while 1:
        r,f=c.read()
        if not r:return o
        o.append(f)
def audio(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).copy()
ease=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
def back(t):
    t=min(max(t,0),1);s=1.9;return 1+(s+1)*(t-1)**3+s*(t-1)**2
def disque(im,x,y,r,col,ep=0,a=1.):
    S=16;ov=im.copy()
    if ep:cv2.circle(ov,(int(x*S),int(y*S)),int(r*S),col,ep,cv2.LINE_AA,4)
    else:cv2.circle(ov,(int(x*S),int(y*S)),int(r*S),col,-1,cv2.LINE_AA,4)
    return cv2.addWeighted(ov,a,im,1-a,0)
def pastilles(im,t,D,de,vers,cx,cy):
    # t en s ; apparition .30, anneau glisse .95-1.25, sortie D-.22
    R,E=38,112;sortie=1-ease((t-(D-.24))/.18)
    xs=[cx+(i-1.5)*E for i in range(4)]
    if t<.28 or sortie<=0:return im
    for i,x in enumerate(xs):
        k=back((t-.30-i*.05)/.22)*sortie
        if k<=.02:continue
        im=disque(im,x+2,cy+5,R*k+3,(0,0,0),0,.28)
        im=disque(im,x,cy,R*k,COL[i]);im=disque(im,x,cy,R*k,(235,240,245),3)
    g=ease((t-.95)/.30);x=xs[de]+(xs[vers]-xs[de])*g
    k=back((t-.40)/.2)*sortie
    if k>.02:im=disque(im,x,cy,(R+13)*k,(255,255,255),6)
    return im
def bip(f,d,v):
    t=np.arange(int(d*SR))/SR;return v*np.sin(2*np.pi*f*t)*np.exp(-t*38)
def souffle(d,v,mont=True):
    n=int(d*SR);x=np.random.default_rng(3).normal(0,1,n);x=sosfilt(butter(2,[300,3200],'band',fs=SR,output='sos'),x)
    e=np.linspace(0,1,n)**2 if mont else np.linspace(1,0,n)**2;return v*x*e
vw=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','_v.mp4'],stdin=subprocess.PIPE)
son=[];n=0
def put(a,pos,s):
    e=min(len(a),pos+len(s));a[pos:e]+=s[:e-pos]
for s in P:
    fr=frames(s['clip'])[s.get('debut',0):s.get('fin')]
    for f in fr:vw.stdin.write(up(f).tobytes())
    au=audio(s['clip'])[int(s.get('debut',0)/F*SR):];L=int(len(fr)/F*SR);au=np.pad(au,(0,max(0,L-len(au))))[:L]
    k=int(.03*SR);au[:k]*=np.linspace(0,1,k)
    put(au,L-int(.45*SR),souffle(.45,.10));son.append(au);n+=len(fr)
    if 'vers' in s:
        D=s.get('fige',2.2);N=round(D*F);A=up(fr[-1]);B=up(cv2.imread(s['apres']))
        for i in range(N):
            t=i/F;m=float(np.clip((t-1.22)/.09,0,1))
            im=A if m<=0 else B if m>=1 else cv2.addWeighted(B,m,A,1-m,0)
            vw.stdin.write(pastilles(im.copy(),t,D,s['de'],s['vers'],s.get('cx',540),s.get('cy',1240)).tobytes())
        q=np.zeros(int(N/F*SR),np.float32);b=sosfilt(butter(4,420,'low',fs=SR,output='sos'),audio(s['clip']))
        b=b[-int(2.6*SR):][:len(q)];b=np.pad(b,(0,len(q)-len(b)));q+=(.35*b).astype(np.float32)
        for i in range(4):put(q,int((.32+i*.05)*SR),bip(900+140*i,.12,.10))
        put(q,int(.95*SR),souffle(.27,.05));put(q,int(1.22*SR),bip(190,.3,.45));put(q,int(1.22*SR),bip(1500,.12,.16))
        put(q,int((D-.3)*SR),souffle(.3,.10));son.append(q);n+=N
vw.stdin.close();vw.wait()
a=np.concatenate(son);a=np.tanh(a*1.1);a[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))
a.astype(np.float32).tofile('_a.f32')
subprocess.run(['ffmpeg','-v','error','-y','-i','_v.mp4','-f','f32le','-ar',str(SR),'-ac','1','-i','_a.f32','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[2]],check=True)
print('durée',n/F)
