import json
import glob,base64
T='/tmp/claude-0/s/318548702275/scratchpad/';D='/home/user/E-commerce/creations/vestes/';s=open(D+'src.html').read()
def ff(n,p,r=''): 
    f=glob.glob(T+p,recursive=True)[0];return f'@font-face{{font-family:{n};src:url(data:font/woff2;base64,{base64.b64encode(open(f,"rb").read()).decode()}) format("woff2"){r}}}'
F='\n'.join([ff('Dos','f/**/anton-latin-400-normal.woff2')]+[ff('Flo',f'ic/_fontsource_bebas-neue/package/files/bebas-neue-{x}-400-normal.woff2',u) for x,u in(('latin-ext',';unicode-range:U+0100-02FF,U+1E00-1EFF'),('latin',';unicode-range:U+0000-00FF,U+2000-206F'))])
hot=open(T+'v3/hot.txt').read()
for a,b in(('@FONTS@',F),('@HOT@',hot),('@AR@',open(T+'v3/ar.json').read()),('@MOTIFS@',json.dumps({**json.load(open(T+'br/cite.json')),**json.load(open(T+'v3/motifs.json'))},ensure_ascii=False,separators=(',',':'))),('@DATA@',open(T+'v3/data.json').read())):
    assert a in s,a; s=s.replace(a,b)
open(D+'personnalisateur.html','w').write(s);print(len(s))
