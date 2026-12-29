# Fabrique motifs.json : icônes libres (game-icons CC BY 3.0, Fluent MIT) + compositions, cadre 300 x 300
import json,glob,re,os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
B=os.path.dirname(os.path.abspath(__file__))+'/'
G=json.load(open(B+'_iconify-json_game-icons/package/icons.json'))['icons'];F=json.load(open(B+'_iconify-json_fluent-emoji-high-contrast/package/icons.json'))['icons']
AN=[TTFont(sorted(glob.glob(B+f'../f/fontsource-anton-6.0.1/**/anton-{x}-400-normal.woff2',recursive=True))[0]) for x in('latin','latin-ext')]
def ic(n,x=0,y=0,w=300,c='var(--i)',st=0):
    S,v=(F,32) if n[0]=='~' else (G,512); b=S[n.lstrip('~')]['body'].replace('currentColor',c); k=w/v
    o=f'<g transform="translate({x} {y}) scale({k:.4f})"'
    if st: o+=f' stroke="var(--t)" stroke-width="{st/k:.1f}" stroke-linejoin="round" paint-order="stroke"'
    return o+f'>{b}</g>'
def mot(t,y,w=290,hmax=64,c='var(--i)'):
    x=0;gl=[]
    for ch in t:
        f=next(f for f in AN if ord(ch) in f.getBestCmap());g=f.getBestCmap()[ord(ch)];gl.append((f,g,x,f['head'].unitsPerEm));x+=f['hmtx'][g][0]/f['head'].unitsPerEm
    s=min(w/x,hmax/.86);p=[]
    for f,g,gx,u in gl:
        gs=f.getGlyphSet();q=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'));gs[g].draw(TransformPen(q,(s/u,0,0,-s/u,150-x*s/2+gx*s,y)));p.append(q.getCommands())
    return f'<path fill="{c}" d="{"".join(p)}"/>'
def star(x,y,r,c='var(--i)'):
    import math
    return f'<polygon fill="{c}" points="'+' '.join(f'{x+(r if i%2==0 else r*.382)*math.cos(math.radians(-90+36*i)):.1f},{y+(r if i%2==0 else r*.382)*math.sin(math.radians(-90+36*i)):.1f}' for i in range(10))+'"/>'
def croissant(cx,cy,r,c='var(--i)'): 
    return f'<path fill="{c}" d="M{cx+r*.62:.1f} {cy-r*.785:.1f}A{r} {r} 0 1 0 {cx+r*.62:.1f} {cy+r*.785:.1f}A{r*.8:.1f} {r*.8:.1f} 0 1 1 {cx+r*.62:.1f} {cy-r*.785:.1f}Z"/>'
def aigle2(x,y,w):   # deux têtes tournées vers l'extérieur sur un corps d'aigle
    t='<path fill="var(--t)" d="M106 62H194V124L176 130H124L106 124Z"/>'
    tete=ic('eagle-head',146,26,80,st=11); cou='<path fill="var(--i)" d="M150 122L112 84 118 140 128 160H172L182 140 188 84Z"/>'
    return f'<g transform="translate({x} {y}) scale({w/300})">{ic("eagle-emblem")}{t}<g transform="translate(300) scale(-1 1)">{tete}</g>{tete}{cou}</g>'
JP={ord(c):0 for c in ''}
def kanji(t):
    fs=getattr(kanji,'fs',None) or [TTFont(p) for p in sorted(glob.glob(B+'_fontsource_dela-gothic-one/package/files/*400-normal.woff2'))]; kanji.fs=fs
    n=len(t);z=300/n if n>1 else 290;o=''
    for i,ch in enumerate(t):
        f=next(f for f in fs if ord(ch) in f.getBestCmap());g=f.getBestCmap()[ord(ch)];u=f['head'].unitsPerEm;gs=f.getGlyphSet();q=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}')
        gs[g].draw(TransformPen(q,(z/u,0,0,-z/u,(300-n*z)/2+i*z,z*.88)));o+=q.getCommands()
    return f'<path fill="var(--i)" d="{o}"/>',min(1,1/n)
