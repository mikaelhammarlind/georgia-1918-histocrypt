# Alternativa lasningar: (1) alla icke-injektiva byten av en symbol; (2) sammanslagning av positioner over digramgransen
import json,numpy as np,collections
from common import *
D=json.load(open('data.json'));G=D['G']
R=json.load(open('s5_real_subst.json'));key=dict(R['G_ka_lat']['key']);sol=R['G_ka_lat']['sol']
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
print('bas %.3f tackning %.3f'%(sc(sol),cover(sol)))
res=[]
syms=sorted(set(G))
for sym in syms:
    for ch in 'abcdefghijklmnopqrstuvwxyz':
        if ch==key[sym]: continue
        k=dict(key); k[sym]=ch
        t=''.join(k[g] for g in G)
        res.append((sc(t),cover(t),sym,key[sym],ch,t))
res.sort(key=lambda x:-x[0])
print('basta ensymbolbyten efter poang:')
for r in res[:10]: print('  %.3f tack %.3f %s: %s->%s  %s'%(r[0],r[1],r[2],r[3],r[4],r[5]))
res.sort(key=lambda x:-x[1])
print('basta ensymbolbyten efter ordtackning:')
for r in res[:10]: print('  %.3f tack %.3f %s: %s->%s  %s'%(r[0],r[1],r[2],r[3],r[4],r[5]))
# (2) strom av bokstaver, para ihop med forskjutning 1
S=''.join(G)
alt=[S[i:i+2] for i in range(1,len(S)-1,2)]
print('forskjuten parning, antal par',len(alt),'olika',len(set(alt)),'exempel',alt[:10])
# varje bokstav som forsta i gruppen?
print('forskjutna par: forsta bokstav mangd',''.join(sorted(set(p[0] for p in alt))),' andra',''.join(sorted(set(p[1] for p in alt))))
