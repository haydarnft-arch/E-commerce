import cv2,numpy as np
# change la couleur de l'habit bleu, pixel par pixel : (clarté, écart de contraste, a, b) en LAB
REF=26.
C={'marine':(9.5,.42,1.9,-.6),'noir':(9,.42,2.5,3),'kaki':(25,.97,3.6,21.5),'gris':(20.5,.85,4.6,7.6),'marron':(14,.61,12,10.3),'bordeaux':(14.5,.62,22.5,9)}
def masque(L):
    b=cv2.GaussianBlur(L[...,2],(0,0),.7);a=np.clip((-1.5-b)/6,0,1)
    # garder l'habit seulement : ni panneau bleu du tunnel, ni compteur du scooter
    n,l,q,_=cv2.connectedComponentsWithStats((a>.3).astype(np.uint8));
    if n>1:
        g=q[1:,4].max();ok=np.zeros(n,np.float32);ta=[0]+[float(L[...,1][l==i].mean()) if q[i,4]>.02*g else 9. for i in range(1,n)];gros=[i for i in range(1,n) if q[i,4]>.15*g and ta[i]>3]
        if not gros:return np.zeros_like(a,np.float32)
        x0=min(q[i,0] for i in gros);x1=max(q[i,0]+q[i,2] for i in gros);y0=min(q[i,1] for i in gros);h=max(q[i,1]+q[i,3] for i in gros)-y0;w=x1-x0
        for i in range(1,n):
            x,y,l1,h1,A=q[i];ok[i]=i in gros or (A>8 and y>y0-.12*h and x>=x0-.08*w and x+l1<=x1+.05*w) or (ta[i]>3 and A>.0025*g and ((y>y0-6 and x+l1>x0-.12*w and x<x1+.12*w and A>.02*g) or (y>y0+.4*h and x+l1>x0-.5*w and x<x1+.5*w)))
        a=a*cv2.dilate(ok[l],np.ones((5,5)))
    # liseré bleu entre habit et manches : on élargit de 3 px là où il reste du bleu
    pres=cv2.dilate((a>.5).astype(np.uint8),np.ones((7,7)));a=np.maximum(a,np.clip((15-b)/16,0,1)*pres)
    return cv2.GaussianBlur(a.astype(np.float32),(0,0),.6)
def teinte(f,c,m=None,ref=None):
    L=cv2.cvtColor(f.astype(np.float32)/255,cv2.COLOR_BGR2LAB)
    if m is None:m=masque(L)
    p=m>.95;ref=REF if ref is None else ref
    l0,k,a,b=C[c];l=np.clip(l0+(L[...,0]-ref)*k,1,98);s=np.clip(l/l0,.3,1.7)**.7
    N=np.dstack([l,a*s,b*s]).astype(np.float32);m=m[...,None]
    o=cv2.cvtColor(L*(1-m)+N*m,cv2.COLOR_LAB2BGR);return np.clip(o*255,0,255).astype(np.uint8)
