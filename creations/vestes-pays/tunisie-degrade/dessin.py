"""Veste Tunisie dégradée, dessin original. python3 dessin.py [nuit|mer|soleil] -> dessin.html"""
import math,random,re,sys,os
COUL={"nuit":("#14204F","#2B2F77","#C56BC4","#F7B9DA","#0F1838"),"mer":("#8FD0C6","#4FA9D6","#1747D1","#FFFFFF","#10338F"),"soleil":("#F58A63","#D9567A","#6E1F80","#FFFFFF","#4A1459")}
A,M,Z,T,F=COUL[sys.argv[1] if len(sys.argv)>1 else "nuit"]
v=open("../tunisie/dessin.py").read()
P={k:re.search(rf'^{k}="(.*?)"$',v,re.M).group(1) for k in("fb","fl","fr","fh","bb","bl","br","bh")}
ns={}; exec(v[v.index("def star"):v.index("def band")],{"math":math},ns); star=ns["star"]
def crest(x,y,s,a,b):
    return f'''<g transform="translate({x},{y}) scale({s})"><polygon points="{star(0,0,60,8,46)}" fill="{a}"/><polygon points="{star(0,0,53,8,40.5)}" fill="none" stroke="{b}" stroke-width="3"/>
<path d="M 9,-29 A 24 24 0 1 0 9,13 A 19 19 0 1 1 9,-29Z" fill="{b}"/><polygon points="{star(9,-8,12,5,4.8,0)}" fill="{b}"/><text y="33" font-family="A" font-size="17" letter-spacing="2" text-anchor="middle" fill="{b}">1956</text></g>'''
# « تونس » en lettres carrées, tracé par nous sur une grille : (x,y,l,h)
NS=[(9,6,11,2),(18,1,2,7),(15,3,2,5),(12,3,2,5),(9,3,2,9),(2,10,9,2),(2,5,2,7)]
TU=[(22,6,11,2),(31,1,2,7),(22,2,6,2),(22,2,2,6),(26,2,2,10),(21,10,7,2)]
def mot(x,y,u,c,ecart=0):
    los=lambda a,b,r=1.35:f'<path d="M{a-r},{b} L{a},{b-r} L{a+r},{b} L{a},{b+r}Z"/>'
    r=lambda L:"".join(f'<rect x="{a}" y="{b}" width="{w}" height="{h}"/>' for a,b,w,h in L)
    return f'<g transform="translate({x},{y}) scale({u}) translate(-20.5,0)" fill="{c}"><g transform="translate({-ecart},0)">{r(NS)}{los(19,-1.3)}</g><g transform="translate({ecart},0)">{r(TU)}{los(30.4,-1.3)}{los(33.6,-1.3)}</g></g>'
def spir(x,y,r,s=1,w=.17,tours=1.6):
    p=[];n=46
    for i in range(n+1):
        k=i/n; a=math.pi*2*tours*k+math.pi; q=r*(1-.86*k); p.append(f"{x+s*q*math.cos(a):.1f},{y+q*math.sin(a):.1f}")
    return f'<polyline points="{" ".join(p)}" fill="none" stroke-width="{r*w:.1f}" stroke-linecap="round"/>'
def vague(x,y,k,s=1):  # rouleaux de mer
    g="".join(spir(a,b,r) for a,b,r in((0,0,70),(95,30,52),(-88,38,48),(35,88,58),(-45,100,42),(125,105,36)))
    g+='<path d="M-190,150 C-90,175 20,135 90,158 S220,150 270,120" fill="none" stroke-width="11" stroke-linecap="round"/><path d="M-120,182 C-40,200 60,168 180,180" fill="none" stroke-width="8" stroke-linecap="round"/>'
    return f'<g transform="translate({x},{y}) scale({k*s},{k})">{g}</g>'
def jasmin(x,y,r,rot=0,c="currentColor"):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({r})" fill="{c}" stroke="none">'+"".join(f'<path transform="rotate({72*i})" d="M0,-.14 C-.42,-.45 -.3,-.85 0,-1.05 C.3,-.85 .42,-.45 0,-.14Z"/>' for i in range(5))+'</g>'
def palmier(x,y,k):
    g='<path d="M-9,0 C-4,-110 4,-180 16,-262 L30,-262 C22,-180 16,-110 15,0Z"/>'
    for a,l in((-172,120),(-148,135),(-118,128),(-88,120),(-58,128),(-30,135),(-6,118)):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); ex,ey=23+l*c,-262+l*s+52
        g+=f'<path d="M23,-262 Q{23+l*.62*c-8*s:.0f},{-262+l*s-22:.0f} {ex:.0f},{ey:.0f} Q{23+l*.5*c:.0f},{-262+l*.55*s+18:.0f} 23,-262Z"/>'
    return f'<g transform="translate({x},{y}) scale({k})" fill="currentColor" stroke="none">{g}</g>'
