# Varianter: samma attack pa varianten utan de tva handskrivna inskotten ar redan gjord (V).
# Har: ar de inskjutna grupperna (130 dg, 140 sg) troliga? Jamfor poang for G och for varianter dar en grupp stryks.
import json,numpy as np
from common import *
D=json.load(open('data.json'));G=D['G']
R=json.load(open('s5_real_subst.json'))
for name,seq in [('G',G),('V',D['V'])]:
    syms=sorted(set(seq)); m={s:i for i,s in enumerate(syms)}
    sc,sol,key=run_subst('ka_lat',[m[g] for g in seq],iters=10000,restarts=20,seed=7)
    print(name,len(seq),'%.3f'%sc,sol)
# stryk en grupp i taget i omradet 125-145 och los
for j in range(126,144):
    seq=G[:j]+G[j+1:]
    syms=sorted(set(seq)); m={s:i for i,s in enumerate(syms)}
    sc,sol,key=run_subst('ka_lat',[m[g] for g in seq],iters=8000,restarts=12,seed=7)
    print('stryk grupp',j+1,G[j],'%.3f'%sc, sol[115:])
