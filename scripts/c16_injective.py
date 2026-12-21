# Global sokning: alla injektiva nycklar i narheten av den basta (byt 1-3 symboler), rangordnade efter poang och tackning.
import json,itertools
from c7_fixed import G,key,cover,sc,syms
letters='abcdefghijklmnopqrstuvwxyz'
res=[]
base=dict(key)
# byt upp till 2 symboler fritt, men behall injektivitet
for k in (1,2):
  for ss in itertools.combinations(syms,k):
    for chs in itertools.product(letters,repeat=k):
        kk=dict(base)
        for s_,c_ in zip(ss,chs): kk[s_]=c_
        if len(set(kk.values()))<len(kk): continue
        t=''.join(kk[g] for g in G)
        res.append((sc(t),cover(t),tuple((s_,kk[s_]) for s_ in ss if kk[s_]!=base[s_]),t))
print('antal',len(res))
res.sort(reverse=True)
print('efter poang:')
seen=set()
for r in res[:12]:
    print('  %.3f tack %.3f %s'%(r[0],r[1],r[2])); print('     ',r[3])
res.sort(key=lambda x:(-x[1],-x[0]))
print('efter tackning:')
for r in res[:12]:
    print('  %.3f tack %.3f %s'%(r[0],r[1],r[2])); print('     ',r[3])
json.dump([dict(score=r[0],cover=r[1],changes=r[2],pt=r[3]) for r in res[:200]],open('c16_injective.json','w'),indent=1)
