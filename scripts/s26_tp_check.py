# Kontroll av tp.c: syntetisk substitution + kolumntransposition av digram (bredd 5 och 7), georgisk text 155 enheter
import random,subprocess,json
from common import *
rng=random.Random(4)
txt=corpus('ka_lat')
def col_enc(seq,w,perm):
    rows=[seq[i:i+w] for i in range(0,len(seq),w)]
    out=[]
    for k in perm:
        for r in rows:
            if k<len(r): out.append(r[k])
    return out
for w in (5,7):
    pt=window(txt,155,rng); ct=enc_subst(pt,rng)
    perm=list(range(w)); rng.shuffle(perm)
    tr=col_enc(ct,w,perm)
    inp=' '.join(map(str,tr))+'\n'
    r=subprocess.run(['./tp','q4_ka_lat.bin',str(w),'3000','3','9'],input=inp,capture_output=True,text=True)
    lines=[l for l in r.stdout.splitlines() if l.startswith('w %d '%w)]
    print('bredd',w,'perm',perm); print(lines[0][:200] if lines else r.stdout[:300])
    # traffandel
    if lines:
        sol=lines[0].split(' | ')[1]
        print('  traffandel mot klartext %.3f'%acc(sol,pt), 'klartext', pt[:80])
