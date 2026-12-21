# Svansen grupp for grupp, och vilka upprepade digram som hindrar 'akaki' fore namnet
import json
D=json.load(open('data.json'));G=D['G']
R=json.load(open('s5_real_subst.json'));key=R['G_ka_lat']['key'];sol=R['G_ka_lat']['sol']
for i in range(130,155): print(i+1,G[i],sol[i])
print()
for crib in ['akakichkhenkeli','akakichxenkeli','akakitsqenkeli','chkhenkeli','tsqenkeli','akaki']:
    L=len(crib); start=155-L+1
    seg=G[start-1:]
    print(crib,'start',start,'grupper',' '.join(seg))
    pairs={}
    bad=[]
    for g,ch in zip(seg,crib):
        if g in pairs and pairs[g]!=ch: bad.append((g,pairs[g],ch))
        pairs[g]=ch
    print('   interna konflikter:',bad)
# var forekommer oz, ez, dn, sz
for s in ['oz','ez','dn','sz','on','dg']:
    print(s,[i+1 for i,g in enumerate(G) if g==s])
