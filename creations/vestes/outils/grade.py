import cv2,numpy as np,glob,base64,json
S=1100
cols=['black','navy-blue','royal-blue','red','fluor-pink','fluor-yellow','fluor-green']
def rd(c,v): return cv2.imread(glob.glob(f'mock/{c}*_{v}*.jpg')[0]).astype(np.float32)
box={'back':(900,1100,700,1300),'front':(900,1100,650,900),'left':(900,1300,900,1150),'right':(900,1300,850,1100)}
yy,xx=np.mgrid[0:S,0:S]/S
light=(1.13-.30*yy)*(1.07-.16*xx)          # lumière venant du haut à gauche
out={};rel={}
def vue(v):
    out={};rel={}
    m=cv2.resize(cv2.imread(f'v3/mask_{v}.png',0),(S,S)).astype(np.float32)/255
    for c in cols:
        im=rd(c,v);y0,y1,x0,x1=box[v];a=np.median(im[y0:y1,x0:x1],(0,1))
        by=box['back'];r=np.median(rd(c,'back')[by[0]:by[1],by[2]:by[3]],(0,1))
        im=cv2.resize(im,(S,S),interpolation=cv2.INTER_AREA)
        sat=cv2.cvtColor(im.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV)[...,1:2]/255.
        w=np.clip((sat-.2)*4,0,1) if c!='black' else 1
        im=im*(1+(np.clip(r/np.maximum(a,8),.6,1.8)-1)*w)
        L=im.max(2);mm=(m>.9).astype(np.float32)*(L<(75 if c=='black' else 999));b=cv2.GaussianBlur(L*mm,(0,0),26)/np.maximum(cv2.GaussianBlur(mm,(0,0),26),.02);d=np.clip(L-b,-60,60)*(mm>0)
        k=.75 if c!='black' else 1.5
        g=(L+d*k+(7 if c=='black' else 0)*(mm>0)).clip(0,None)/np.maximum(L,1)
        im=im*np.minimum(g,3)[...,None]*light[...,None]
        n=np.random.default_rng(1).normal(0,1.6,(S,S,1)); im=(im+n)
        im=cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),1.3),-.35,0).clip(0,255)
        f=f'v3/{c}_{v}.webp'
        cv2.imwrite(f'v3/x{v}.png',np.dstack([im,m*255]).astype(np.uint8))
        from PIL import Image; Image.open(f'v3/x{v}.png').save(f,quality=80,alpha_quality=80)
        out[f'{c}_{v}']='data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
    # relief : moyenne noir+rouge+bleu, plis moyens seulement
    q=0
    for c in('red','black','royal-blue'):
        L=cv2.GaussianBlur(cv2.resize(rd(c,v).max(2),(S,S),interpolation=cv2.INTER_AREA),(0,0),3.2)
        mm=(m>.9).astype(np.float32);b=cv2.GaussianBlur(L*mm,(0,0),30)/np.maximum(cv2.GaussianBlur(mm,(0,0),30),.02); q=q+np.clip((L-b)/(b+12),-.3,.3)*mm
    q=q/3; f=f'v3/r_{v}.webp'
    Image.fromarray((128+q*420).clip(0,255).astype(np.uint8)).save(f,quality=88)
    rel[v]='data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
    return out,rel
from multiprocessing import Pool
for o,r in Pool(4).map(vue,list(box)): out.update(o);rel.update(r)
json.dump({'ph':out,'rel':rel},open('v3/data.json','w'));print(len(json.dumps(out)),len(json.dumps(rel)))
