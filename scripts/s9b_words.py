import json,re,collections
lat=json.load(open('ka_wordfreq.json'))
KA={'ა':'a','ბ':'b','გ':'g','დ':'d','ე':'e','ვ':'v','ზ':'z','თ':'t','ი':'i','კ':'k','ლ':'l','მ':'m','ნ':'n','ო':'o','პ':'p','ჟ':'zh','რ':'r','ს':'s','ტ':'t','უ':'u','ფ':'p','ქ':'k','ღ':'gh','ყ':'q','შ':'sh','ჩ':'ch','ც':'ts','ძ':'dz','წ':'ts','ჭ':'ch','ხ':'kh','ჯ':'j','ჰ':'h'}
rev=collections.defaultdict(list)
for w in set(re.findall('[\u10d0-\u10ff]+',open('corpus/ka_wikisource.txt').read())):
    rev[''.join(KA.get(ch,'') for ch in w)].append(w)
R=json.load(open('s5_real_subst.json'))
s=R['G_ka_lat']['sol']
N=len(s)
for L in range(4,16):
    hits=[]
    for i in range(N-L+1):
        w=s[i:i+L]
        if lat.get(w,0)>=2: hits.append('%d:%s(%s,%d)'%(i+1,w,'/'.join(rev[w][:2]),lat[w]))
    print(L, ' '.join(hits))
