# Test 2: nyckelkonsistens och fordelning av digrammen for s
import json
from collections import Counter, defaultdict
G=[g[:2] for g in json.load(open('groups.json'))]
key={'da':'l','dg':'k','di':'o','dn':'m','dz':'n','ei':'t','en':'r','ez':'s','oa':'g','on':'q','oz':'i','sa':'b','sg':'a','si':'e','sn':'s','sz':'d','tg':'u','ti':'z','tn':'v'}
C=''.join(key[g] for g in G)
m=defaultdict(Counter)
for g,l in zip(G,C): m[g][l]+=1
print('digram med mer an en bokstav:',[g for g in m if len(m[g])>1])
print('antal olika digram',len(m),'olika bokstaver',len(set(C)))
# Claudes lasning, georgiska bokstaver per position (sammansatta: ts=t+s, sq=s+q)
ka={}
def put(a,s):
    assert len(s)==len(range(a,a+len(s)))
    for i,ch in enumerate(s): ka[a+i]=ch
put(1,'ბერლინი'); put(8,'თვრამეტი'); put(16,'ივნისი'); put(22,'არავისთან'); put(31,'არავითარი')
put(40,'ხელშ'); ka[44]='(sq=შ)'; put(45,'ეკრულობა')  # sq = შ
put(53,'არდადვათ'); ka[61]='[q?]'; put(62,'წერტილი'); put(69,'თქვენი'); put(75,'არავის')
put(81,'უთხრა'); put(86,'წერტილი'); put(93,'ცნობები'); put(100,'თ'); put(101,'ავთავის'); put(108,'დროზედ')
put(114,'მოგვეცით'); put(122,'წერტილი'); put(129,'აქ'); put(131,'საქმე'); put(136,'კარგად'); put(142,'მიდის')
ka[147]='(ts=ჩ)'; put(148,'ჩ'); put(149,'ხ'); put(150,'ენკელი')
for p in range(1,156): assert p in ka,p
# stall upp: latin -> georgiska
t=defaultdict(Counter)
for p in range(1,156): t[C[p-1]][ka[p]]+=1
print('\nLatinsk bokstav -> georgisk bokstav enligt Claude:')
for l in sorted(t): print(' ',l,dict(t[l]))
print('\ns-positioner: pos, digram, georgisk bokstav, granne fore/efter')
for p in range(1,156):
    if C[p-1]=='s':
        print(f'  {p:3d} {G[p-1]} {ka[p]:5s}  {C[max(0,p-3):p-1]}[{C[p-1]}]{C[p:p+2]}')
print('\nq-positioner:')
for p in range(1,156):
    if C[p-1]=='q': print(f'  {p:3d} {G[p-1]} {ka[p]}  {C[p-3:p-1]}[{C[p-1]}]{C[p:p+2]}')
print('\nk-positioner:')
for p in range(1,156):
    if C[p-1]=='k': print(f'  {p:3d} {G[p-1]} {ka[p]}  {C[p-3:p-1]}[{C[p-1]}]{C[p:p+2]}')
print('\nt-positioner med georgisk bokstav:')
print(' ', Counter(ka[p] for p in range(1,156) if C[p-1]=='t'))
# avvikelser fran C
diff=[p for p in range(1,156)]
