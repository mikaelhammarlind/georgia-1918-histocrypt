# Homofon substitution (flera digram far bli samma bokstav) med straff lambda per extra homofon; georgiska
import subprocess,json,random
from common import load_ct
seq,syms=load_ct('G')
out={}
for lam in [0.0,0.01,0.02,0.04]:
    inp=' '.join(map(str,seq))+'\n'
    r=subprocess.run(['./subst_hom','q4_ka_lat.bin',str(len(seq)),'20000','20','11',str(lam)],input=inp,capture_output=True,text=True)
    sc,rest=r.stdout.split(' ',1); pt,key=rest.split(' | key ')
    key=key.strip(); pt=pt.strip()
    print('lambda',lam,'poang(inkl straff)',sc,'homofon-overskott',len(key)-len(set(key)))
    print('  ',pt); print('  ',' '.join(f'{s}={k}' for s,k in zip(syms,key)))
    out[str(lam)]=dict(score=sc,pt=pt,key=dict(zip(syms,key)))
json.dump(out,open('s16_hom.json','w'),indent=1)
