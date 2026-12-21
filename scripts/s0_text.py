import re,json
s=open('src/ww1_georgian.html').read()
m=re.search(r'<pre class="ciphertext">(.*?)</pre>',s,re.S).group(1)
lines=m.split('\n')
for i,l in enumerate(lines): print(i, repr(l[:200]))
body=re.sub(r'<span class="msg-header">.*?</span>','',m,flags=re.S)
body=re.sub(r'<[^>]+>','',body).replace('.','')
groups=body.split()
print('groups',len(groups), 'all 2 chars', all(len(g)==2 for g in groups), [g for g in groups if len(g)!=2])
open('ciphertext_groups.txt','w').write(' '.join(groups)+'\n')
json.dump(groups,open('groups.json','w'))
for i,g in enumerate(groups,1):
    if g in('dg','sg') and i<40: pass
print(list(enumerate(groups,1)))
