# Lettres et chiffres peints : chaque trait est simulé poil par poil (aucune police)
import numpy as np,cv2
from scipy.interpolate import splprep,splev
from scipy.ndimage import gaussian_filter1d as gf, gaussian_filter as g2
S=4                                    # px par unité de dessin
# traits : (points, largeur, pointe[0..1] = longueur de la fin effilée, courbe?)
c=lambda p,w=1,q=.3,k=1:(p,w,q,k)
L={'0':(84,[c([(60,6),(28,18),(10,62),(18,108),(42,124),(68,104),(78,58),(68,18),(46,8)],1,.12)]),
'1':(50,[c([(8,38),(24,24),(40,6)],.7,.1),c([(42,4),(36,60),(26,138)],1.08,.4)]),
'2':(88,[c([(12,36),(30,12),(62,10),(72,34),(50,72),(8,118)],1,.08),c([(6,116),(44,112),(98,120)],1,.4)]),
'3':(84,[c([(12,18),(44,6),(70,18),(62,44),(34,58)],1,.1),c([(32,58),(70,64),(74,98),(46,122),(-4,126)],1.05,.4)]),
'4':(92,[c([(32,4),(20,40),(6,82)],1,.1),c([(2,82),(46,78),(110,64)],.95,.45),c([(72,2),(62,60),(46,146)],1.08,.42)]),
'5':(92,[c([(30,14),(60,12),(116,-4)],.95,.45),c([(32,12),(26,34),(20,62)],.95,.08),c([(20,60),(54,46),(80,66),(76,102),(46,124),(-6,120)],1.08,.4)]),
'7':(84,[c([(6,18),(40,14),(88,6)],1,.12),c([(82,10),(58,60),(28,144)],1.05,.42),c([(18,74),(48,68),(84,62)],.7,.4)]),
'8':(84,[c([(66,24),(44,6),(20,22),(30,50),(60,70),(66,104),(38,124),(12,102),(24,74),(56,48),(70,20)],.86,.2)]),
'9':(86,[c([(72,20),(48,6),(18,30),(12,62),(34,76),(58,56),(74,22)],1,.1),c([(76,10),(60,70),(22,150)],1.08,.45)]),
'R':(84,[c([(22,8),(18,60),(6,130)],1,.3),c([(10,18),(50,4),(74,26),(56,54),(22,66)],.92,.1),c([(26,64),(50,90),(88,130)],1,.4)]),
'I':(38,[c([(24,2),(20,60),(10,130)],1.05,.3)]),
'E':(76,[c([(20,8),(16,60),(8,118)],1,.1),c([(16,14),(44,10),(84,2)],.9,.35),c([(16,62),(40,60),(68,54)],.85,.35),c([(8,118),(40,116),(84,106)],.95,.35)]),
'N':(88,[c([(18,130),(20,70),(26,4)],.95,.15),c([(24,6),(48,64),(70,122)],1,.1),c([(68,124),(78,70),(92,-6)],.95,.35)]),
'V':(86,[c([(6,4),(20,60),(36,122)],1.05,.1),c([(34,124),(58,64),(92,-4)],1,.38)]),
'M':(108,[c([(8,132),(16,70),(24,6)],.95,.15),c([(24,6),(38,48),(54,88)],.95,.1),c([(54,88),(74,46),(94,2)],.9,.1),c([(92,4),(96,70),(100,136)],1,.35)]),
'A':(92,[c([(48,2),(28,64),(2,132)],1,.35),c([(48,2),(64,60),(86,132)],1,.3),c([(18,88),(46,82),(82,78)],.75,.3)]),
'G':(88,[c([(76,20),(48,6),(18,38),(14,88),(40,122),(70,108),(74,78)],1,.1),c([(42,74),(62,72),(94,66)],.85,.35)]),
'H':(90,[c([(20,4),(16,64),(6,132)],1,.3),c([(80,0),(76,64),(68,134)],1,.35),c([(12,72),(44,66),(82,60)],.85,.2)]),
'B':(82,[c([(22,8),(18,60),(10,122)],1,.1),c([(12,14),(50,4),(66,26),(48,52),(22,60)],.9,.1),c([(22,60),(62,64),(72,92),(48,118),(6,124)],.95,.3)]),
'S':(80,[c([(72,18),(46,4),(18,22),(28,52),(60,72),(64,102),(36,124),(-2,112)],1,.35)]),
'P':(80,[c([(22,6),(18,64),(6,140)],1,.4),c([(8,18),(50,4),(74,28),(56,62),(20,72)],.95,.2)]),
'O':(90,[c([(60,6),(28,14),(10,60),(20,106),(48,122),(76,96),(80,48),(64,14),(44,8)],1,.12)]),
'W':(124,[c([(6,4),(14,60),(28,122)],1,.1),c([(28,122),(46,80),(62,42)],.9,.1),c([(62,42),(72,80),(82,120)],.95,.1),c([(80,122),(102,60),(128,-6)],1,.38)])}
def trait(img,pts,w,q,rng,sec):
    """pose un trait : largeur w (px), fin effilée q, sécheresse sec"""
    p=np.array(pts,float);n=min(3,len(p)-1);tk,_=splprep(p.T,s=0,k=n)
    t=np.linspace(0,1,1600);x,y=splev(t,tk);x,y=np.array(x),np.array(y)
    d=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))];lon=d[-1];s=np.linspace(0,lon,int(lon*1.5));x=np.interp(s,d,x);y=np.interp(s,d,y);u=s/lon
    gx,gy=gf(np.gradient(x),10,mode='nearest'),gf(np.gradient(y),10,mode='nearest');m=np.hypot(gx,gy)+1e-9;nx,ny=-gy/m,gx/m
    ang=np.arctan2(gy,gx);cal=.86+.2*np.abs(np.sin(ang+.35))           # pinceau plat tenu de biais
    fin=np.clip((1-u)/q,0,1)**.62; deb=np.clip(u*lon/(w*.35)+.72,0,1)
    W=w*cal*deb*(.16+.84*fin)*(1+.05*gf(rng.standard_normal(len(u)),w*.5)*np.sqrt(w))
    K=int(w*1.6);v=np.linspace(-1,1,K);jeu=gf(rng.standard_normal(K),K/28);jeu/=jeu.std();j2=gf(rng.standard_normal(K),K/16);j2/=j2.std()
    a=(-.10*w+.10*w*jeu);z=lon+w*.02+w*.24*j2                           # début et fin arrachés
    tex=g2(rng.standard_normal((K,len(u))),(K/60,w*1.1));tex/=tex.std()   # traînées sèches dans le sens du geste
    seuil=2.9-sec*np.clip((u-.5)/.5,0,1)**1.4-.75*np.abs(v)[:,None]**3
    bord=g2(rng.standard_normal((2,len(u))),(0,w*.05));bord/=bord.std()
    for i in range(K):
        on=(tex[i]<seuil[i])&(s>a[i])&(s<z[i])
        if abs(v[i])>.93:on&=bord[int(v[i]>0)]>-.5+(abs(v[i])-.93)*14
        o=v[i]*W/2;X=x+nx*o;Y=y+ny*o
        img[np.clip(Y[on],0,img.shape[0]-1).astype(int),np.clip(X[on],0,img.shape[1]-1).astype(int)]=1
        for e,sg in((0,-1),(-1,1)):                                      # prolonge les poils hors du tracé
            ext=(-a[i] if sg<0 else z[i]-lon)
            if ext>0:
                r=np.arange(0,ext,.7);X=x[e]+nx[e]*o[e]+sg*r*gx[e]/m[e];Y=y[e]+ny[e]*o[e]+sg*r*gy[e]/m[e]
                img[np.clip(Y,0,img.shape[0]-1).astype(int),np.clip(X,0,img.shape[1]-1).astype(int)]=1
def lisse(a,s=2.2,t=.42): return g2(cv2.dilate(a.astype(np.float32),np.ones((3,3))),s)>t
def mot(t,x,y,h,ep=26,esp=0,pente=.12,rot=0,dim=2000,seed=1,sec=1.5,sauts=None):
    """peint t, coin haut gauche (x,y) en unités 300, hauteur h ; renvoie (masque dim x dim, largeur)"""
    rng=np.random.default_rng(seed);im=np.zeros((dim,dim),np.float32);k=h/130;f=4;cx=x;r=np.radians(rot)
    for i,ch in enumerate(t):
        if ch==' ':cx+=40*k;continue
        la,tr=L[ch];dy=(sauts[i] if sauts else 0)
        for p,w,q,_ in tr:
            P=[(cx+(a+pente*(130-b))*k-x,(b+dy)*k) for a,b in p]
            P=[((x+60+a*np.cos(r)-b*np.sin(r))*f,(y+110+a*np.sin(r)+b*np.cos(r))*f) for a,b in P]
            trait(im,P,ep*w*k*f,q,rng,sec)
        cx+=(la+ep*.55+esp)*k
    return lisse(im),cx-x
