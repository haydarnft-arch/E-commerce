import uharfbuzz as hb,glob,json
from fontTools.ttLib import TTFont
f=[x for x in glob.glob('f/fontsource-lalezar-6.0.1/**/*arabic*.woff2',recursive=True)][0]
t=TTFont(f);t.flavor=None;t.save('v3/l.ttf')
face=hb.Face(hb.Blob.from_file_path('v3/l.ttf'));font=hb.Font(face);o={}
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
gs=t.getGlyphSet();up=face.upem
for w in['الجزائر','المغرب','فلسطين','تونس']:
    b=hb.Buffer();b.add_str(w);b.guess_segment_properties();hb.shape(font,b)
    p=SVGPathPen(gs,ntos=lambda v:str(round(v)));x=0
    for i,q in zip(b.glyph_infos,b.glyph_positions):
        gs[t.getGlyphName(i.codepoint)].draw(TransformPen(p,(1000/up,0,0,-1000/up,(x+q.x_offset)*1000/up,-q.y_offset*1000/up)));x+=q.x_advance
    o[w]=[round(x*1000/up),p.getCommands()]
json.dump(o,open('v3/ar.json','w'),ensure_ascii=False);print({k:(v[0],len(v[1])) for k,v in o.items()})
