# Kontroll: hur ofta ar ett 7-teckensfonster i den olosta texten ett anagram av ett ordlisteord utan att sjalvt vara ett ord?
# Jamfor med fonster i riktig translittererad georgisk text.
import json,collections,random
lat=json.load(open('ka_wordfreq.json'))
R=json.load(open('s5_real_subst.json'));sol=R['G_ka_lat']['sol']
by=collections.defaultdict(list)
for w,c in lat.items():
    if c>=2: by[''.join(sorted(w))].append(w)
def stats(t,L=7):
    tot=0; ana=0; exact=0; ex=[]
    for i in range(len(t)-L+1):
        w=t[i:i+L]; tot+=1
        if w in lat and lat[w]>=2: exact+=1
        elif ''.join(sorted(w)) in by: ana+=1; ex.append(w)
    return tot,exact,ana,ex
tot,exact,ana,ex=stats(sol)
print('losningen: fonster',tot,'exakta ord',exact,'anagram men inte ord',ana, sorted(set(ex)))
rng=random.Random(3)
t=open('corpus/clean_ka_lat.txt').read()
res=[]
for k in range(300):
    i=rng.randrange(len(t)-155); res.append(stats(t[i:i+155]))
print('riktig georgiska, 300 fonster: exakta ord medel %.2f, anagram-icke-ord medel %.2f'%(sum(r[1] for r in res)/len(res), sum(r[2] for r in res)/len(res)))
# andel fonster i riktig text dar ett anagram-icke-ord finns
print('andel riktiga fonster med minst ett anagram-icke-ord: %.3f'%(sum(1 for r in res if r[2]>0)/len(res)))
