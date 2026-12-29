# pose un flocage sur une veste : pose.py couleur vue logo cx cy taille sortie
import numpy as np,sys
from PIL import Image
def pose(v,logo,cx,cy,t,rel):
    S=v.width;n=int(S*t);l=Image.open(logo).convert('RGBA').resize((n,n),Image.LANCZOS);c=Image.new('RGBA',v.size);c.paste(l,(round(S*cx-n/2),round(S*cy-n/2)))
    c=np.asarray(c).astype(np.float32);r=np.asarray(Image.open(rel).convert('L').resize(v.size)).astype(np.float32)/128
    b=np.asarray(v).astype(np.float32);a=c[...,3:]/255*.97;rgb=c[...,:3]*np.clip(.93*(1+(r-1)*.42),.5,1.06)[...,None]
    b[...,:3]=b[...,:3]*(1-a)+rgb*a;return Image.fromarray(b.clip(0,255).astype(np.uint8))
if __name__=='__main__':
    fond=(178,180,181)
    def m(coul,*p):
        o=[]
        for vue,l in p:
            v=Image.open(f'v7/{coul}_{vue}.webp').convert('RGBA')
            for q in l: v=pose(v,f'logo/{q[0]}.png',*q[1:],f'v7/relief_{vue}.png')
            f=Image.new('RGB',v.size,fond);f.paste(v,(0,0),v);o.append(f)
        return o
    CX=.5
    d=(CX,.492,.285)
    J={'ref-noir-94':('black','c94_blanc'),'ref-royal-13':('royal-blue','c13_blanc'),'ref-rouge-95':('red','c95_blanc'),'ref-noir-maghrebi':('black','maghrebi_blanc')}
    for k,(c,l) in J.items(): m(c,('dos',[(l,*d)]))[0].save(f'v7/{k}.jpg',quality=92)
    f=m('black',('face',[('p_dz',.585,.345,.085)]))[0];f.save('v7/ref-face.jpg',quality=92)
    s=Image.new('RGB',(2000,1000));[s.paste(Image.open(f'v7/{k}.jpg').resize((500,500)),(i%4*500,i//4*500)) for i,k in enumerate([*J,'ref-face'])];s.save('sheet.png')
