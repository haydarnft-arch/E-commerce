import cv2,subprocess,numpy as np
# châssis rouge -> noir sur le slalom bordeaux (sous les feux, au centre)
c=cv2.VideoCapture('c2p.mp4');p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 24 -i - -i c2p.mp4 -map 0:v -map 1:a -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -c:a copy c2n.mp4'.split(),stdin=subprocess.PIPE)
Y,X=np.mgrid[0:1280,0:720].astype(np.float32);o=[];i=0
while 1:
    r,f=c.read()
    if not r:break
    h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);q=((h[...,2]>215)&(h[...,1]>150)&((h[...,0]<8)|(h[...,0]>172)));q[:640]=0;q[:,:120]=0;q[:,600:]=0
    g=f.copy()
    if q.sum()>150:
        y,x=np.nonzero(q);cx,cy=np.median(x),np.median(y);(_,_),(_,_),_=cv2.minAreaRect(np.c_[x,y].astype(np.float32));sl=np.polyfit(x,y,1)[0] if x.std()>10 else 0;sl=np.clip(sl,-.7,.7)
        u=(X-cx)+sl*(Y-cy);v=(Y-cy)-sl*(X-cx)
        k=np.clip((95-np.abs(u))/12,0,1)*np.clip((v-22)/8,0,1)*np.clip((230-v)/20,0,1)
        L=cv2.cvtColor((f/255.).astype(np.float32),cv2.COLOR_BGR2LAB);k*=np.clip((L[...,1]-6)/5,0,1)*np.clip((42-L[...,0])/8,0,1);k=cv2.GaussianBlur(k.astype(np.float32),(0,0),1)
        L[...,0]*=1-.45*k;L[...,1]*=1-.88*k;L[...,2]*=1-.6*k;g=np.clip(cv2.cvtColor(L,cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8)
    p.stdin.write(g.tobytes())
    if i in(80,100,112,124,136):o.append(np.vstack([f[500:],g[500:]]))
    i+=1
p.stdin.close();p.wait();cv2.imwrite('ch.jpg',cv2.resize(np.hstack(o),None,fx=.55,fy=.55))
