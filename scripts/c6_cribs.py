# Enumerera stavningar av Chkhenkeli ur komponenter och prova alla slutpositioner; kontrollera intern konsistens (samma digram = samma bokstav, injektivitet)
import json,itertools
D=json.load(open('data.json'));G=D['G'];N=len(G)
R=json.load(open('s5_real_subst.json'));key=R['G_ka_lat']['key']
ch=['ch','tch','tsch','c','tsh','ts','tsch']
kh=['kh','x','h','q']
forms=sorted(set(a+b+'enkeli' for a in ch for b in kh))
print('stavningar:',forms)
out=[]
for f in forms:
  for pre in ['', 'akaki']:
    crib=pre+f; L=len(crib)
    for end in range(max(L,N-4),N+1):
        start=end-L+1
        a={}; rev={}; bad=[]
        for j,c in enumerate(crib):
            g=G[start-1+j]
            if g in a and a[g]!=c: bad.append(('digram',g,a[g],c))
            if c in rev and rev[c]!=g: bad.append(('bokstav',c,rev[c],g))
            a[g]=c; rev[c]=g
        if bad: 
            out.append(dict(crib=crib,start=start,end=end,ok=False,bad=bad)); continue
        diff={g:(key[g],c) for g,c in a.items() if key[g]!=c}
        # krock: bokstaven anvands av ett annat digram som inte ingar i criben
        clash={g:c for g,c in a.items() if any(key[h]==c and h!=g and h not in a for h in key)}
        out.append(dict(crib=crib,start=start,end=end,ok=True,diff=diff,clash=clash,ndiff=len(diff)))
ok=[o for o in out if o['ok']]
print('provade',len(out),'konsistenta',len(ok))
for o in sorted(ok,key=lambda o:(o['ndiff'],o['crib'])):
    print('OK',o['crib'],'pos',o['start'],'-',o['end'],'skillnader mot nyckel',o['ndiff'],o['diff'],'krock',o['clash'])
print('--- exempel pa inkonsekventa med akaki:')
for o in out:
    if not o['ok'] and o['crib'].startswith('akaki') and o['end']==N:
        print(o['crib'],o['start'],o['bad'])
json.dump(out,open('c6_cribs.json','w'),indent=1)
