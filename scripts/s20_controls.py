# Kontroller: samma substitutionsattack pa (a) blandade digramsekvenser och (b) slumpade digram ur samma fordelning; rakna traffar av kanda georgiska ord
import json,random,collections
from common import *
D=json.load(open('data.json'));G=D['G']
syms=sorted(set(G)); m={s:i for i,s in enumerate(syms)}
lat=json.load(open('ka_wordfreq.json'))
words=[w for w,c in lat.items() if c>=3 and len(w)>=5]
R=json.load(open('s5_real_subst.json')); real=R['G_ka_lat']['sol']
def hits(s):
    return sorted(set(w for w in words if w in s))
def cover(s):
    cov=[False]*len(s)
    for w in words:
        st=0
        while True:
            j=s.find(w,st)
            if j<0: break
            for k in range(j,j+len(w)): cov[k]=True
            st=j+1
    return sum(cov)/len(s)
print('verklig: poang %.3f tackning %.3f ord %s'%(R['G_ka_lat']['score'],cover(real),' '.join(hits(real))))
rng=random.Random(5)
for kind in ('blandad','slump'):
    rows=[]
    for k in range(12):
        if kind=='blandad':
            s=G[:]; rng.shuffle(s)
        else:
            s=rng.choices(G,k=len(G))
        seq=[m[g] for g in s]
        best=None
        for lang in ['ka_lat','fr','de','ru_lat','en']:
            sc,sol,key=run_subst(lang,seq,iters=10000,restarts=10,seed=70+k)
            rows.append((lang,round(sc,3),round(cover(sol),3) if lang=='ka_lat' else None,' '.join(hits(sol)) if lang=='ka_lat' else sol[:60]))
    print('==',kind)
    for r in rows: print('  ',r)
    ka=[r for r in rows if r[0]=='ka_lat']
    print('  ka_lat poang medel %.3f max %.3f; tackning medel %.3f max %.3f'%(sum(r[1] for r in ka)/len(ka),max(r[1] for r in ka),sum(r[2] for r in ka)/len(ka),max(r[2] for r in ka)))
