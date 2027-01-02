"""Dessin original de la veste Tunisie, posé sur la forme de la PrintKK 9R3M5C. Sort dessin.html."""
import math
R,RD,C,K="#B80F24","#9C0A1C","#F4ECDE","#151313"
def star(cx,cy,r,n,ri,rot=-90):
    return " ".join(f"{cx+(r if i%2==0 else ri)*math.cos(math.radians(rot+i*180/n)):.1f},{cy+(r if i%2==0 else ri)*math.sin(math.radians(rot+i*180/n)):.1f}" for i in range(2*n))
def crest(x,y,s,a,b):  # écusson à nous : étoile à 8 branches, croissant, étoile, 1956
    return f'''<g transform="translate({x},{y}) scale({s})"><polygon points="{star(0,0,60,8,46)}" fill="{a}"/>
<polygon points="{star(0,0,53,8,40.5)}" fill="none" stroke="{b}" stroke-width="3"/>
<path d="M 9,-29 A 24 24 0 1 0 9,13 A 19 19 0 1 1 9,-29Z" fill="{b}"/><polygon points="{star(9,-8,12,5,4.8,0)}" fill="{b}"/>
<text y="33" font-family="A" font-size="17" letter-spacing="2" text-anchor="middle" fill="{b}">1956</text></g>'''
def band(x,y,w,h,a,b,rot=0):  # bande façon margoum (tapis tunisien)
    n=round(w/h); u=w/n; g=f'<rect width="{w}" height="{h}" fill="{a}"/><rect y="0" width="{w}" height="{h*.1}" fill="{K}"/><rect y="{h*.9}" width="{w}" height="{h*.1}" fill="{K}"/>'
    for i in range(n):
        c=(i+.5)*u
        for k,col in((.36,b),(.22,a),(.1,K)):
            g+=f'<polygon points="{c-u*k*1.3},{h/2} {c},{h/2-h*k} {c+u*k*1.3},{h/2} {c},{h/2+h*k}" fill="{col}"/>'
        g+=f'<path d="M{i*u},{h*.28} l{u*.13},{h*.22} l{-u*.13},{h*.22}z M{(i+1)*u},{h*.28} l{-u*.13},{h*.22} l{u*.13},{h*.22}z" fill="{b}"/>'
    return f'<g transform="translate({x},{y}) rotate({rot})">{g}</g>'
def t(x,y,s,txt,fill,f="A",rot=0,ls=1,anc="middle",ex=""):
    return f'<text transform="translate({x},{y}) rotate({rot})" font-family="{f}" font-size="{s}" letter-spacing="{ls}" text-anchor="{anc}" fill="{fill}" {ex}>{txt}</text>'
defs=f'''<pattern id="m" width="90" height="90" patternUnits="userSpaceOnUse"><rect width="90" height="90" fill="{R}"/>
<path d="M45 4L86 45L45 86L4 45Z M45 20L70 45L45 70L20 45Z" fill="none" stroke="{RD}" stroke-width="6"/><path d="M45 35L55 45L45 55L35 45Z" fill="{RD}"/></pattern>'''
def clip(i,d): return f'<clipPath id="{i}"><path d="{d}"/></clipPath>'
def part(i,g,d): return f'<g clip-path="url(#{i})">{g}</g><path d="{d}" fill="none" stroke="#000" stroke-opacity=".35" stroke-width="3"/>'
base='<rect x="-50" y="0" width="1300" height="1200" fill="url(#m)"/>'
# --- devant
fb="M345,160 L600,200 L855,160 L885,195 L905,560 L940,960 L925,1062 L275,1062 L262,960 L297,560 L315,195Z"
fl="M345,160 C295,190 270,240 250,310 L18,1050 L155,1110 L262,960 L297,560 L315,195Z"
fr="M855,160 C905,190 930,240 950,310 L1182,1050 L1045,1110 L940,960 L905,560 L885,195Z"
fh="M390,140 L475,90 C540,130 660,130 725,90 L812,140 C800,215 700,258 600,262 C500,258 400,215 390,140Z"
body=base+f'<path d="M250,0H950V400L600,520L250,400Z" fill="{C}"/>'
body+=band(600,520,380,46,C,R,-18.9)+f'<g transform="translate(1200,0) scale(-1,1)">{band(600,520,380,46,C,R,-18.9)}</g>'
body+=crest(742,345,1.05,R,C)+t(450,372,92,"تونس",R,"L",ls=0)
body+=t(440,715,54,"CARTHAGE",C,ls=4)+t(748,740,150,"56",C)+f'<rect x="240" y="1022" width="720" height="45" fill="{K}"/>'
def sl(side):
    a=17.3
    g=base+f'<g transform="translate({285},{190}) rotate({a})"><rect x="-140" y="-60" width="300" height="215" fill="{C}"/>'
    g+=band(-140,155,300,50,C,R)
    return g+f'<rect x="-160" y="880" width="330" height="90" fill="{K}"/></g>'
