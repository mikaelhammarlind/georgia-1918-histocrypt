# Segmenterar den georgiska substitutionslosningen med ordlista ur georgiska Wikisource (bade mkhedruli-ord och latinsk translitterering)
import re,collections,math,json
KA={'ა':'a','ბ':'b','გ':'g','დ':'d','ე':'e','ვ':'v','ზ':'z','თ':'t','ი':'i','კ':'k','ლ':'l','მ':'m','ნ':'n','ო':'o','პ':'p','ჟ':'zh','რ':'r','ს':'s','ტ':'t','უ':'u','ფ':'p','ქ':'k','ღ':'gh','ყ':'q','შ':'sh','ჩ':'ch','ც':'ts','ძ':'dz','წ':'ts','ჭ':'ch','ხ':'kh','ჯ':'j','ჰ':'h'}
raw=open('corpus/ka_wikisource.txt').read()
words=re.findall('[\u10d0-\u10ff]+',raw)
cnt=collections.Counter(words)
lat=collections.Counter()
for w,c in cnt.items(): lat[''.join(KA.get(ch,'') for ch in w)]+=c
print('ord i korpus',len(words),'olika',len(cnt),'olika translittererade',len(lat))
json.dump(lat,open('ka_wordfreq.json','w'))
def segment(s,lat,maxw=20):
    N=len(s); tot=sum(lat.values())
    best=[-1e18]*(N+1); back=[None]*(N+1); best[0]=0
    for i in range(N):
        if best[i]<-1e17: continue
        for L in range(1,maxw+1):
            if i+L>N: break
            w=s[i:i+L]
            if w in lat: sc=math.log(lat[w]/tot)
            elif L==1: sc=math.log(0.05/tot)
            else: continue
            if best[i]+sc>best[i+L]: best[i+L]=best[i]+sc; back[i+L]=(i,w)
    out=[];i=N
    while i>0:
        j,w=back[i]; out.append(w if w in lat else '['+w+']'); i=j
    return ' '.join(reversed(out)), best[N]
R=json.load(open('s5_real_subst.json'))
for which in ['G','V']:
    s=R[which+'_ka_lat']['sol']
    seg,sc=segment(s,lat)
    print(which, 'poang %.1f'%sc); print(seg)
# jamforelse: riktig translittererad georgisk text, segmenterad
import random
t=open('corpus/clean_ka_lat.txt').read()
# obs: clean_ka_lat ar translittererad per tecken; jamfor med ordsegmentering av en mening ar inte mojlig har utan ordgranser.
