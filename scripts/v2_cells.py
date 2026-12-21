# Test 1: ligger de misstankta positionernas digram en ruta fran den forvantade bokstavens digram?
import json, itertools
G=[g[:2] for g in json.load(open('groups.json'))]
key={'da':'l','dg':'k','di':'o','dn':'m','dz':'n','ei':'t','en':'r','ez':'s','oa':'g','on':'q','oz':'i','sa':'b','sg':'a','si':'e','sn':'s','sz':'d','tg':'u','ti':'z','tn':'v'}
rows='deost'; cols='aginz'
inv={}
for d,l in key.items(): inv.setdefault(l,[]).append(d)
unused=[r+c for r in rows for c in cols if r+c not in key]
print('oanvanda digram:',unused)
def dman(a,b): return abs(rows.index(a[0])-rows.index(b[0]))+abs(cols.index(a[1])-cols.index(b[1]))
def dcheb(a,b): return max(abs(rows.index(a[0])-rows.index(b[0])),abs(cols.index(a[1])-cols.index(b[1])))
used=sorted(key)
# morse
M={'a':'.-','b':'-...','c':'-.-.','d':'-..','e':'.','f':'..-.','g':'--.','h':'....','i':'..','k':'-.-','l':'.-..','m':'--','n':'-.','o':'---','p':'.--.','q':'--.-','r':'.-.','s':'...','t':'-','u':'..-','v':'...-','z':'--..'}
def lev(a,b):
    D=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        P=D[:]; D[0]=i
        for j,y in enumerate(b,1): D[j]=min(P[j]+1,D[j-1]+1,P[j-1]+(x!=y))
    return D[-1]
def morse_dist(a,b): return lev(' '.join(M[x] for x in a), ' '.join(M[x] for x in b))
letters=sorted(inv)
def dist_letter(dig,l,f):
    return min(f(dig,d) for d in inv[l])
sus=[(44,'q i kelsqe',None),(61,'q efter dadvat',None),(74,'sista i i tkveni',None),(81,'i i itqra',['u']),(141,'t i kargat',['d'])]
for p,desc,exp in sus:
    g=G[p-1]; L=key[g]
    print(f"\npos {p} {desc}: digram {g} = {L}")
    near1=[l for l in letters if l!=L and dist_letter(g,l,dman)==1]
    nearD=[l for l in letters if l!=L and dist_letter(g,l,dcheb)==1]
    nearM=[(l,dist_letter(g,l,morse_dist)) for l in letters if l!=L and dist_letter(g,l,morse_dist)<=2]
    print('  bokstaver vars digram ligger 1 steg bort (ortogonalt):',near1)
    print('  ... (aven diagonalt):',nearD)
    print('  ... morseavstand <=2 pa digramniva:',nearM)
    if exp:
        for e in exp:
            print(f'  forvantad {e} {inv[e]}: ortogonalt avstand {dist_letter(g,e,dman)}, med diagonal {dist_letter(g,e,dcheb)}, morse {dist_letter(g,e,morse_dist)}, hamming i digram {sum(x!=y for x,y in zip(g,inv[e][0]))}')
# baslinje: slumpmassigt fel bokstav
tot=0; c1=0; cD=0; cM=0; cH=0
pairs=[]
for L in letters:
    for e in letters:
        if e==L: continue
        for g in inv[L]:
            tot+=1
            c1+= dist_letter(g,e,dman)==1
            cD+= dist_letter(g,e,dcheb)==1
            cM+= dist_letter(g,e,morse_dist)<=2
            cH+= min(sum(x!=y for x,y in zip(g,d)) for d in inv[e])==1
print(f"\nbaslinje over alla (observerad bokstav, fel bokstav, digram)-tripplar: {tot}")
print(f"  ortogonalt 1 steg: {c1} ({c1/tot:.3f}); med diagonal: {cD} ({cD/tot:.3f}); morse <=2: {cM} ({cM/tot:.3f}); en bokstav i digrammet skiljer: {cH} ({cH/tot:.3f})")
# viktad efter bokstavsfrekvens i klartexten
from collections import Counter
C=''.join(key[g] for g in G); fr=Counter(C)
tot=w1=wD=wM=0
for L in letters:
    for e in letters:
        if e==L: continue
        for g in inv[L]:
            w=fr[L]; tot+=w; w1+=w*(dist_letter(g,e,dman)==1); wD+=w*(dist_letter(g,e,dcheb)==1); wM+=w*(dist_letter(g,e,morse_dist)<=2)
print(f"  frekvensviktat: ortogonalt {w1/tot:.3f}, med diagonal {wD/tot:.3f}, morse<=2 {wM/tot:.3f}")
