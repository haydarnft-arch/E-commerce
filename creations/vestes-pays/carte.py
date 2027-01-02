"""Écusson carte d'un pays (Natural Earth, domaine public).
python3 carte.py pays.geojson CODE lon lat echelle clair fond cercle(0|1) sortie.png"""
import json,math,sys
from PIL import Image,ImageDraw
f,code,lon,lat,q,R,N,cer,out=sys.argv[1:]; lon,lat,q=float(lon),float(lat),float(q)
g=next(f for f in json.load(open(f))["features"] if f["properties"]["ADM0_A3"]==code)["geometry"]
pol=[p[0] for p in(g["coordinates"] if g["type"]=="MultiPolygon" else [g["coordinates"]])]
k=math.cos(math.radians(lat)); pts=[(x*k,-y) for p in pol for x,y in p]
x0,y0=min(p[0] for p in pts),min(p[1] for p in pts); H=max(p[1] for p in pts)-y0; W=max(p[0] for p in pts)-x0
S=4; e=1100*S/max(H,W); q*=S
im=Image.new("RGB",(int(W*e)+200*S,int(H*e)+200*S),N); d=ImageDraw.Draw(im)
for p in pol: d.polygon([((x*k-x0)*e+100*S,(-y-y0)*e+100*S) for x,y in p],fill=R)
cx,cy=(lon*k-x0)*e+100*S,(-lat-y0)*e+100*S
c=lambda x,y,r,col:d.ellipse((x-r,y-r,x+r,y+r),fill=col)
A,B=(N,R) if cer=="1" else (R,N)
if cer=="1": c(cx,cy,150*q,N)
c(cx-4*q,cy,108*q,B); c(cx+22*q,cy,86*q,A)
d.polygon([(cx+30*q+(58 if i%2==0 else 22)*q*math.cos(math.pi+i*math.pi/5),cy+(58 if i%2==0 else 22)*q*math.sin(math.pi+i*math.pi/5)) for i in range(10)],fill=B)
im.resize((im.width//S,im.height//S),Image.LANCZOS).save(out)
