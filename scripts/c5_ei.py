# Hur sakert ar ei=t? Alla positioner for ei med sammanhang, och poang/tackning om ei byts
import json,numpy as np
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
for i,g in enumerate(G):
    if g=='ei': print(i+1, sol[max(0,i-3):i]+'['+sol[i]+']'+sol[i+1:i+4])
print('ei antal',G.count('ei'))
for ch in 'abcdefghijklmnopqrstuvwxyz':
    k=dict(key); k['ei']=ch; t=''.join(k[g] for g in G)
    print(ch,'%.3f'%sc(t),'tack %.3f'%cover(t), t[-12:], end=' | ')
print()
