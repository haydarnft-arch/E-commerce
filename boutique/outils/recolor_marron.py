import numpy as np, sys
from PIL import Image
SHELL=np.array([55,34,29.]); CAMEL=np.array([178,124,74.])
def recolor(src, dst):
    a=np.asarray(Image.open(src).convert('RGB')).astype(float)
    R,G,B=a[...,0],a[...,1],a[...,2]; lum=a.mean(2)
    ws=np.clip((G-B-6)/14,0,1)*np.clip((150-lum)/30,0,1)*np.clip((25-np.abs(R-G))/10,0,1)
    wl=np.clip((R-B-12)/20,0,1)*np.clip((lum-110)/30,0,1)*(1-ws)
    ref_s=np.median(lum[ws>0.9]); ref_l=np.median(lum[wl>0.9])
    ns=SHELL[None,None,:]*(lum/ref_s)[...,None]
    nl=CAMEL[None,None,:]*(lum/ref_l)[...,None]
    out=a*(1-ws-wl)[...,None]+ns*ws[...,None]+nl*wl[...,None]
    Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(dst,quality=90)
    print(dst, ref_s, ref_l)
recolor(sys.argv[1], sys.argv[2])
