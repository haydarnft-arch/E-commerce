import cv2,sys,subprocess,numpy as np
# gris.py entree sortie : enlève la dominante bleue du tissu gris (tons froids -> gris chaud neutre)
v,o=sys.argv[1:3];c=cv2.VideoCapture(v)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','720x1280','-r','24','-i','-','-i',v,'-map','0:v','-map','1:a','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv420p','-c:a','copy',o],stdin=subprocess.PIPE)
while 1:
    r,f=c.read()
    if not r:break
    l=cv2.cvtColor((f/255.).astype(np.float32),cv2.COLOR_BGR2LAB);L,a,b=l[...,0],l[...,1],l[...,2]
    w=np.clip((62-L)/8,0,1)*np.clip((L-4)/6,0,1)     # pas les lampes ni les noirs
    k=np.clip((9-b)/6,0,1)*w; k=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.5)
    l[...,2]=b+(3.5-b)*k*(b<3.5); l[...,1]=a+(1.0-a)*k*(a<1)
    p.stdin.write(np.clip(cv2.cvtColor(l,cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8).tobytes())
p.stdin.close();p.wait()
