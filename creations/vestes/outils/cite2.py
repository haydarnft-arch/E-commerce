# Deuxième série cité : immeubles et mots, une couleur, aucun animal ni personnage
import sys;_a2=sys.argv;sys.argv=['x','n']
exec(open('pays.py').read().split("E_={")[0])
from PIL import Image
exec("def sauve"+open('pays.py').read().split("def sauve")[1].split("def pays")[0])
T=lambda x0,x1,y,et_,sd,p=.5,b0=206,ev=17:bloc([(x0,y),(x1,y),(x1+ev,b0),(x0-ev,b0)],et_,sd,p)
def pile(*t):
    f=t[0]
    for u in t[1:]: f=pose(f,u,9)
    return f
def R(t,y,h,ep,s,larg=350,**k):
    w=mot(t,0,0,h,ep,seed=s,dim=40,**k)[1] if 0 else sum((L[c_][0] if c_!=' ' else 40)+(ep*.55+k.get('esp',0) if c_!=' ' else 0) for c_ in t)*h/130
    f=min(1,larg/w);return axe(nb(t,142-w*f/2-6,y+h*(1-f)*.6,h*f,ep,seed=s,**k),9)
def dep(f,num,sd,g=21): num=axe(num);return taches(f,sd,30)&~gros(num,g)|num
def rect(x,y,w,h): return poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
def fen(m,x0,x1,y0,y1,n,k,r,q=.88):
    for i in range(k):
        for j in range(n):
            if r.random()<q:
                w=(x1-x0)/n;h=(y1-y0)/k;m=m&~rect(x0+w*(j+.24),y0+h*(i+.24),w*.52,h*.5)
    return m
def hlm():
    # les trois lettres sont des immeubles
    tr=lambda x,y,w,b0=206,k=None,s=0:tour(x,y,w,b0-y,.42,k or int((b0-y)/19),s,9)
    m=tr(-46,-46,40,s=1)|tr(42,-80,40,s=2)|tr(98,-24,40,s=3)|tr(198,-92,40,s=4)|tr(292,-60,40,s=5)
    m=pose(tour(-10,62,56,42,.5,2,6,3),m,4);m=pose(tour(132,168,58,38,.5,2,7,3),m,4)
    v=rugueux(poly([(236,-62),(265,4),(294,-40),(294,14),(265,66),(236,-6)]),6,2,9);m=pose(v,m,4)
    return taches(m,6,26)
def tess():
    # la cité et son reflet, le mot au milieu
    h=pile(T(-22,40,-34,9,61,.5,96,8),T(244,306,-34,9,62,.5,96,8),T(48,104,-76,10,63,.5,96,8),T(180,236,-76,10,64,.5,96,8),T(106,178,-118,11,65,.5,96,8))
    w=R('LA TESS',72,104,33,205,esp=-3);Y=int((124+110)*4);b=np.zeros_like(h);n=min(Y,D-Y);b[Y:Y+n]=h[Y-n:Y][::-1]
    # reflet découpé en lames
    for i in range(9): b&=~rect(-60,150+i*20,440,1.5+i*1.25)
    return (h|b)&~gros(w,20)|w
def tieks():
    f=pile(T(-30,50,-10,8,71,.5,150,8),T(234,314,-10,8,72,.5,150,8),T(38,98,-52,9,73,.5,150,8),T(186,246,-52,9,74,.5,150,8),T(100,184,-28,8,75,.5,150,8))
    w=R('TIEKS',70,134,36,215,esp=-2);b1=barbele([(-50,226),(40,244),(142,228),(244,244),(334,226)],3,11,2.6)
    return taches(f,15,24)&~gros(w,21)&~gros(b1,9)|w|(b1&~gros(w,9))
def miff():
    r=[(142+150*np.cos(a),56+150*np.sin(a)) for a in np.linspace(-1.35,2*np.pi-1.75,40)]
    b=barbele(r,5,17,4.4);f=pile(T(60,112,-46,8,81,.5,104,5),T(172,224,-46,8,82,.5,104,5),T(110,174,-88,11,83,.5,104,5))
    w=R('LA MIFF',66,100,33,221,360,esp=-3);return (f|b)&~gros(w,20)|w
