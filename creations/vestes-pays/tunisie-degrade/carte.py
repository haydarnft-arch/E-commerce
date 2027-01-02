"""Écusson carte de la Tunisie (Natural Earth, domaine public). python3 carte.py pays.geojson"""
import json,math,sys
from PIL import Image,ImageDraw
g=next(f for f in json.load(open(sys.argv[1]))["features"] if f["properties"]["ADM0_A3"]=="TUN")["geometry"]
pol=[p[0] for p in(g["coordinates"] if g["type"]=="MultiPolygon" else [g["coordinates"]])]
k=math.cos(math.radians(34)); pts=[(x*k,-y) for p in pol for x,y in p]
x0,y0=min(p[0] for p in pts),min(p[1] for p in pts); H=max(p[1] for p in pts)-y0; W=max(p[0] for p in pts)-x0
S=4; h=1100*S; e=h/H; R,N=(247,185,218),(20,32,79)
im=Image.new("RGB",(int(W*e)+200*S,h+200*S),N); d=ImageDraw.Draw(im)
for p in pol: d.polygon([((x*k-x0)*e+100*S,(-y-y0)*e+100*S) for x,y in p],fill=R)
q=S*.72; cx,cy=(9.3*k-x0)*e+100*S,(-35.2-y0)*e+100*S
c=lambda x,y,r,col:d.ellipse((x-r,y-r,x+r,y+r),fill=col)
c(cx,cy,150*q,N); c(cx-4*q,cy,108*q,R); c(cx+22*q,cy,86*q,N)
d.polygon([(cx+30*q+(58 if i%2==0 else 22)*q*math.cos(math.pi+i*math.pi/5),cy+(58 if i%2==0 else 22)*q*math.sin(math.pi+i*math.pi/5)) for i in range(10)],fill=R)
im.resize((im.width//S,im.height//S),Image.LANCZOS).save("carte.png")
