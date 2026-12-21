# Undersok den upprepade strangen sertili: positioner, sammanhang, och om ngon nyckelandring ger ett ord
import json,numpy as np,collections,re
D=json.load(open('data.json'));G=D['G']
R=json.load(open('s5_real_subst.json'));key=dict(R['G_ka_lat']['key']);sol=R['G_ka_lat']['sol']
lat=json.load(open('ka_wordfreq.json'))
p=list('sn si en ei oz da oz'.split())
pos=[i for i in range(len(G)-6) if G[i:i+7]==p]
for i in pos:
    print('pos',i+1,'grupper fore:', ' '.join(G[max(0,i-3):i]),' efter:', ' '.join(G[i+7:i+11]))
    print('    ', sol[max(0,i-4):i]+'['+sol[i:i+7]+']'+sol[i+7:i+11])
# vilka grupper star fore/efter
print('fore:',[G[i-1] for i in pos],'efter:',[G[i+7] if i+7<len(G) else None for i in pos])
# alla byten av en av de ingaende symbolerna sn, si, en, ei, oz, da
Q=np.fromfile('q4_ka_lat.bin',dtype=np.float32)
def sc(t):
    x=np.array([ord(c)-97 for c in t]); idx=x[:-3]*17576+x[1:-2]*676+x[2:-1]*26+x[3:]
    return float(Q[idx].mean())
def hits(t):
    return sorted(set(w for w,c in lat.items() if c>=2 and len(w)>=5 and w in t))
base=sc(sol)
print('bas %.3f'%base)
for sym in ['sn','si','en','ei','oz','da']:
    row=[]
    for ch in 'abcdefghijklmnopqrstuvwxyz':
        k=dict(key); k[sym]=ch; t=''.join(k[g] for g in G)
        row.append((round(sc(t),3),ch,t[pos[0]:pos[0]+7]))
    row.sort(reverse=True)
    print(sym,'nu',key[sym],'|', ' '.join('%s %.3f %s'%(c,s,w) for s,c,w in row[:5]))
# ord i ordlistan som liknar sertili/certili (en bokstav skillnad)
def lev(a,b):
    if abs(len(a)-len(b))>1: return 9
    d=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        prev=d[0]; d[0]=i
        for j,cb in enumerate(b,1):
            cur=d[j]; d[j]=min(d[j]+1,d[j-1]+1,prev+(ca!=cb)); prev=cur
    return d[-1]
for target in ['sertili','certili','tserili','serili']:
    m=sorted([(w,c) for w,c in lat.items() if lev(target,w)<=1 and c>=1],key=lambda x:-x[1])
    print(target,'inom avstand 1:',m[:12])
