import re
D='/home/user/E-commerce/creations/vestes/';o=open(D+'personnalisateur.html').read();s=open(D+'src.html').read()
font=re.search(r'font-family:Dos;src:url\(data:font/woff2;base64,([^)]*)\)',o)[1]
hot=re.search(r'\}</script>\n(.*)\n</body></html>',o,re.S);
for a,b in(('@ANTON@',font),('@HOT@',hot[1] if hot else ''),('@AR@',open('v3/ar.json').read()),('@DATA@',open('v3/data.json').read())): s=s.replace(a,b)
open(D+'personnalisateur.html','w').write(s);print(len(s), len(hot[1]) if hot else 0)
