# Cribvarianter mot blandade kontroller: (a) blandad text utan crib, (b) blandad text med samma crib palagd pa slutet
import json,random,time
from c7_fixed import *
t0=time.time()
variants={
 'ingen crib':{},
 'tsqenkeli':{'ei':'t','sn':'s','on':'q'},
 'cqenkeli':{'sn':'c','on':'q'},
 'tsxenkeli':{'ei':'t','sn':'s','on':'x'},
 'cxenkeli':{'sn':'c','on':'x'},
 'tshenkeli':{'ei':'t','sn':'s','on':'h'},
}
res={}
real={}
for name,fx in variants.items():
    fixed={m[g]:ord(c)-97 for g,c in fx.items()}
    s,pt,k=run_fixed(seq,fixed)
    real[name]=dict(score=s,cover=cover(pt),pt=pt,key=dict(zip(syms,k)))
rng=random.Random(21)
NC=10
ctrl={name:{'nocrib':[],'crib':[]} for name in variants}
for c in range(NC):
    Gs=G[:]; rng.shuffle(Gs)
    sq=[m[g] for g in Gs]
    s,pt,k=run_fixed(sq,{},iters=8000,restarts=10,seed=300+c)
    base=(s,cover(pt))
    for name,fx in variants.items():
        ctrl[name]['nocrib'].append(base)
        if not fx:
            ctrl[name]['crib'].append(base); continue
        # palagg crib pa slutet: de sista grupperna far cribens bokstaver
        # cribens langd och innehall: bygg fran slutet
        fixed={m[g]:ord(ch)-97 for g,ch in fx.items()}
        # obs: fixed galler digram -> bokstav, sa crib-tilldelningen ar densamma oavsett position; men den maste vara konsistent med den blandade textens slut
        s2,pt2,k2=run_fixed(sq,fixed,iters=8000,restarts=10,seed=300+c)
        ctrl[name]['crib'].append((s2,cover(pt2)))
for name in variants:
    r=real[name]
    cn=ctrl[name]['nocrib']; cc=ctrl[name]['crib']
    print(f"{name}: verklig poang {r['score']:.3f} tackning {r['cover']:.3f} | blandad utan crib: poang medel {sum(x[0] for x in cn)/NC:.3f} max {max(x[0] for x in cn):.3f}, tackning medel {sum(x[1] for x in cn)/NC:.3f} max {max(x[1] for x in cn):.3f} | blandad med crib: poang medel {sum(x[0] for x in cc)/NC:.3f} max {max(x[0] for x in cc):.3f}, tackning medel {sum(x[1] for x in cc)/NC:.3f} max {max(x[1] for x in cc):.3f}")
    print('    ',r['pt'])
json.dump(dict(real=real,ctrl=ctrl),open('c11_controls.json','w'),indent=1)
print('tid %.0f s'%(time.time()-t0))
