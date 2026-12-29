import glob,base64
T='/tmp/claude-0/s/318548702275/scratchpad/';D='/home/user/E-commerce/creations/vestes/';s=open(D+'src.html').read()
def ff(n,p,r=''): 
    f=glob.glob(T+p,recursive=True)[0];return f'@font-face{{font-family:{n};src:url(data:font/woff2;base64,{base64.b64encode(open(f,"rb").read()).decode()}) format("woff2"){r}}}'
F='\n'.join([ff('Dos','f/**/anton-latin-ext-400-normal.woff2',';unicode-range:U+0100-02FF,U+1E00-1EFF'),ff('Dos','f/**/anton-latin-400-normal.woff2',';unicode-range:U+0000-00FF,U+2000-206F')]+[ff(n,f'ic/_fontsource_{p}/package/files/{p}-latin-400-normal.woff2') for n,p in(('Got','pirata-one'),('Tag','permanent-marker'),('Col','graduate'),('Man','bangers'))])
hot=open(T+'v3/hot.txt').read()
for a,b in(('@FONTS@',F),('@HOT@',hot),('@AR@',open(T+'v3/ar.json').read()),('@MOTIFS@',open(T+'v3/motifs.json').read()),('@DATA@',open(T+'v3/data.json').read())):
    assert a in s,a; s=s.replace(a,b)
open(D+'personnalisateur.html','w').write(s);print(len(s))
