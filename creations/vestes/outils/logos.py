from pinceau import *
import json,sys
D=2000
Z=lambda:np.zeros((D,D),bool)
def ic(n,x,y,w,rot=0,flip=False):
    a=cv2.imread(f'i_{n}.png',0);a=a[:,::-1].copy() if flip else a
    ys,xs=np.where(a>128);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];k=w*4/a.shape[1]
    M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),rot,k);M[0,2]+=(x+60)*4+w*2-a.shape[1]/2;M[1,2]+=(y+60)*4+a.shape[0]*k/2-a.shape[0]/2
    return cv2.warpAffine(a,M,(D,D),flags=cv2.INTER_AREA)>128
gros=lambda m,r:cv2.dilate(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))>0
def poly(*P):
    a=np.zeros((D,D),np.uint8)
    for p in P: cv2.fillPoly(a,[np.int32((np.array(p)+60)*4)],1)
    return a>0
def pose(base,haut,r=13): return (base&~gros(haut,r))|haut
def rugueux(m,s=5,a=2.2,seed=0):
    r=np.random.default_rng(seed);f=[g2(r.standard_normal((D,D)),s).astype(np.float32) for _ in(0,1)];y,x=np.mgrid[:D,:D].astype(np.float32)
    return cv2.remap(m.astype(np.float32),x+f[0]/f[0].std()*a,y+f[1]/f[1].std()*a,cv2.INTER_LINEAR)>.5
def tour(x,y,w,h,p=.42,et=11,seed=0,fuite=16):
    """immeuble vu de l'angle : arête à x+w*p ; fenêtres découpées, façade gauche éclairée"""
    r=np.random.default_rng(seed);e=x+w*p;m=poly([(x,y+fuite),(e,y),(e,y+h),(x,y+h)],[(e,y),(x+w,y+fuite),(x+w,y+h),(e,y+h)])
    t=poly([(e-.8,y+5),(e+.8,y+5),(e+.8,y+h),(e-.8,y+h)])
    for (a,b,n,s) in((x,e,3,1),(e,x+w,4,-1)):
        for i in range(et):
            for j in range(n):
                u0,u1=(j+.24)/n,(j+.8)/n;q=[]
                for u,v in((u0,.2),(u1,.2),(u1,.72),(u0,.72)):
                    X=a+(b-a)*u;pers=fuite*((1-u) if s>0 else u);Y=y+pers+7+(h-pers-7)*(i+v)/et;q.append((X,Y))
                if r.random()<.9:t|=poly(q)
                if r.random()<.35:                       # rideau / balcon
                    c=np.array(q);t&=~poly([c[0],(c[0]+c[1])/2,(c[3]+c[2])/2,c[3]])
    return rugueux(m&~t|poly([(x-3,y+fuite+1),(e,y-4),(x+w+3,y+fuite+1),(x+w+3,y+fuite+5),(e,y+1),(x-3,y+fuite+5)]),6,1.6,seed)
def eiffel(x,y,w,h):
    o=[];N=60
    lar=lambda v:w/2*(.035+.965*v**2.6)
    a=np.zeros((D,D),np.uint8);cx=x+w/2
    G=[(cx-lar(v),y+h*v) for v in np.linspace(0,1,N)];R=[(cx+lar(v),y+h*v) for v in np.linspace(0,1,N)][::-1];m=poly(G+R)
    t=np.zeros((D,D),np.uint8)
    for v0,v1,n in((.24,.52,5),(.57,.74,3)):               # croisillons
        for i in range(n):
            a0=v0+(v1-v0)*i/n;a1=v0+(v1-v0)*(i+1)/n;l0,l1=lar(a0)*.62,lar(a1)*.62;ym=y+h*(a0+a1)/2;g=.9
            for P in([(cx-l0*.6,y+h*a0+g),(cx+l0*.6,y+h*a0+g),(cx,ym-g)],[(cx-l1*.6,y+h*a1-g),(cx+l1*.6,y+h*a1-g),(cx,ym+g)]): cv2.fillPoly(t,[np.int32((np.array(P)+60)*4)],1)
    cv2.ellipse(t,(int((cx+60)*4),int((y+h+60)*4)),(int(w*.27*4),int(h*.17*4)),0,180,360,1,-1)
    t|=poly([(cx-lar(.66)*.0,0)]*3).astype(np.uint8)
    m&=~(t>0)
    for v,e in((.545,2.4),(.765,3)): m|=poly([(cx-lar(v)*1.22,y+h*v-e),(cx+lar(v)*1.22,y+h*v-e),(cx+lar(v)*1.22,y+h*v+e),(cx-lar(v)*1.22,y+h*v+e)])
    return rugueux(m|poly([(cx-1.3,y-14),(cx+1.3,y-14),(cx+1.6,y+30),(cx-1.6,y+30)]),6,1.4)
def coup(P,w,q=.5,seed=1,sec=2.2):
    a=np.zeros((D,D),np.float32);trait(a,[((x+60)*4,(y+60)*4) for x,y in P],w*4,q,np.random.default_rng(seed),sec);return lisse(a)
