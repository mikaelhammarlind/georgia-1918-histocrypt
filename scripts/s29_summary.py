# Sammanstallning av nyckeltal for rapporten
import json,collections,re
D=json.load(open('data.json'));G=D['G'];V=D['V']
lines=open('ciphertext_groups.txt').read().split()
print('grupper',len(G),'variant utan inskott',len(V))
# rad 12 i pre (sista chifferraden)
import html
s=open('src/ww1_georgian.html').read()
pre=re.search(r'<pre class="ciphertext">(.*?)</pre>',s,re.S).group(1)
L=[re.sub('<[^>]+>','',l) for l in pre.split('\n')]
for i,l in enumerate(L): print(i,l)
line=L[12].replace('.','').split()
print('rad 12:',line,'antal',len(line),'grupp 4 =',line[3],'grupp 14 =',line[13])
# positioner
print('dg vid 130 ar grupp nr', 130, G[129], '; sg vid 140:', G[139])
# upprepningar: positioner
for pat in ['sn si en ei oz da oz','sg en sg tn oz']:
    p=pat.split(); print(pat,[i+1 for i in range(len(G)-len(p)+1) if G[i:i+len(p)]==p])
R=json.load(open('s5_real_subst.json'))
for k,v in R.items(): print(k, round(v['score'],3), 'ctrl medel %.3f max %.3f'%(sum(v['ctrl'])/len(v['ctrl']),max(v['ctrl'])))
