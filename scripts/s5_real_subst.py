# Verkligt chiffer som enkel substitution av digram -> bokstav, alla sprak, bada varianterna; blandade kontroller av sjalva chiffret
import random,json
from common import *
out={}
for which in ['G','V']:
    seq,syms=load_ct(which)
    for lang in ['fr','de','en','ru_lat','ka_lat']:
        sc,sol,key=run_subst(lang,seq,iters=10000,restarts=20,seed=7)
        rng=random.Random(3); ctrl=[]
        for k in range(10):
            s=seq[:]; rng.shuffle(s)
            c,_,_=run_subst(lang,s,iters=10000,restarts=10,seed=50+k); ctrl.append(round(c,3))
        out[f'{which}_{lang}']=dict(score=sc,sol=sol,key=dict(zip(syms,key)),ctrl=ctrl)
        print(f'{which} {lang}: poang {sc:.3f}  blandade kontroller medel {sum(ctrl)/len(ctrl):.3f} max {max(ctrl):.3f}')
        print('   ',sol)
        print('    nyckel',' '.join(f'{s}={k}' for s,k in zip(syms,key)))
json.dump(out,open('s5_real_subst.json','w'),indent=1)