L=part("fl",sl("l")+t(218,690,62,"SFAX · SOUSSE",C,rot=-73,ls=4),fl); RR=part("fr",f'<g transform="translate(1200,0) scale(-1,1)">{sl("r")}</g>'+t(982,690,62,"BIZERTE · DJERBA",C,rot=73,ls=4),fr)
front=L+RR+part("fb",body,fb)+part("fh",f'<rect width="1200" height="400" fill="{K}"/>',fh)
front+=f'<path d="M600,160V1062" stroke="#000" stroke-width="18"/><path d="M570,175V290M632,175V290" stroke="#000" stroke-width="6"/>'
# --- dos
bb="M405,190 L320,245 L365,540 L352,900 L345,1060 C500,1100 700,1105 870,1080 L868,900 L840,560 L885,245 L800,190Z"
bl="M320,245 C280,350 200,600 160,800 L55,1090 L130,1140 L240,1000 L352,720 L365,540Z"
br="M885,245 C930,310 1010,500 1060,700 L1160,1060 L1090,1135 L985,1000 C930,850 870,700 840,560Z"
bh="M480,85 L740,85 C775,130 800,180 800,210 C790,320 720,352 600,354 C480,350 410,300 405,190Z"
bk=base+f'<path d="M250,0H950V395H250Z" fill="{C}"/>'+band(300,385,620,46,C,R)
bk+=f'<path id="arc" d="M385,600 Q602,500 820,600" fill="none"/><text font-family="A" font-size="128" letter-spacing="6" text-anchor="middle" fill="{C}"><textPath href="#arc" startOffset="50%">TUNISIE</textPath></text>'
bk+=t(604,870,290,"56",C,ls=4,ex=f'stroke="{K}" stroke-width="10" paint-order="stroke"')+t(604,975,88,"تونس",C,"L",ls=0)
bk+=f'<rect x="240" y="1035" width="720" height="80" fill="{K}"/>'
def bs():
    g=base+f'<g transform="translate(290,240) rotate(18)"><rect x="-140" y="-60" width="320" height="205" fill="{C}"/>{band(-140,145,320,50,C,R)}'
    return g+f'<rect x="-160" y="765" width="330" height="200" fill="{K}"/></g>'
back=part("bl",bs()+t(262,725,58,"BIZERTE · DJERBA",C,rot=-71,ls=4),bl)+part("br",f'<g transform="translate(1205,0) scale(-1,1)">{bs()}</g>'+t(958,715,58,"SFAX · SOUSSE",C,rot=71,ls=4),br)+part("bb",bk,bb)
back+=part("bh",f'<rect width="1200" height="400" fill="{K}"/>'+crest(602,225,1.25,R,C),bh)
cl="".join(clip(a,b) for a,b in dict(fb=fb,fl=fl,fr=fr,fh=fh,bb=bb,bl=bl,br=br,bh=bh).items())
open("dessin.html","w").write(f'''<meta charset=utf8><style>@font-face{{font-family:A;src:url(../polices/anton.ttf)}}@font-face{{font-family:L;src:url(../polices/lalezar.ttf)}}body{{margin:0;background:#fff}}</style>
<svg width="2400" height="1200" viewBox="0 0 2400 1200"><defs>{defs}{cl}</defs><g>{front}</g><g transform="translate(1200,0)">{back}</g></svg>''')
