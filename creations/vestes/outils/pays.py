# Symboles de pays au pinceau, une seule couleur : emblème + indicatif + nom. Aussi l'emblème seul pour le cœur.
import sys,json;_a=sys.argv;sys.argv=['x','n']
import lettres2
src=open('logos.py').read().split("LG={}")[0];exec(src)
from PIL import Image
C=json.load(open('cartes.json'))
def carte(k,h=205,larg=240,cx=142,cy=12):
    P=[np.array(p) for p in C[k]];t=np.vstack(P);la=np.cos(np.radians(t[:,1].mean()));t=t*[la,-1];mn,mx=t.min(0),t.max(0);e=min(h/(mx-mn)[1],larg/(mx-mn)[0])
    m=Z()
    for p in P: m|=poly((p*[la,-1]-(mn+mx)/2)*e+[cx,cy])
    return rugueux(m,7,3,3)
def et(cx,cy,r,rot=0): return etoile(cx,cy,r,rot)
def im(f,x,y,w,inv=False):
    a=cv2.imread(f,0) if not inv else (255*(cv2.imread(f).max(2)<120)).astype(np.uint8)
    ys,xs=np.where(a>128);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];k=w*4/a.shape[1];a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);m=Z();X,Y=int((x+60)*4),int((y+110)*4);m[Y:Y+a.shape[0],X:X+a.shape[1]]=a>128;return rugueux(m,5,1.6)
def croissant(cx,cy,r,ouv=48,ep=.42,seed=2):
    a=[np.radians(t) for t in range(ouv,361-ouv,12)];return coup([(cx+r*np.cos(t),cy+r*np.sin(t)) for t in a],r*ep,.35,seed,1.6)
def pentagramme(cx,cy,r):
    m=Z();P=[(cx+r*np.cos(np.radians(-90+144*i)),cy+r*np.sin(np.radians(-90+144*i))) for i in range(6)]
    for i in range(5):
        (a,b),(c_,d)=P[i],P[i+1];m|=coup([(a,b),((a+c_)/2,(b+d)/2),(c_,d)],19,.12,60+i,1.2)
    return m
def olivier():
    P=[(60,104),(100,70),(150,30),(196,-22),(222,-78)];m=coup(P,9,.3,5,.6);r=np.random.default_rng(3)
    for i,t in enumerate(np.linspace(.1,.97,6)):
        j=t*4;a=int(min(j,3.99));p=np.array(P[a])*(1-(j-a))+np.array(P[a+1])*(j-a);d=np.array(P[a+1])-np.array(P[a]);g=np.arctan2(d[1],d[0])
        for s in(-1,1):
            h=g+s*1.0;l=60;q=p+l*np.array([np.cos(h),np.sin(h)]);n=np.array([-np.sin(h),np.cos(h)])*4
            m|=coup([tuple(p+5*np.array([np.cos(h),np.sin(h)])),tuple((p+q)/2+n*s),tuple(q)],22,.6,100+2*i+(s>0),.4)
    return m
def ecu():
    f=lambda cx,cy,w,h:poly([(cx-w/2,cy-h/2),(cx+w/2,cy-h/2),(cx+w/2,cy+h*.1),(cx+w*.36,cy+h*.34),(cx,cy+h/2),(cx-w*.36,cy+h*.34),(cx-w/2,cy+h*.1)])
    m=f(142,10,184,212)&~f(142,10,160,188)
    for x,y in((142,-46),(98,2),(142,2),(186,2),(142,52)):
        q=f(x,y,34,42)
        for a,b in((-8,-10),(8,-10),(0,0),(-8,9),(8,9)): q&=~disque(x+a,y+b,3.6)
        m|=q
    return rugueux(m,6,2,4)
def lune_tn():
    d=disque(142,8,100);t=croissant(136,8,50,42,.4,7)|et(160,8,27,18);return d&~t
