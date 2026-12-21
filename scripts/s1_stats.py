import re,json,collections,math,itertools
G=json.load(open('groups.json'))
G=[re.sub('[^a-z]','',g) for g in G]
assert all(len(g)==2 and g.isalpha() for g in G), G
open('ciphertext_groups.txt','w').write(' '.join(G)+'\n')
N=len(G); letters=''.join(G)
print('digram (grupper):',N,' bokstaver:',len(letters))
print('olika bokstaver:',len(set(letters)),''.join(sorted(set(letters))))
first=collections.Counter(g[0] for g in G); second=collections.Counter(g[1] for g in G)
print('forsta position:',dict(sorted(first.items())))
print('andra position:',dict(sorted(second.items())))
print('udda positioner i bokstavsstrommen:', ''.join(sorted(set(letters[0::2]))), ' jamna:', ''.join(sorted(set(letters[1::2]))))
dbl=[g for g in G if g[0]==g[1]]; print('digram med dubblerad bokstav:',len(dbl))
print('olika digram:',len(set(G)),'av 25 mojliga')
c=collections.Counter(G)
print('digramfrekvenser:',c.most_common())
R=sorted(first); C=sorted(second)
print('rutnat rader',R,'kolumner',C)
print('      '+'  '.join(C))
for r in R: print('   ',r,' '+'  '.join('%2d'%c.get(r+k,0) for k in C))
missing=[r+k for r in R for k in C if (r+k) not in c]; print('saknade kombinationer:',missing)
def ic(seq):
    n=len(seq); k=collections.Counter(seq); return sum(v*(v-1) for v in k.values())/(n*(n-1))
print('IC bokstaver: %.4f'%ic(letters), ' IC digram: %.4f'%ic(G), ' slump digram 1/25=%.4f'%(1/25))
# upprepningar av digramsekvenser
for L in range(2,9):
    rep=collections.Counter(tuple(G[i:i+L]) for i in range(N-L+1))
    rr=[(k,v) for k,v in rep.items() if v>1]
    rr.sort(key=lambda x:-x[1])
    print('upprepade sekvenser langd',L,':',len(rr), [' '.join(k)+' x%d'%v for k,v in rr[:6]])
# avstand mellan upprepade sekvenser
for L in (3,4,5,6):
    pos=collections.defaultdict(list)
    for i in range(N-L+1): pos[tuple(G[i:i+L])].append(i)
    ds=[]
    for k,v in pos.items():
        for a,b in itertools.combinations(v,2): ds.append(b-a)
    print('avstand upprepningar langd',L,':',sorted(ds))
# samma digram tva ganger i rad
print('digram upprepat direkt:',[(i+1,G[i]) for i in range(N-1) if G[i]==G[i+1]])
# variant utan handskrivna inskott (grupp 130 och 140)
V=G[:129]+G[130:139]+G[140:]
print('variant utan inskott:',len(V),'grupper;', ' '.join(V[126:142]))
json.dump({'G':G,'V':V},open('data.json','w'))
