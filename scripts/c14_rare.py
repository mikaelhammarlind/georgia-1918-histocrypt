# Sallsynta digram ez, dn, on, dg: basta bokstav givet ovriga nyckeln (poang och ordtackning), samt sammanhang
import json,numpy as np
from c7_fixed import G,key,cover,sc,syms
lat=json.load(open('ka_wordfreq.json'))
sol=''.join(key[g] for g in G)
for sym in ['ez','dn','on','dg']:
    pos=[i+1 for i,g in enumerate(G) if g==sym]
    print(sym,'nu',key[sym],'positioner',pos)
    rows=[]
    for ch in 'abcdefghijklmnopqrstuvwxyz':
        k=dict(key); k[sym]=ch; t=''.join(k[g] for g in G)
        rows.append((sc(t),cover(t),ch))
    rs=sorted(rows,reverse=True)
    print('   efter poang:', ' '.join('%s %.3f/%.3f'%(c,s,cv) for s,cv,c in rs[:5]))
    rc=sorted(rows,key=lambda x:-x[1])
    print('   efter tackning:', ' '.join('%s %.3f/%.3f'%(c,s,cv) for s,cv,c in rc[:5]))
# kombinationer av ez, dn, on, dg over de basta kandidaterna
import itertools
opts={'ez':'msn','dn':'hmrs','on':'qis','dg':'ks'}
res=[]
for combo in itertools.product(*opts.values()):
    k=dict(key)
    for s_,c_ in zip(opts,combo): k[s_]=c_
    if len(set(k.values()))<len(k): continue
    t=''.join(k[g] for g in G)
    res.append((sc(t),cover(t),''.join(combo),t))
res.sort(reverse=True)
print('kombinationer ez/dn/on/dg (injektiva):')
for r in res[:12]: print('  %.3f tack %.3f %s %s'%(r[0],r[1],r[2],r[3]))
res.sort(key=lambda x:-x[1])
print('sorterat efter tackning:')
for r in res[:8]: print('  %.3f tack %.3f %s %s'%(r[0],r[1],r[2],r[3]))
json.dump([dict(score=r[0],cover=r[1],combo=r[2],pt=r[3]) for r in res],open('c14_rare.json','w'),indent=1)
