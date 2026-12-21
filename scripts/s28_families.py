# Familjediagnos: simulerar Playfair, tva-kvadrat, fyra-kvadrat och bifid pa georgisk text (155 bokstaver -> chiffer)
# och mater hur ofta den observerade egenskapen 'position 1 i {d,e,o,s,t}, position 2 i {a,g,i,n,z}' kan uppsta,
# samt andelar dubblerade digram. Jamfor med chiffret.
import random,json,collections
from common import corpus
A25='abcdefghiklmnopqrstuvwxyz'  # j=i
def prep(t):
    t=t.replace('j','i')
    return ''.join(c for c in t if c in A25)
def square(rng):
    s=list(A25); rng.shuffle(s); return s
def pos(sq,c): i=sq.index(c); return divmod(i,5)
def playfair(pt,sq):
    out=[];i=0
    while i<len(pt):
        a=pt[i]; b=pt[i+1] if i+1<len(pt) else 'x'
        if a==b: b='x'; i+=1
        else: i+=2
        ra,ca=pos(sq,a); rb,cb=pos(sq,b)
        if ra==rb: out+= [sq[ra*5+(ca+1)%5], sq[rb*5+(cb+1)%5]]
        elif ca==cb: out+= [sq[((ra+1)%5)*5+ca], sq[((rb+1)%5)*5+cb]]
        else: out+= [sq[ra*5+cb], sq[rb*5+ca]]
    return ''.join(out)
def twosquare(pt,s1,s2):
    out=[];i=0
    while i<len(pt):
        a=pt[i]; b=pt[i+1] if i+1<len(pt) else 'x'
        if a==b: b='x'; i+=1
        else: i+=2
        ra,ca=pos(s1,a); rb,cb=pos(s2,b)
        if ra==rb: out+=[a,b]
        else: out+=[s1[ra*5+cb], s2[rb*5+ca]]
    return ''.join(out)
def foursquare(pt,p1,c1,c2,p2):
    out=[];i=0
    while i<len(pt):
        a=pt[i]; b=pt[i+1] if i+1<len(pt) else 'x'
        if a==b: b='x'; i+=1
        else: i+=2
        ra,ca=pos(p1,a); rb,cb=pos(p2,b)
        out+=[c1[ra*5+cb], c2[rb*5+ca]]
    return ''.join(out)
def bifid(pt,sq,period):
    co=[]
    for c in pt: r,k=pos(sq,c); co+= [r,k]
    res=[]
    for b in range(0,len(pt),period):
        blk=pt[b:b+period]; L=len(blk)
        rs=[pos(sq,c)[0] for c in blk]; cs=[pos(sq,c)[1] for c in blk]
        st=rs+cs
        for i in range(L): res.append(sq[st[2*i]*5+st[2*i+1]])
    return ''.join(res)
def props(ct):
    pairs=[ct[i:i+2] for i in range(0,len(ct)-1,2)]
    dbl=sum(1 for p in pairs if p[0]==p[1])
    ok=sum(1 for p in pairs if p[0] in 'deost' and p[1] in 'aginz')
    # basta uppdelning: finns tva disjunkta 5-mangder? vi mater bara den observerade uppdelningen
    return len(pairs),dbl,ok
rng=random.Random(8)
txt=prep(corpus('ka_lat'))
res={}
for fam in ['playfair','twosquare','foursquare','bifid5','bifid7','bifid155']:
    stats=[]
    for k in range(300):
        i=rng.randrange(len(txt)-200); pt=txt[i:i+155]
        if fam=='playfair': ct=playfair(pt,square(rng))
        elif fam=='twosquare': ct=twosquare(pt,square(rng),square(rng))
        elif fam=='foursquare': ct=foursquare(pt,A25,square(rng),square(rng),A25)
        else:
            per={'bifid5':5,'bifid7':7,'bifid155':155}[fam]; ct=bifid(pt,square(rng),per)
        stats.append(props(ct))
    n=len(stats)
    res[fam]=dict(pairs_mean=sum(s[0] for s in stats)/n, doubled_mean=sum(s[s_i] for s in stats for s_i in [1])/n,
                  frac_pairs_doubled=sum(s[1] for s in stats)/sum(s[0] for s in stats),
                  observed_split_pairs_mean=sum(s[2] for s in stats)/n,
                  frac_pairs_in_split=sum(s[2] for s in stats)/sum(s[0] for s in stats),
                  max_split_pairs=max(s[2] for s in stats),
                  runs_all_pairs_in_split=sum(1 for s in stats if s[2]==s[0]))
    print(fam, {k:(round(v,4) if isinstance(v,float) else v) for k,v in res[fam].items()})
G=json.load(open('data.json'))['G']
print('chiffret:',props(''.join(G)))
json.dump(res,open('s28_families.json','w'),indent=1)
