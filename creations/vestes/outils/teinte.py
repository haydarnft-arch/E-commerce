# Images sur cintre : une photo modèle rouge par vue -> 7 couleurs, mêmes pixels, même cadrage
import cv2,numpy as np,glob,json
from PIL import Image
from scipy import ndimage as nd
from multiprocessing import Pool
S=1500
COL=['black','navy-blue','royal-blue','red','fluor-pink','fluor-yellow','fluor-green']
def cible(c):
    im=cv2.imread(glob.glob(f'mock/{c}*_back*.jpg')[0]);return np.median(im[900:1100,700:1300].astype(np.float32),(0,1))
def lis(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def charge(f):
    im=cv2.imread(f'el/{f}.png',-1).astype(np.float32);a=im[...,3]/255
    lab,n=nd.label(a>.35);t=nd.sum(np.ones_like(a),lab,range(1,n+1));k=nd.binary_dilation(lab==1+int(np.argmax(t)),iterations=3);a=np.clip((a*k-.06)/.9,0,1)
    return im[...,:3],a
REP={}
def repere(f):
    _,a=charge(f);ys,xs=np.where(a>.5);h=a.shape[0]
    y0=ys.min();y1=ys.max()
    # axe du corps : milieu entre les deux bords du torse, sous les bras
    r=[]
    for y in range(int(h*.80),int(h*.88)):
        l=a[y]>.5;m=l.shape[0]//2;L=m
        c=np.where(np.diff(l.astype(int)))[0]
        g=[q for q in c if q<m];d=[q for q in c if q>m]
        if len(g) and len(d): r.append((g[-1],d[0]))
    r=np.median(np.array(r),0) if r else None
    return y0,y1,xs.min(),xs.max(),r
def vue(v):
    n,f=v;im,a=charge(f);y0,y1,x0,x1,b=repere(f)
    cx=im.shape[1]/2 if b is None else (b[0]+b[1])/2
    k=S*.965/(y1-y0);M=np.float32([[k,0,S/2-k*cx],[0,k,S*.012-k*y0]])
    im=cv2.warpAffine(im*a[...,None],M,(S,S),flags=cv2.INTER_AREA);a=cv2.warpAffine(a,M,(S,S),flags=cv2.INTER_AREA);im=im/np.maximum(a,.02)[...,None];im=im.clip(0,255)
    mx=im.max(2);sat=(mx-im.min(2))/np.maximum(mx,1);R=(im[...,2]>im[...,1]*1.15)
    w=lis(.22,.52,sat)*R;gris=im.mean(2,keepdims=True)
    base=im*(1-.85*(sat*R)[...,None]*(1-w[...,None]))+gris*.85*(sat*R)[...,None]*(1-w[...,None])   # retire le reflet rouge du blanc
    ref=np.median(mx[(w>.9)&(a>.9)]);t=mx/ref;g=im[...,:2].mean(2)/np.maximum(mx,1);ecl=np.clip(t-1,0,1)
    loin=t/np.maximum(cv2.GaussianBlur(t*(w>.5),(0,0),40)/np.maximum(cv2.GaussianBlur((w>.5).astype(np.float32),(0,0),40),.05),.2)
    for c in COL:
        T=cible(c)
        if c=='black':
            u=np.clip(t*np.clip(loin,.4,1.8)**1.6,0,2.2);o=np.array([34,31,31],np.float32)*(u**1.7)[...,None]+4
        elif c=='red': o=im
        else:
            if c=='navy-blue': T=np.maximum(T,np.array([66,38,26]));p=1.45
            else: p=1.05 if c=='royal-blue' else .92
            o=T*(np.clip(t,0,1.9)**p)[...,None];o=o+(255-o)*(ecl*.35)[...,None]
            if c=='navy-blue': o=T*(np.clip(t*np.clip(loin,.5,1.7),0,2)**p)[...,None]
        r=base*(1-w[...,None])+o*w[...,None]
        A=np.dstack([r.clip(0,255),a*255]).astype(np.uint8)
        Image.fromarray(cv2.cvtColor(A,cv2.COLOR_BGRA2RGBA)).save(f'v7/{c}_{n}.webp',quality=84,alpha_quality=90,method=4)
    # relief du tissu pour le flocage (128 = neutre)
    l=cv2.GaussianBlur(t,(0,0),2.2);l=l/np.maximum(cv2.GaussianBlur(t,(0,0),45),.1);Image.fromarray((128+(l-1)*330).clip(0,255).astype(np.uint8)).save(f'v7/relief_{n}.png')
    return n,f,b,float(cx),float(k),float(y0)
if __name__=='__main__':
    with Pool(3) as p:
        for r in p.map(vue,[('face','f2'),('dos','b1'),('ouverte','o2')]): print(r)
    o=Image.new('RGB',(2100,900),(176,182,186))
    for i,c in enumerate(COL):
        for j,n in enumerate(('face','dos','ouverte')):
            q=Image.open(f'v7/{c}_{n}.webp').resize((300,300));o.paste(q,(i*300,j*300),q)
    o.save('v7/planche.png')
