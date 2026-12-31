import cv2,subprocess,numpy as np
# réchauffe le tissu gris (image d'arrivée + clip de face)
def cor(f,M=None):
    L=cv2.cvtColor((f/255.).astype(np.float32),cv2.COLOR_BGR2LAB);l,a,b=L[...,0],L[...,1],L[...,2]
    k=np.clip((9-b)/3,0,1)*np.clip((l-14)/8,0,1)*np.clip((64-l)/6,0,1)
    k=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.2)
    if M is not None:k=k*M
    L[...,2]=b+(8-b)*k*(b<8);L[...,1]=a+(2.6-a)*k*(a<2.6)
    return np.clip(cv2.cvtColor(L,cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8)
b=cv2.imread('b3n.png');M=np.zeros(b.shape[:2],np.float32);M[400:1100]=cv2.imread('g.jpg')[:,1512:,0]/255.
cv2.imwrite('b3w.png',cor(b,M))
c=cv2.VideoCapture('d3.mp4');p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 720x1280 -r 24 -i - -i d3.mp4 -map 0:v -map 1:a -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p -c:a copy d3w.mp4'.split(),stdin=subprocess.PIPE)
Y,X=np.mgrid[0:1280,0:720].astype(np.float32);Z=np.clip((X-250)/60,0,1)*np.clip((Y-380)/40,0,1)*np.clip((1000-Y)/60,0,1)
for i in range(45):
    r,f=c.read();p.stdin.write(cor(f,Z).tobytes())
p.stdin.close();p.wait()