def plaque():
    e=rugueux(rect(-40,-50,364,196),9,2.4,4);i=rect(-28,-38,340,172)&~rect(-22,-32,328,160)
    t=axe(nb('RUE DE LA',-10,-22,44,26,seed=231,esp=2),5)|axe(nb('HESS',30,30,92,33,seed=232),9)
    m=e&~rugueux(i,8,1.6)&~t
    for x,y in((-14,-24),(298,-24),(-14,120),(298,120)): m&=~disque(x,y,4.5)
    # éclats au bord
    m&=~rugueux(poly([(324,-50),(324,-14),(300,-28),(306,-36),(290,-50)]),6,4,2)&~rugueux(poly([(-40,146),(-40,116),(-26,128),(-14,146)]),6,4,3)
    return m
def pitie():
    a=R('SANS',-36,118,36,241);b=R('PITIÉ',100,132,38,242)
    return griffes(taches(a|b,9,40),196,-40,250,3,17,4,5)
def bat():
    # hall d'immeuble : porte vitrée, auvent, boîtes
    n=axe(nb('BAT',20,-86,92,31,seed=251,esp=2),9);d=rugueux(rect(-6,28,296,16)|rect(8,44,12,196)|rect(264,44,12,196),6,2,3)
    g=nb('7',90,66,160,46,seed=252);g=axe(g,9);p=rect(36,58,212,182)&~rect(44,66,196,166)
    return taches(d|rugueux(p,6,1.8)|n,11,24)&~gros(g,16)|g
def zone():
    f=T(20,264,-96,12,91,.5,206,26);w=R('ZONE',52,150,40,261);return taches(f,18,30)&~gros(w,22)|w
def trident():
    # trident peint, tracé par nous : deux croissants effilés, une lame, manche en pointe
    X=142;an=np.radians(np.linspace(0,90,24))
    ext=[(X+100*np.cos(t)**.8,-10+92*np.sin(t)) for t in an];inn=[(X+64*np.cos(t)**.8,-10+58*np.sin(t)) for t in an]
    P=[(X+112,-88),(X+128,-26),(X+100,-34)]+ext+[(X,60)]+inn[::-1]+[(X+66,-34),(X+44,-22)]
    m=poly(P)|poly([(2*X-x,y) for x,y in P])|poly([(X-11,60),(X-10,-38),(X-32,-30),(X,-102),(X+32,-30),(X+10,-38),(X+11,60)])
    m|=poly([(X-13,60),(X+13,60),(X+9,170),(X,284),(X-9,170)])|poly([(X-46,104),(X,92),(X+46,104),(X+30,120),(X,112),(X-30,120)])
    return axe(taches(rugueux(m,7,1.8,8),41,18),1)
O={
'trident':('Trident',trident),
'hlm':('HLM',hlm),'tess':('La tess',tess),'tieks':('Tieks',tieks),'miff':('La miff',miff),'hess':('Rue de la hess',plaque),'pitie':('Sans pitié',pitie),'zone':('Zone',zone),
'c69':('69',lambda:dep(pile(T(-10,50,-20,9,111),T(234,294,-20,9,112),T(60,124,-70,12,113),T(160,224,-70,12,114)),nb('69',40,104,170,36,seed=301),21)),
'c59':('59',lambda:dep(pile(T(-12,118,-6,8,121,.4),T(120,184,-92,13,122),T(190,296,-6,8,123,.6)),nb('59',40,104,170,36,seed=302),22)),
'c31':('31',lambda:dep(pile(T(-14,298,-10,9,131,.5,206,10)),nb('31',50,104,170,36,seed=303),23)),
'c38':('38',lambda:dep(pile(T(6,72,-84,12,141),T(108,176,-60,11,142),T(212,278,-84,12,143)),nb('38',40,104,170,36,seed=304),24))}
def fait(k): sauve(cale(O[k][1](),Z())[0],f'out/logo-{k}.webp');return k
if __name__=='__main__':
    import os;from multiprocessing import Pool;os.makedirs('out',exist_ok=True)
    with Pool(4) as p: print(*p.map(fait,_a2[1].split(',') if len(_a2)>1 else list(O),1))
    o=Image.new('RGBA',(1800,1350),'#1148b4')
    for i,k in enumerate(O):
        if os.path.exists(f'out/logo-{k}.webp'): o.alpha_composite(Image.open(f'out/logo-{k}.webp').convert('RGBA').resize((420,420)),(i%4*450+15,i//4*450+15))
    o.save('cite2.png')
