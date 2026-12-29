# 3 singes : image générée (ElevenLabs) -> calque blanc et calque noir
import sys,cv2,numpy as np
from PIL import Image
g=cv2.resize(cv2.imread(sys.argv[1],0),(1800,1800),interpolation=cv2.INTER_CUBIC)
w=(cv2.GaussianBlur(g,(0,0),1.2)>120).astype(np.uint8)
n,l,s,_=cv2.connectedComponentsWithStats(w);w=(np.isin(l,1+np.where(s[1:,4]>24)[0])).astype(np.uint8)
# silhouette : chaque colonne remplie du premier au dernier point blanc, bas lissé
S=np.zeros_like(w);X=np.where(w.any(0))[0];h=np.array([w[:,x].argmax() for x in X]);d=np.array([len(w)-w[::-1,x].argmax() for x in X])
from scipy.ndimage import percentile_filter as pf,uniform_filter1d as uf
d=np.minimum(d,uf(pf(d,60,61).astype(float),25))+np.random.default_rng(3).normal(0,5,len(X)).cumsum()*.12
for x,i,j in zip(X,h,d): S[i:max(i,int(j)),x]=1
ys,xs=np.where(S);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();L=x1-x0;o=(900-int((y1-y0)*880/L))//2
for m,nom,col in((w,'singes',(242,242,239)),(S&(1-w),'singes-noir',(18,18,20))):
    a=cv2.resize(m[y0:y1,x0:x1].astype(np.float32),(880,int((y1-y0)*880/L)),interpolation=cv2.INTER_AREA)
    r=np.zeros((900,900,4),np.uint8);r[...,:3]=col;r[o:o+a.shape[0],10:890,3]=a*255;Image.fromarray(r).save(f'out/logo-{nom}.webp',quality=92)
