# Ordlistematchning med hogst ett fel (utbyte/insattning/strykning) for att se mojliga fellasningar
import json,collections,re
lat=json.load(open('ka_wordfreq.json'))
R=json.load(open('s5_real_subst.json')); s=R['G_ka_lat']['sol']
voc=[w for w,c in lat.items() if c>=3 and 5<=len(w)<=14]
def lev1(a,b):
    # sant om redigeringsavstand <=1
    if a==b: return True
    la,lb=len(a),len(b)
    if abs(la-lb)>1: return False
    i=j=err=0
    while i<la and j<lb:
        if a[i]==b[j]: i+=1;j+=1;continue
        err+=1
        if err>1: return False
        if la==lb: i+=1;j+=1
        elif la>lb: i+=1
        else: j+=1
    if i<la or j<lb: err+=1
    return err<=1
N=len(s)
byLen=collections.defaultdict(list)
for w in voc: byLen[len(w)].append(w)
for i in range(N):
    for L in range(6,14):
        if i+L>N: break
        frag=s[i:i+L]
        hits=[]
        for LL in (L-1,L,L+1):
            for w in byLen.get(LL,()):
                if lev1(frag,w): hits.append(w)
        if hits and not (frag in lat):
            print('%3d %s : %s'%(i+1,frag,' '.join(sorted(hits,key=lambda w:-lat[w])[:6])))
        elif hits:
            print('%3d %s = %s'%(i+1,frag,' '.join(sorted(hits,key=lambda w:-lat[w])[:6])))
