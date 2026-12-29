# masques « drapeau peint » : bandes de pinceau sec, 4 variantes 900x675
from pinceau import *
for k in range(4):
    r=np.random.default_rng(40+k);a=np.zeros((675,900),np.float32)
    for i in range(6):
        y=62+i*110+r.normal(0,6);x0=26+r.uniform(0,34);x1=800+r.uniform(0,60)
        P=[(x0,y+r.normal(0,5)),(300,y+r.normal(0,6)),(600,y+r.normal(0,6)),(x1,y+r.normal(0,8))]
        if i%2: P=[(900-x,y) for x,y in P]
        trait(a,P,138,.05,r,1.7)
    cv2.imwrite(f'../logo/masque{k}.png',(g2(lisse(a).astype(np.float32),.7)*255).astype(np.uint8))
