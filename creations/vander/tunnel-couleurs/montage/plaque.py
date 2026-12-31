import cv2,sys,subprocess,numpy as np
# plaque.py entree.mp4 sortie.mp4 : remplace la plaque lisible par une plaque gris foncé vierge
v,o=sys.argv[1:3];c=cv2.VideoCapture(v);fr=[]
while 1:
    r,f=c.read()
    if not r:break
    fr.append(f)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','24','-i','-','-i',v,'-map','0:v','-map','1:a','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','-c:a','copy',o],stdin=subprocess.PIPE)
k=0
for f in fr:
    g=cv2.copyMakeBorder(f,0,40,0,0,cv2.BORDER_REPLICATE)
    h=cv2.cvtColor(g,cv2.COLOR_BGR2HSV);H,S,V=[h[...,i].astype(int) for i in range(3)]
    b=((H>95)&(H<125)&(S>90)&(V>70)).astype(np.uint8);b[:1130]=0
    b=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    if b.sum()>60:
        y,x=np.nonzero(b);x0,x1,y0=x.min()-8,x.max()+8,y.min()-10
        if x1-x0<90:x1=max(x1,x0+145) if x0<360 else x1
        w=((S<95)&(V>95)).astype(np.uint8);z=np.zeros_like(b);z[max(y0,0):,max(x0,0):x1]=1
        m=(w|b)*z;m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
        n,l,s,_=cv2.connectedComponentsWithStats(m);j=1+np.argmax(s[1:,4])
        q,_=cv2.findContours((l==j).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        hu=cv2.convexHull(max(q,key=len));M=np.zeros(b.shape,np.uint8);cv2.fillConvexPoly(M,hu,255)
        M=cv2.dilate(M,np.ones((5,5),np.uint8));a=(cv2.GaussianBlur(M,(0,0),1.2)/255.)[...,None]
        yy=np.linspace(54,36,g.shape[0]-1130)[:,None,None]*np.array([.74,.88,1.0])
        d=np.zeros_like(g,float);d[1130:]=yy;d+=np.random.normal(0,2,g.shape[:2])[...,None]
        g=np.clip(g*(1-a)+d*a,0,255).astype(np.uint8);k+=1
    p.stdin.write(g[:1280].tobytes())
p.stdin.close();p.wait();print('images corrigées',k,'/',len(fr))
