# Fast crib: bygg en solver som laser vissa digram till bokstaver och optimerar resten (injektivt).
import json,subprocess,random,collections,numpy as np
D=json.load(open('data.json'));G=D['G']
syms=sorted(set(G)); m={s:i for i,s in enumerate(syms)}
R=json.load(open('s5_real_subst.json'));key=R['G_ka_lat']['key']
lat=json.load(open('ka_wordfreq.json'))
words=[w for w,c in lat.items() if c>=3 and len(w)>=5]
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
Q=np.fromfile('q4_ka_lat.bin',dtype=np.float32)
def sc(t):
    x=np.array([ord(c)-97 for c in t]); idx=x[:-3]*17576+x[1:-2]*676+x[2:-1]*26+x[3:]
    return float(Q[idx].mean())
def run_fixed(seq,fixed,iters=10000,restarts=20,seed=7,lang='ka_lat'):
    inp=' '.join(map(str,seq))+'\n'+' '.join(str(fixed.get(s,-1)) for s in range(max(seq)+1))+'\n'
    r=subprocess.run(['./subst_fixed',f'q4_{lang}.bin',str(len(seq)),str(iters),str(restarts),str(seed)],input=inp,capture_output=True,text=True)
    a,rest=r.stdout.split(' ',1); pt,k=rest.split(' | key ')
    return float(a),pt.strip(),k.strip()
seq=[m[g] for g in G]
# kontroll: utan lasningar ska samma resultat fas
sc0,pt0,k0=run_fixed(seq,{})
print('utan lasning:',sc0,pt0)
# cribvarianter: (namn, {digram: bokstav})
variants={
 'tsqenkeli (nuvarande nyckel)':{'ei':'t','sn':'s','on':'q'},
 'cqenkeli':{'sn':'c','on':'q'},
 'tsxenkeli':{'ei':'t','sn':'s','on':'x'},
 'cxenkeli':{'sn':'c','on':'x'},
 'tshenkeli':{'ei':'t','sn':'s','on':'h'},
}
out={}
for name,fx in variants.items():
    fixed={m[g]:ord(c)-97 for g,c in fx.items()}
    s,pt,k=run_fixed(seq,fixed)
    out[name]=dict(score=s,pt=pt,key=dict(zip(syms,k)),fixed=fx,cover=cover(pt))
    print(f'{name}: poang {s:.3f} tackning {cover(pt):.3f}')
    print('   ',pt)
    print('   ',' '.join(f'{a}={b}' for a,b in zip(syms,k)))
json.dump(out,open('c7_fixed.json','w'),indent=1)
