from pinceau import *
import json,sys
D=2000;OF=np.array([60,110])
Z=lambda:np.zeros((D,D),bool)
def ic(n,x,y,w,rot=0,flip=False):
    a=cv2.imread(f'i_{n}.png',0);a=a[:,::-1].copy() if flip else a
    ys,xs=np.where(a>128);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];k=w*4/a.shape[1]
    M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),rot,k);M[0,2]+=(x+60)*4+w*2-a.shape[1]/2;M[1,2]+=(y+110)*4+a.shape[0]*k/2-a.shape[0]/2
    return cv2.warpAffine(a,M,(D,D),flags=cv2.INTER_AREA)>128
gros=lambda m,r:cv2.dilate(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))>0
def poly(*P):
    a=np.zeros((D,D),np.uint8)
    for p in P: cv2.fillPoly(a,[np.int32((np.array(p)+OF)*4)],1)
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
            for P in([(cx-l0*.6,y+h*a0+g),(cx+l0*.6,y+h*a0+g),(cx,ym-g)],[(cx-l1*.6,y+h*a1-g),(cx+l1*.6,y+h*a1-g),(cx,ym+g)]): cv2.fillPoly(t,[np.int32((np.array(P)+OF)*4)],1)
    cv2.ellipse(t,(int((cx+60)*4),int((y+h+110)*4)),(int(w*.27*4),int(h*.17*4)),0,180,360,1,-1)
    t|=poly([(cx-lar(.66)*.0,0)]*3).astype(np.uint8)
    m&=~(t>0)
    for v,e in((.545,2.4),(.765,3)): m|=poly([(cx-lar(v)*1.22,y+h*v-e),(cx+lar(v)*1.22,y+h*v-e),(cx+lar(v)*1.22,y+h*v+e),(cx-lar(v)*1.22,y+h*v+e)])
    return rugueux(m|poly([(cx-1.3,y-14),(cx+1.3,y-14),(cx+1.6,y+30),(cx-1.6,y+30)]),6,1.4)
def coup(P,w,q=.5,seed=1,sec=2.2):
    a=np.zeros((D,D),np.float32);trait(a,[((x+60)*4,(y+110)*4) for x,y in P],w*4,q,np.random.default_rng(seed),sec);return lisse(a)
def nb(t,x,y,h,ep=30,**k): return mot(t,x,y,h,ep,**k)[0]
def lune(cx,cy,r,seed=2):
    a=[np.radians(t) for t in range(48,313,12)];m=coup([(cx+r*np.cos(t),cy+r*np.sin(t)) for t in a],r*.42,.35,seed,2)
    return m
def etoile(cx,cy,r,rot=-14): return rugueux(poly([(cx+(r if i%2==0 else r*.42)*np.cos(np.radians(rot-90+36*i)),cy+(r if i%2==0 else r*.42)*np.sin(np.radians(rot-90+36*i))) for i in range(10)]),7,2.6)
def cale(b,r):
    ys,xs=np.where(b|r);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;k=1160/max(y1-y0,x1-x0);M=np.float32([[k,0,600-k*(x0+x1)/2],[0,k,600-k*(y0+y1)/2]])
    return [cv2.warpAffine(m.astype(np.float32),M,(1200,1200),flags=cv2.INTER_LINEAR)>.5 for m in(b,r)]
def disque(x,y,r):
    a=np.zeros((D,D),np.uint8);cv2.circle(a,(int((x+60)*4),int((y+110)*4)),int(r*4),1,-1);return rugueux(a>0,7,3)
def contre(m,box,q):
    """vue d'en bas : tord le rectangle box=(x,y,w,h) vers les 4 coins q (hg,hd,bd,bg)"""
    x,y,w,h=box;a=np.float32([(x,y),(x+w,y),(x+w,y+h),(x,y+h)]);M=cv2.getPerspectiveTransform(np.float32((a+OF)*4),np.float32((np.float32(q)+OF)*4))
    return cv2.warpPerspective(m.astype(np.float32),M,(D,D),flags=cv2.INTER_AREA)>.5
def bloc(q,et=11,seed=0,p=.42): return contre(tour(100,40,110,240,p,et,seed),(100,40,110,240),q)
def griffes(m,x,y,h,n=3,ec=15,seed=0,w=5):
    g=Z()
    for i in range(n): g|=coup([(x+i*ec+h*.42,y+i*3),(x+i*ec+h*.2,y+h*.5),(x+i*ec,y+h+i*4)],w,.55,seed+i,2)
    return m&~g
def taches(b,seed,n=46):
    r=np.random.default_rng(seed);ys,xs=np.where(b);a=np.zeros((D,D),np.uint8);cx,cy=xs.mean(),ys.mean()
    for _ in range(n):
        i=r.integers(len(xs));dx,dy=xs[i]-cx,ys[i]-cy;k=1+r.random()*.32;R=r.gamma(1.5,3.2)+2
        cv2.ellipse(a,(int(cx+dx*k),int(cy+dy*k)),(int(R*(1.2+r.random())),int(R)),np.degrees(np.arctan2(dy,dx)),0,360,1,-1)
    return b|(rugueux(a>0,4,1.5,seed)&~gros(b,7))
def coulures(b,x0,x1,y0,seed,n=5):
    r=np.random.default_rng(seed);o=b.copy()
    for x in np.linspace(x0,x1,n)+r.normal(0,4,n):
        c=int((x+60)*4);col=np.where(b[int((y0+110)*4):,c])[0]
        if len(col):
            y=col[-1]+int((y0+110)*4)-10;l=int(r.uniform(40,130));w=r.uniform(3.5,6);a=np.zeros((D,D),np.uint8);cv2.line(a,(c,y),(c,y+l),1,int(w*1.6));cv2.circle(a,(c,y+l),int(w*1.35),1,-1);o|=a>0
    return o
