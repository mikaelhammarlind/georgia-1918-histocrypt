# dn=m kraver att ez lamnar m om nyckeln ska vara injektiv. Prova alla ez och jamfor poang/tackning, och jamfor med blandade kontroller
import json,random
from c7_fixed import G,key,cover,sc,syms,m,run_fixed,seq
for ez in 'abcdefghijklmnopqrstuvwxyz':
    k=dict(key); k['dn']='m'; k['ez']=ez
    inj=len(set(k.values()))==len(k)
    t=''.join(k[g] for g in G)
    print('dn=m ez=%s injektiv=%s poang %.3f tack %.3f  %s'%(ez,inj,sc(t),cover(t),t[:20]+' ... '+t[-30:]))