E_={
'dz':('213','ALGÉRIE',lambda:croissant(140,8,92,46,.4)|et(176,8,42,18)),
'ma':('212','MAROC',lambda:pentagramme(142,20,112)),
'tn':('216','TUNISIE',lune_tn),
'tr':('90','TURQUIE',lambda:croissant(112,8,92,40,.42,9)|et(218,8,40,-18)),
'al':('355','ALBANIE',lambda:im('al.png',42,-102,200,True)),
'sn':('221','SÉNÉGAL',lambda:carte('sn')&~et(146,-8,40)),
'ml':('223','MALI',lambda:carte('ml')),
'ci':('225',"CÔTE D'IVOIRE",lambda:im('i_ele3.png',36,-98,212)),
'cm':('237','CAMEROUN',lambda:carte('cm',222)&~et(140,40,26)),
'cd':('243','RD CONGO',lambda:carte('cd')&~et(140,-16,40)),
'cg':('242','CONGO',lambda:carte('cg',218)),
'gn':('224','GUINÉE',lambda:carte('gn')),
'km':('269','COMORES',lambda:croissant(132,8,92,46,.4,12)|et(178,-38,17)|et(178,-6,17)|et(178,26,17)|et(178,58,17)),
'cv':('238','CAP VERT',lambda:np.any([et(142+88*np.cos(np.radians(36*i-90)),8+88*np.sin(np.radians(36*i-90)),24,0) for i in range(10)],0)),
'ht':('509','HAÏTI',lambda:carte('ht',200,250)),
'ps':('970','PALESTINE',olivier),
'pt':('351','PORTUGAL',ecu),
'it':('39','ITALIE',lambda:carte('it',235)),
'es':('34','ESPAGNE',lambda:carte('es',205,250)),
'fr':('33','FRANCE',lambda:carte('fr',215))}
def sauve(m,f,c=(242,242,239)):
    a=cv2.resize(m.astype(np.float32),(900,900),interpolation=cv2.INTER_AREA);o=np.zeros((900,900,4),np.uint8);o[...,:3]=c;o[...,3]=a*255;Image.fromarray(o).save(f,quality=92)
SANS='tr al ht ps pt it es fr'.split()  # hors Afrique : emblème et nom, pas d'indicatif
def pays_nom(k,nom,f):
    e=f();xs=np.where(e.any(0))[0];e=np.roll(e,int((AX+60)*4-(xs[0]+xs[-1])/2),1)
    h=62 if len(nom)<8 else 54;t=mot(nom,0,0,h,28,seed=int(E_[k][0]),esp=2)[0]
    ys=np.where(t.any(1))[0];xs=np.where(t.any(0))[0];b=np.where(e.any(1))[0][-1]
    t=np.roll(np.roll(t,int((AX+60)*4-(xs[0]+xs[-1])/2),1),b+60-ys[0],0)
    z=Z();sauve(cale(e|t,z)[0],f'../n2/out/pays-{k}.webp');return k
def pays(k):
    num,nom,f=E_[k]
    if k in SANS: return pays_nom(k,nom,f)
    e=axe(f(),1) if k in('al','ma','tn','ci','pt','cv') else f()
    if k not in('al','ma','tn','ci','pt','cv'):
        xs=np.where(e.any(0))[0];e=np.roll(e,int((AX+60)*4-(xs[0]+xs[-1])/2),1)
    n=axe(nb(num,20,92,128,31,seed=300+int(num)))
    h=50 if len(nom)<9 else 44 if len(nom)<10 else 36
    t=mot(nom,0,0,h,24,seed=int(num),esp=2)[0];xs=np.where(t.any(0))[0];ys=np.where(t.any(1))[0];t=np.roll(np.roll(t,int((AX+60)*4-(xs[0]+xs[-1])/2),1),int((282+110)*4-ys[-1]),0)
    g=gros(n,17);b=(e&~g)|n;b=(b&~gros(t,10))|t
    z=Z();sauve(cale(e,z)[0],f'../n2/out/pays-{k}-coeur.webp');sauve(cale(taches(e,int(num),16)&~g&~gros(t,10)|n|t if k in() else b,z)[0],f'../n2/out/pays-{k}.webp');return k
if __name__=='__main__':
    import os;from multiprocessing import Pool;os.makedirs('out',exist_ok=True)
    L_=_a[1].split(',') if len(_a)>1 else list(E_)
    with Pool(2) as p: print(*p.map(pays,L_,1))
    o=Image.new('RGBA',(2100,1200),'#1d1d20')
    for i,k in enumerate(E_):
        if os.path.exists(f'out/pays-{k}.webp'): o.alpha_composite(Image.open(f'out/pays-{k}.webp').convert('RGBA').resize((280,280)),(i%7*300+10,i//7*400+10));o.alpha_composite(Image.open(f'out/pays-{k}-coeur.webp').convert('RGBA').resize((90,90)),(i%7*300+100,i//7*400+300))
    o.save('pays.png')
