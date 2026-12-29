# Cartes par vue : masque (détourage), relief (lumière du tissu). Calculées sur la couleur la plus lisible.
import cv2,numpy as np,glob
from scipy import ndimage as nd
def load(c,v):
    f=[x for x in glob.glob(f'mock/{c}_{v}*.jpg')][0]; return cv2.imread(f)
names={'back':'red','front':'red','left':'red','right':'red'}
for v,c in names.items():
    im=load(c,v); H=im.shape[0]
    print(v,im.shape,'trim',im.min(2)[:,H//2][:260:20])
    bg=(im.min(2)>=250).astype(np.uint8)
    lab,n=nd.label(bg); edge=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
    m=1-np.isin(lab,list(edge)).astype(np.float32)
    m=nd.binary_opening(m>0,iterations=2).astype(np.float32)
    m=cv2.GaussianBlur(cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))),(0,0),1.2)
    g=np.max(im,2).astype(np.float32); 
    lo=cv2.GaussianBlur(g,(0,0),70); r=cv2.GaussianBlur(g,(0,0),1.5)/np.maximum(lo,20)
    r=np.clip(1+(r-1)*1.5,.45,1.5)
    cv2.imwrite(f'v3/mask_{v}.png',cv2.resize(m*255,(1000,1000),interpolation=cv2.INTER_AREA))
    cv2.imwrite(f'v3/relief_{v}.png',cv2.resize((r*128).clip(0,255),(1000,1000),interpolation=cv2.INTER_AREA))
    a=cv2.resize(m,(500,500))[...,None]; b=cv2.resize(im,(500,500))
    cv2.imwrite(f'v3/t_{v}.png',np.hstack([(b*a+np.array([90,60,40])*(1-a)),cv2.cvtColor(cv2.resize((r*128).clip(0,255).astype(np.uint8),(500,500)),cv2.COLOR_GRAY2BGR)]))
cv2.imwrite('v3/t.png',np.vstack([np.hstack([cv2.imread(f'v3/t_{a}.png'),cv2.imread(f'v3/t_{b}.png')]) for a,b in(('back','front'),('left','right'))]))
