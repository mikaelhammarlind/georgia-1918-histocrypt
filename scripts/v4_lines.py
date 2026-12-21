# Handskrivna inskott enligt not 2: "The fourth group of this line, dg, and the fourteenth, sg"
import re,json
s=open('src/ww1_georgian.html').read()
m=re.search(r'<pre class="ciphertext">(.*?)</pre>',s,re.S).group(1)
body=re.sub(r'<span class="msg-header">.*?</span>','',m,flags=re.S)
k=0
for li,l in enumerate(body.splitlines()):
    t=re.sub(r'<sup.*?</sup>','[2]',l)
    t=re.sub(r'<[^>]+>','',t).replace('.','')
    g=t.split()
    if g: print(li,k+1,k+len(g),' '.join(f'{k+i+1}:{x}' for i,x in enumerate(g)))
    k+=len(g)
print('summa',k)
