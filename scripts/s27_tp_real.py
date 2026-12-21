# Kolumntransposition av digramenheter: kontrollera att identiteten ingar, kor sedan verkliga chiffret for bredd 2-9 (uttommande t.o.m. 8)
import subprocess,itertools,json,time
from common import *
seq,syms=load_ct('G')
def uncol(ct,w,perm):
    n=len(ct); rows=(n+w-1)//w; full=n%w
    ln=[(rows if (full==0 or c<full) else rows-1) for c in range(w)]
    start={}; pos=0
    for k in perm: start[k]=pos; pos+=ln[k]
    return [ct[start[c]+i//w] for i,c in enumerate(range(n)) for c in [i%w]]
for w in (4,6):
    print('identitet w',w,'aterstaller:', uncol(seq,w,tuple(range(w)))==seq)
# poang for identiteten med python-substitution
print('identitet ka_lat', run_subst('ka_lat',seq,iters=10000,restarts=10,seed=7)[0])
t0=time.time()
r=subprocess.run(['./tp','q4_ka_lat.bin','9','6000','4','5'],input=' '.join(map(str,seq))+'\n',capture_output=True,text=True)
print(r.stdout)
print('tid %.0f s'%(time.time()-t0))
open('s27_tp_real.txt','w').write(r.stdout)
