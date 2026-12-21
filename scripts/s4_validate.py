# Validering: syntetisk enkel substitution av 155 tecken, per sprak; dessutom blandade kontroller
import random,time,sys,json
from common import *
L=155; out={}
t0=time.time()
for lang in ['fr','de','en','ru_lat','ka_lat']:
    txt=corpus(lang); rng=random.Random(10); res=[];cres=[]
    for k in range(6):
        pt=window(txt,L,rng); ct=enc_subst(pt,rng)
        sc,sol,key=run_subst(lang,ct,seed=100+k)
        res.append((round(sc,3),round(acc(sol,pt),3),pt,sol))
    for k in range(4):
        pt=window(txt,L,rng); s=list(pt); rng.shuffle(s); s=''.join(s); ct=enc_subst(s,rng)
        sc,sol,key=run_subst(lang,ct,seed=200+k)
        cres.append(round(sc,3))
    out[lang]=dict(synth=res,ctrl=cres)
    print(lang,'syntetisk: poang/traffandel', [(a,b) for a,b,_,_ in res],' blandade kontroller poang',cres)
    for a,b,pt,sol in res[:2]: print('   klar',pt,'\n   lost',sol)
print('tid %.1f s'%(time.time()-t0))
json.dump(out,open('s4_validate.json','w'),indent=1)
