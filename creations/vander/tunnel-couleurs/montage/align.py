import cv2,sys,numpy as np
# align.py ref.png edit.jpg sortie.png : recale l'édition sur la frame figée
r=cv2.imread(sys.argv[1]);e=cv2.resize(cv2.imread(sys.argv[2]),(720,1280),interpolation=cv2.INTER_AREA)
g=lambda i:cv2.Canny(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),50,120).astype(np.float32)
G=lambda i:cv2.GaussianBlur(g(i),(0,0),3)
W=np.eye(2,3,dtype=np.float32)
cc,W=cv2.findTransformECC(G(r),G(e),W,cv2.MOTION_AFFINE,(3,200,1e-6),None,5)
a=cv2.warpAffine(e,W,(720,1280),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
print('corr',cc,W.round(4).tolist())
d=cv2.absdiff(a,r).mean(2);print('diff haut (hors gilet)',d[:480].mean(),'bas',d[480:].mean())
cv2.imwrite(sys.argv[3],a);cv2.imwrite(sys.argv[3]+'_ctl.jpg',np.hstack([r,a,cv2.applyColorMap(np.clip(d*3,0,255).astype(np.uint8),cv2.COLORMAP_INFERNO)]))
