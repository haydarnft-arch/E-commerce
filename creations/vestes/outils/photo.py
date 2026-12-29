import cv2,numpy as np
from PIL import Image
im=cv2.imread('../el/poa.png');H,W=im.shape[:2];x0,x1,y0,y1=int(.62*W),int(.75*W),int(.22*H),int(.32*H)
c=im[y0:y1,x0:x1];h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);m=((h[...,1]>90)&(h[...,2]>50))|(c.min(2)>105);m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25)));n,l,s,_=cv2.connectedComponentsWithStats(m);i=1+s[1:,4].argmax();x,y,w,hh=s[i][:4];print(x0+x,y0+y,w,hh)
X,Y=x0+x,y0+y;p=16;a=[X-p,X+w+p,Y-p,Y+hh+p]
# tissu voisin (juste dessous) fondu à la place du drapeau
d=hh+2*p+6;M=np.zeros((H,W),np.uint8);M[a[2]:a[3],a[0]:a[1]]=255
src=np.roll(im,-d,0);o=cv2.seamlessClone(src,im,M,((a[0]+a[1])//2,(a[2]+a[3])//2),cv2.NORMAL_CLONE)
e=Image.open('out/pays-dz-coeur.webp').convert('RGBA');t=int(w*1.12);al=cv2.resize(np.asarray(e)[...,3],(t,t),interpolation=cv2.INTER_AREA)/255.
cx,cy=X+w//2,Y+hh//2;ys,xs=cy-t//2,cx-t//2;z=o[ys:ys+t,xs:xs+t].astype(float);g=z.mean(2);r=np.clip(cv2.GaussianBlur(g,(0,0),2)/max(g.mean(),1),.8,1.15)[...,None];al=cv2.GaussianBlur(al,(0,0),.8)[...,None]*.97
o[ys:ys+t,xs:xs+t]=np.clip(z*(1-al)+np.array([222,226,228])*r*al,0,255)
cv2.imwrite('photo.jpg',o,[1,90]);cv2.imwrite('ph.png',o[int(.05*H):int(.6*H)][::1])