def eljem(x,y,w,n=9):  # amphithéâtre d'El Jem
    u=w/n; g=""
    for e,(a,b) in enumerate(((0,n),(0,n),(2,n-1))):
        y0=y-(e+1)*u*1.35
        for i in range(a,b):
            X=x+i*u; g+=f'<path fill-rule="evenodd" d="M{X:.1f},{y0:.1f} h{u+.5:.1f} v{u*1.35+.5:.1f} h{-u-.5:.1f}Z M{X+u*.2:.1f},{y0+u*1.35:.1f} v{-u*.62:.1f} a{u*.3:.1f},{u*.3:.1f} 0 0 1 {u*.6:.1f},0 v{u*.62:.1f}Z"/>'
    return f'<g fill="currentColor" stroke="none">{g}</g>'
def ton(c,o,g): return f'<g color="{c}" stroke="{c}" opacity="{o}">{g}</g>'
random.seed(56)
fond='<rect x="-60" width="1320" height="1200" fill="url(#deg)"/>'
semis="".join(jasmin(random.randint(20,1180),random.randint(200,800),random.randint(13,30),random.randint(0,71)) for _ in range(34))
decor=fond+ton(Z,.34,vague(390,250,.95)+vague(800,560,.9,-1)+vague(160,520,.85)+vague(1060,420,.85,-1))+ton(T,.2,semis)
bas=lambda:ton(A,.42,eljem(330,1062,330,7)+palmier(770,1062,1.25)+palmier(870,1062,.9)+vague(175,820,.9)+vague(1030,790,.9,-1))
elast=lambda y,h:f'<rect y="{y}" width="1200" height="{h}" fill="{F}"/>'
def part(i,g): return f'<g clip-path="url(#{i})">{g}</g><path d="{P[i]}" fill="none" stroke="#000" stroke-opacity=".3" stroke-width="3"/>'
def manche(i,av): # poignet foncé
    d='rotate(17.3) translate(-160,880)' if av else 'rotate(18) translate(-160,765)'
    o='translate(285,190)' if av else 'translate(290,240)'
    c=f'<g transform="{o} {d}"><rect width="340" height="220" fill="{F}"/></g>'
    if i in("fr","br"): c=f'<g transform="translate({1200 if av else 1205},0) scale(-1,1)">{c}</g>'
    return part(i,decor+bas()+c)
capuche=f'<rect width="1200" height="420" fill="{F}"/>'+ton(M,.55,vague(420,140,.7)+vague(770,170,.7,-1))
front=manche("fl",1)+manche("fr",1)
front+=part("fb",decor+bas()+mot(600,590,13.5,T,.95)+crest(742,370,.95,T,A)+jasmin(452,370,48,0,T)+elast(1022,60))+part("fh",capuche)
front+='<path d="M600,160V1062" stroke="#000" stroke-width="18"/><path d="M570,175V290M632,175V290" stroke="#000" stroke-width="6"/>'
back=manche("bl",0)+manche("br",0)
back+=part("bb",decor+bas()+mot(631,505,12.8,T)+f'<text x="615" y="765" font-family="A" font-size="74" letter-spacing="26" text-anchor="middle" fill="{T}">TUNISIE</text>'+elast(1035,90))
back+=part("bh",capuche+crest(602,225,1.2,T,F))
cl="".join(f'<clipPath id="{k}"><path d="{d}"/></clipPath>' for k,d in P.items())
open("dessin.html","w").write(f'''<meta charset=utf8><style>@font-face{{font-family:A;src:url(../polices/anton.ttf)}}body{{margin:0;background:#fff}}</style><svg width="2400" height="1200" viewBox="0 0 2400 1200"><defs>
<linearGradient id="deg" gradientUnits="userSpaceOnUse" x1="520" y1="150" x2="680" y2="1080"><stop offset=".12" stop-color="{A}"/><stop offset=".5" stop-color="{M}"/><stop offset=".82" stop-color="{Z}"/></linearGradient>{cl}</defs><g>{front}</g><g transform="translate(1200,0)">{back}</g></svg>''')