def nb(t,x,y,h,ep=30,**k): return mot(t,x,y,h,ep,**k)[0]
def lune(cx,cy,r,seed=2):
    a=[np.radians(t) for t in range(48,313,12)];m=coup([(cx+r*np.cos(t),cy+r*np.sin(t)) for t in a],r*.42,.35,seed,2)
    return m
def etoile(cx,cy,r,rot=-14): return rugueux(poly([(cx+(r if i%2==0 else r*.42)*np.cos(np.radians(rot-90+36*i)),cy+(r if i%2==0 else r*.42)*np.sin(np.radians(rot-90+36*i))) for i in range(10)]),7,2.6)
def cale(b,r):
    ys,xs=np.where(b|r);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;k=1160/max(y1-y0,x1-x0);M=np.float32([[k,0,600-k*(x0+x1)/2],[0,k,600-k*(y0+y1)/2]])
    return [cv2.warpAffine(m.astype(np.float32),M,(1200,1200),flags=cv2.INTER_LINEAR)>.5 for m in(b,r)]
def disque(x,y,r):
    a=np.zeros((D,D),np.uint8);cv2.circle(a,(int((x+60)*4),int((y+60)*4)),int(r*4),1,-1);return rugueux(a>0,7,3)
LG={}
def A(k,n,b,r=None): LG[k]=(n,*cale(b,r if r is not None else Z()))
A('c95','95 la tour',pose(tour(20,-14,112,288,seed=4),nb('95',62,98,150,30,seed=5)))
A('c94','94 en feu',pose(ic('wildfires',52,2,196),nb('94',34,106,152,33,seed=9)))
n=nb('93',46,104,150,33,seed=12);A('c93','93 les blocs',pose(pose(tour(34,40,78,220,seed=7,et=9),tour(196,18,76,244,.55,10,8)),n))
n=nb('91',56,122,146,32,seed=21);A('c91','91 roue arrière',pose(ic('motorcycle',86,-4,150,-28),n,9))
A('c75','75 Paname',pose(eiffel(74,-46,210,330),nb('75',50,134,142,31,seed=31)))
A('c13','13 soleil',pose(disque(146,92,96)&~gros(ic('palm-tree',84,8,132),3),nb('13',50,122,152,33,seed=44)))
A('c78','78 le son',pose(ic('boombox',36,-52,226),nb('78',42,124,146,31,seed=52)))
A('c77','77 le poing',pose(ic('fist',78,-46,150),nb('77',42,104,150,32,seed=61)))
A('c92','92 couronne',pose(coup([(34,272),(140,262),(276,246)],16,.6,4),nb('92',40,92,150,33,seed=71))|ic('crown',84,6,120,8))
b=nb('RIEN',26,10,84,27,rot=-3,seed=81)|nb('RIEN',36,206,84,27,rot=-3,seed=83);r=nb('100',62,104,84,28,rot=-3,seed=82);A('rien100','Rien 100 Rien',b&~gros(r,9),r)
b=nb('V',6,70,150,34,rot=-4,seed=91)|nb('V',192,62,150,34,rot=-4,seed=93);r=nb('2',98,62,150,35,rot=-4,seed=92);A('v2v','V2V',b&~gros(r,10),r)
w=nb('MAGHREBI',2,134,68,29,rot=-6,esp=-6,seed=101);r=(lune(166,122,132)|etoile(206,60,40))&~gros(w,15);A('maghrebi','Maghrebi',w,r)
w=nb('3ORBI',22,66,104,29,rot=-4,esp=-4,seed=111);r=nb('SPOW',62,182,86,28,rot=-4,esp=-4,seed=112);A('orbi','3orbi Spow',w&~gros(r,9)|ic('crown',78,0,84,-6),r)
def svg(m):
    import potrace;m=cv2.resize(m.astype(np.float32),(900,900),interpolation=cv2.INTER_AREA)>.5
    f=lambda p:f'{p.x/3:.1f} {p.y/3:.1f}'
    o=''
    for c in potrace.Bitmap(~m).trace(turdsize=14,opttolerance=.5):
        o+='M'+f(c.start_point)+''.join('L'+f(s.c)+'L'+f(s.end_point) if s.is_corner else 'C'+f(s.c1)+' '+f(s.c2)+' '+f(s.end_point) for s in c)+'Z'
    return o
if len(sys.argv)<2:
    t=[]
    for k,(n,b,r) in LG.items():
        i=np.full((1200,1200,3),22,np.uint8);i[b]=245;i[r]=(36,28,224);t.append(cv2.resize(i,(400,400),interpolation=cv2.INTER_AREA))
    while len(t)%5:t.append(t[0]*0+22)
    cv2.imwrite('logos.png',np.vstack([np.hstack(t[i:i+5]) for i in range(0,len(t),5)]))
else:
    J={k:{'n':n,'c':'cite','h':1,'s':f'<path fill="var(--i)" fill-rule="evenodd" d="{svg(b)}"/>'+(f'<path fill="var(--r)" fill-rule="evenodd" d="{svg(r)}"/>' if r.any() else '')} for k,(n,b,r) in LG.items()}
    json.dump(J,open('cite.json','w'),ensure_ascii=False);print({k:len(v['s']) for k,v in J.items()})