M={}
def A(k,n,cat,s,h=1): M[k]={'n':n,'c':cat,'s':s,'h':h}
for cat,l in {
'jungle':'tiger-head:Tigre gorilla:Gorille monkey:Singe cobra:Cobra snake:Serpent wolf-head:Loup lion:Lion saber-toothed-cat-head:Fauve bear-head:Ours jungle:Jungle palm-tree:Palmier monstera-leaf:Feuille tribal-mask:Masque totem-mask:Totem scorpion:Scorpion eagle-head:Aigle shark-jaws:Requin',
'manga':'oni:Oni mighty-force:Aura fire-silhouette:Aura_feu fire-punch:Poing_de_feu pirate-flag:Pavillon shinto-shrine:Torii shuriken:Shuriken ninja-heroic-stance:Shinobi ~ogre:Yōkai samurai-helmet:Samouraï katana:Katana ninja-head:Ninja sea-dragon:Dragon double-dragon:Dragons ~phoenix-bird:Phénix ~cherry-blossom:Sakura lotus:Lotus running-ninja:Course third-eye:3e_œil yin-yang:Yin-yang',
'rue':'scooter:Scooter ~motorcycle:Moto full-motorcycle-helmet:Pilote robber-mask:Masqué money-stack:Billets ~crown:Couronne cut-diamond:Diamant card-ace-spades:As lightning-trio:Éclairs ~teddy-bear:Nounours ~alien-monster:Pixel ghost:Fantôme',
'dark':'~heart-on-fire:Cœur_feu pierced-heart:Flèche broken-heart:Brisé chained-heart:Enchaîné bleeding-heart:Épines dagger-rose:Rose_dague rose:Rose barbed-wire:Barbelé burning-skull:Crâne_feu crowned-skull:Crâne_roi thunder-skull:Foudre angel-wings:Ange winged-emblem:Ailes ~butterfly:Papillon evil-bat:Démon hanging-spider:Araignée raven:Corbeau celebration-fire:Flammes star-formation:Étoiles moon:Lune',
'sport':'soccer-ball:Ballon soccer-kick:Frappe boxing-glove:Boxe kimono:Combat basketball-ball:Basket',
}.items():
    for q in l.split():
        a,b=q.split(':'); 
        if a.lstrip('~') not in (F if a[0]=='~' else G): print('absent',a);continue
        A('g_'+a.lstrip('~').replace('-','_'),b.replace('_',' '),cat,ic(a))
feu=lambda x,y,w,r:f'<g transform="rotate({r} {x+w/2} {y+w/2})">{ic("monstera-leaf",x,y,w)}</g>'
A('roi','Roi jungle','jungle',feu(-6,60,150,-70)+feu(156,60,150,20)+feu(4,150,130,-110)+feu(166,150,130,70)+ic('tiger-head',45,72,210,st=16)+ic('~crown',98,-4,104,st=8))
A('albanie','Albanie','pays',aigle2(25,-18,250)+mot('SHQIPËRIA',294,290,54))
A('albanie2','Aigle double','pays',aigle2(0,-14,300))
A('turquie','Turquie','pays',croissant(122,108,100)+star(214,108,44)+mot('TÜRKİYE',292,280,56))
A('senegal','Sénégal','pays',ic('lion',45,0,215)+star(34,34,28)+mot('SÉNÉGAL',292,280,56))
A('cameroun','Cameroun','pays',ic('lion',45,0,215)+mot('CAMEROUN',292,280,56))
A('civ',"Côte d'Ivoire",'pays',ic('elephant',35,-4,225)+mot("CÔTE D'IVOIRE",292,290,54))
A('comores','Comores','pays',croissant(135,108,98)+''.join(star(172,y,17) for y in(48,88,128,168))+mot('COMORES',292,280,56))
A('portugal','Portugal','pays',ic('rooster',42,0,216)+mot('PORTUGAL',292,280,56))
for t,n in(('龍','Ryū dragon'),('鬼','Oni démon'),('炎','Flamme'),('侍','Samouraï'),('海賊','Pirate'),('最強','Le + fort')):
    p,h=kanji(t);A('k_'+str(ord(t[0])),n,'manga',p,h)
kat=lambda r:f'<g transform="rotate({r} 150 150)">{ic("katana",0,0,300)}</g>'
A('equipage','Équipage','manga',ic('katana',0,10,290)+f'<g transform="translate(300) scale(-1 1)">{ic("katana",0,10,290)}</g>'+ic('pirate-skull',58,40,184,st=16))
A('capitaine','Capitaine','manga',ic('skull-crossed-bones',0,40,260).replace('translate(0 40)','translate(20 40)')+ic('~crown',95,-8,110,st=9))
M={**{k:M[k] for k in('roi','equipage','capitaine')},**M}
json.dump(M,open(B+'../v3/motifs.json','w'),ensure_ascii=False,separators=(',',':'));print(len(M),os.path.getsize(B+'../v3/motifs.json'))
h=''.join(f'<div><svg viewBox="0 0 300 300">{v["s"]}</svg>{v["n"]}</div>' for k,v in M.items() if v['c']=='pays' or k in('roi','equipage','capitaine') or k[:2]=='k_')
open(B+'c.html','w').write(f'<style>body{{--i:#fff;--t:#b8141f;margin:0;background:#b8141f;color:#fff;display:grid;grid-template-columns:repeat(7,1fr)}}svg{{width:210px;margin:12px}}</style>{h}')