def barbele(P,seed=0,n=9,e=2.1):
    from scipy.interpolate import splprep,splev
    tk,_=splprep(np.array(P,float).T,s=0,k=min(3,len(P)-1));u=np.linspace(0,1,700);x,y=map(np.array,splev(u,tk));a=np.zeros((D,D),np.uint8)
    for ph in(0,np.pi): cv2.polylines(a,[np.int32(np.c_[x+60,y+110+1.9*np.sin(u*n*9+ph)]*4)],False,1,int(e*4))
    for t in np.linspace(.04,.96,n):
        i=int(t*699);g=np.arctan2(y[min(i+3,699)]-y[max(i-3,0)],x[min(i+3,699)]-x[max(i-3,0)])
        for d in(.95,-.95,1.9): 
            c,s_=np.cos(g+d),np.sin(g+d);k=9.5
            cv2.fillPoly(a,[np.int32((np.array([(x[i]+k*c,y[i]+k*s_),(x[i]-1.5*s_,y[i]+1.5*c),(x[i]-k*c,y[i]-k*s_),(x[i]+1.5*s_,y[i]-1.5*c)])+OF)*4)],1)
    return a>0
LG={}
def A(k,n,b,r=None): LG[k]=(n,*cale(b,r if r is not None else Z()))
A('c95','95 la tour',pose(tour(20,-14,112,288,seed=4),nb('95',62,98,150,30,seed=5)))
f=pose(bloc([(28,-34),(92,-52),(122,206),(-10,206)],10,14)|Z(),bloc([(196,-46),(252,-30),(288,206),(176,206)],10,15),9);f=pose(f,bloc([(112,-84),(178,-84),(204,206),(86,206)],12,16),9)
n=nb('94',14,104,172,36,seed=9);f=taches(f,3);A('c94','94 les tours',f&~gros(n,21)|n)
n=nb('93',46,104,150,33,seed=12);A('c93','93 les blocs',pose(pose(tour(34,40,78,220,seed=7,et=9),tour(196,18,76,244,.55,10,8)),n))
f=pose(bloc([(150,-44),(206,-64),(232,206),(120,206)],11,84,.55),bloc([(44,-88),(136,-70),(168,206),(6,206)],13,81,.36),9)
n=nb('91',36,104,172,36,seed=21);A('c91','91 la dalle',taches(f,6,34)&~gros(n,21)|n)
A('c75','75 Paname',pose(eiffel(74,-46,210,330),nb('75',50,134,142,31,seed=31)))
f=pose(bloc([(-6,-20),(56,-40),(84,206),(-40,206)],10,54),bloc([(206,-34),(262,-14),(310,206),(190,206)],10,55),9);f=pose(f,bloc([(84,-74),(162,-74),(192,206),(56,206)],12,56),9)
n=coulures(nb('13',34,98,178,39,seed=44),70,220,170,8,5);w=barbele([(-46,222),(70,250),(190,222),(316,244)],2,10,2.6);n&=~gros(w,10);A('c13','13 quartiers nord',taches(f,12,30)&~gros(n,21)&~gros(w,10)|w|n)
f=pose(bloc([(26,-52),(100,-74),(130,206),(-16,206)],12,24,.5),bloc([(156,-74),(230,-52),(272,206),(126,206)],12,25,.5),9)
n=nb('78',22,104,172,36,seed=52);A('c78','78 les jumelles',taches(pose(f,n,20),5))
f=bloc([(-34,-6),(160,-52),(176,206),(-34,206)],8,34,.3);f=pose(f,bloc([(200,-66),(262,-46),(300,206),(186,206)],11,35),9)
n=nb('77',10,98,176,36,seed=61);A('c77','77 barbelé',taches(pose(pose(f,n,22),barbele([(-44,246),(60,212),(170,234),(310,196)],1,10,2.6),10),4,30))
f=pose(bloc([(-14,2),(38,-14),(56,206),(-44,206)],9,41),bloc([(196,-18),(250,0),(286,206),(180,206)],9,42),9);f=pose(f,bloc([(128,-54),(188,-40),(210,206),(110,206)],11,43),9);f=pose(f,bloc([(44,-96),(112,-104),(134,206),(26,206)],14,44),9)
n=nb('92',26,104,170,36,seed=71);A('c92','92 les hauteurs',taches(pose(f,n,21),9))
b=nb('RIEN',26,10,84,27,rot=-3,seed=81)|nb('RIEN',36,206,84,27,rot=-3,seed=83);r=nb('100',62,104,84,28,rot=-3,seed=82);A('rien100','Rien 100 Rien',b&~gros(r,9),r)
b=nb('V',6,70,150,34,rot=-4,seed=91)|nb('V',192,62,150,34,rot=-4,seed=93);r=nb('2',98,62,150,35,rot=-4,seed=92);A('v2v','V2V',b&~gros(r,10),r)
w=nb('MAGHREBI',2,134,68,29,rot=-6,esp=-6,seed=101);r=(lune(166,122,132)|etoile(206,60,40))&~gros(w,15);A('maghrebi','Maghrebi',w,r)
w=nb('3ORBI',22,66,104,29,rot=-4,esp=-4,seed=111);r=nb('SPOW',62,182,86,28,rot=-4,esp=-4,seed=112);A('orbi','3orbi Spow',w&~gros(r,9),r)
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
