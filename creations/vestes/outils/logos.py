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
AX=142                                      # axe vertical commun à tous les logos
def milieu(m,o=15):
    """milieu visuel : on enlève les pointes et éclaboussures, puis moyenne boîte / masse"""
    k=cv2.resize(m.astype(np.uint8),(500,500),interpolation=cv2.INTER_AREA);q=cv2.morphologyEx(k,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(o,o)))
    q=q if q.any() else k;xs=np.where(q.any(0))[0];return ((xs[0]+xs[-1]+1)/2*.5+np.where(q)[1].mean()*.5)-60
def axe(m,o=15):
    d=int(round((AX-milieu(m,o))*4));return np.roll(m,d,1)
def cale(b,r):
    t=b|r;ys,xs=np.where(t);y0,y1=ys.min(),ys.max()+1;c=(AX+60)*4;dx=max(c-xs.min(),xs.max()+1-c);k=1160/max(y1-y0,2*dx);M=np.float32([[k,0,600-k*c],[0,k,600-k*(y0+y1)/2]])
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
def nd_net(m):
    n,l,s,_=cv2.connectedComponentsWithStats(m.astype(np.uint8));return np.isin(l,[i for i in range(1,n) if s[i,4]>900 and s[i,0]>8 and s[i,0]+s[i,2]<D-8])
LG={}
def A(k,n,b,r=None): LG[k]=(n,*cale(b,r if r is not None else Z()))
T=lambda x0,x1,y,et,sd,p=.5,b0=206,ev=17:bloc([(x0,y),(x1,y),(x1+ev,b0),(x0-ev,b0)],et,sd,p)   # tour vue d'en bas
def pile(*t):
    f=t[0]
    for u in t[1:]: f=pose(f,u,9)
    return f
def dep(k,n,f,num,g=21,sd=None,nt=30,dv=0):
    num=axe(num); f=taches(f,sd,nt) if sd else f; A(k,n,f&~gros(num,g)|num)
dep('c95','95 la tour',T(80,204,-70,13,4,.5,214,20),nb('95',62,104,172,36,seed=5),sd=2,nt=34)
dep('c94','94 les tours',pile(T(14,78,-34,10,14),T(206,270,-34,10,15),T(104,180,-88,12,16)),nb('94',14,104,172,36,seed=9),sd=3)
dep('c93','93 les blocs',pile(T(18,112,-50,11,7,.5),T(172,266,-50,11,8,.5)),nb('93',46,104,168,36,seed=12),sd=8)
dep('c91','91 la dalle',T(44,240,-62,11,81,.5,206,22),nb('91',36,104,172,37,seed=21),sd=6)
dep('c75','75 Paname',eiffel(37,-60,210,344),nb('75',50,128,150,34,seed=31),g=15)
w=barbele([(-34,226),(48,250),(142,232),(236,250),(318,226)],2,10,2.6);n=axe(nb('13',34,98,178,39,seed=44))&~gros(w,10)
f=pile(T(-18,54,-22,10,54),T(230,302,-22,10,55),T(94,190,-80,12,56))
A('c13','13 quartiers nord',taches(f,12,30)&~gros(n,21)&~gros(w,10)|w|n)
dep('c78','78 les jumelles',pile(T(34,116,-76,12,24),T(168,250,-76,12,25)),nb('78',22,104,172,36,seed=52),g=20,sd=5)
w=barbele([(-40,214),(50,240),(142,220),(234,240),(324,214)],1,10,2.6);n=axe(nb('77',10,98,176,36,seed=61))
f=pile(T(110,174,-88,12,35),T(-10,294,2,8,34,.5,206,8));A('c77','77 barbelé',taches(pose(f&~gros(n,22)|n,w,10),4,30))
dep('c92','92 les hauteurs',pile(T(-14,38,8,9,41),T(246,298,8,9,42),T(40,96,-42,11,43),T(188,244,-42,11,45),T(104,180,-98,14,44)),nb('92',26,104,170,36,seed=71),sd=9)
R=lambda t,y,h,ep,s,**k:axe(nb(t,-50 if len(t)>6 else 26,y,h,ep,seed=s,**k),9)
b=R('RIEN',8,84,28,81)|R('RIEN',200,84,28,83);r=R('100',104,84,29,82);A('rien100','Rien 100 Rien',b&~gros(r,9),r)
r=axe(nb('2',98,64,150,36,seed=92));b=np.roll(axe(nb('V',98,64,150,35,seed=91)),-96*4,1)|np.roll(axe(nb('V',98,64,150,35,seed=93)),96*4,1);A('v2v','V2V',b&~gros(r,10),r)
w=R('MAGHREBI',128,70,30,101,esp=-6);w=nd_net(w);r=(lune(142,122,128)|etoile(172,62,38))&~gros(w,15);A('maghrebi','Maghrebi',w,r)
w=R('3ORBI',62,106,30,111,esp=-4);r=R('SPOW',180,88,29,112,esp=-4);A('orbi','3orbi Spow',w&~gros(r,9),r)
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
    pass
    cv2.imwrite('logos.png',np.vstack([np.hstack(t[i:i+5]) for i in range(0,len(t),5)]))
else:
    J={k:{'n':n,'c':'cite','h':1,'s':f'<path fill="var(--i)" fill-rule="evenodd" d="{svg(b)}"/>'+(f'<path fill="var(--r)" fill-rule="evenodd" d="{svg(r)}"/>' if r.any() else '')} for k,(n,b,r) in LG.items()}
    json.dump(J,open('cite.json','w'),ensure_ascii=False);print({k:len(v['s']) for k,v in J.items()})
