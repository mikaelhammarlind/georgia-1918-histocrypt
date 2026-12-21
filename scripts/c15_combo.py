# Kombinationer av ez, dn, on, dg dar homofoner tillats (tva digram far samma bokstav), rangordnade efter poang och tackning
import json,itertools
from c7_fixed import G,key,cover,sc
opts={'ez':'msnta','dn':'hmrslvg','on':'qaisvt','dg':'kst'}
res=[]
for combo in itertools.product(*opts.values()):
    k=dict(key)
    for s_,c_ in zip(opts,combo): k[s_]=c_
    t=''.join(k[g] for g in G)
    hom=len(k)-len(set(k.values()))
    res.append((sc(t),cover(t),''.join(combo),hom,t))
print('antal kombinationer',len(res))
res.sort(reverse=True)
print('efter poang:')
for r in res[:10]: print('  %.3f tack %.3f %s homofonoverskott %d %s'%(r[0],r[1],r[2],r[3],r[3]))
for r in res[:10]: print('     ',r[4])
res.sort(key=lambda x:(-x[1],-x[0]))
print('efter tackning:')
for r in res[:10]:
    print('  %.3f tack %.3f %s homofonoverskott %d'%(r[0],r[1],r[2],r[3])); print('     ',r[4])
json.dump([dict(score=r[0],cover=r[1],combo=r[2],hom=r[3],pt=r[4]) for r in res],open('c15_combo.json','w'),indent=1)
