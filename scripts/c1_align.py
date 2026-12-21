# Crib-inpassning: vilka stavningar av Chkhenkeli (med/utan akaki) kan ligga i slutet utan konflikt med den nuvarande nyckeln?
import json
D=json.load(open('data.json'));G=D['G']
R=json.load(open('s5_real_subst.json'));key=R['G_ka_lat']['key'];sol=R['G_ka_lat']['sol']
N=len(G)
print('sista 20 grupper:', ' '.join(G[-20:]))
print('sista 20 i losningen:', sol[-20:])
forms=['chkhenkeli','chxenkeli','tchkhenkeli','cxenkeli','chhenkeli','tschhenkeli','tschchenkeli','cchenkeli','cheneli','tshhenkeli','tchkhenkheli']
cribs=[]
for f in forms:
    cribs.append(f)
    for pre in ['akaki','akakis','akakim']:
        cribs.append(pre+f)
res=[]
for crib in cribs:
    L=len(crib)
    for end in range(N-3,N+1):  # crib slutar vid position end (1-baserat), tillat att crib inte nar slutet
        start=end-L+1
        if start<1: continue
        assign={}; ok=True; conflicts=[]
        for j,ch in enumerate(crib):
            g=G[start-1+j]
            if g in assign and assign[g]!=ch: ok=False; conflicts.append((g,assign[g],ch))
            assign[g]=ch
        if not ok: continue
        # jamfor med nuvarande nyckel
        diff=[(g,key[g],ch) for g,ch in assign.items() if key[g]!=ch]
        same=len(assign)-len(diff)
        # injektivitet mot ovriga nyckel
        clash=[(g,ch) for g,ch in assign.items() if any(key[h]==ch and h!=g and h not in assign for h in key)]
        res.append((len(diff),crib,start,end,same,diff,clash))
res.sort(key=lambda x:(x[0],-len(x[1])))
print('antal konfliktfria inpassningar (internt konsekventa):',len(res))
for r in res[:40]:
    print('diff mot nyckel',r[0],'crib',r[1],'pos',r[2],'-',r[3],'lika',r[4],'skillnader',r[5],'krock med andra digram',r[6])
json.dump([dict(diff=r[0],crib=r[1],start=r[2],end=r[3],same=r[4],diffs=r[5],clash=r[6]) for r in res],open('c1_align.json','w'),indent=1)
