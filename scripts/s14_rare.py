# Kannedom om sallsynta symboler: positioner, och hur poangen andras om en sallsynt symbol byts mot en annan bokstav
import json,numpy as np,collections
from common import *
D=json.load(open('data.json'));G=D['G']
R=json.load(open('s5_real_subst.json'));key=R['G_ka_lat']['key'];sol=R['G_ka_lat']['sol']
for sym in ['ez','dn','oa','tg','ti','dz','sz','on','sa','di']:
    pos=[i+1 for i,g in enumerate(G) if g==sym]
    ctx=[]
    for p in pos:
        a=max(0,p-5); b=min(len(G),p+4)
        ctx.append('%d:%s[%s]%s'%(p,sol[a:p-1],sol[p-1],sol[p:b]))
    print(sym,key[sym],len(pos),' '.join(ctx))
