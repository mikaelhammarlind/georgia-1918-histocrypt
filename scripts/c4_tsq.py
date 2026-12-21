import json,collections,re
lat=json.load(open('ka_wordfreq.json'))
words=collections.Counter(re.findall('[\u10d0-\u10ff]+',open('corpus/ka_wikisource.txt').read()))
KA={'ა':'a','ბ':'b','გ':'g','დ':'d','ე':'e','ვ':'v','ზ':'z','თ':'t','ი':'i','კ':'k','ლ':'l','მ':'m','ნ':'n','ო':'o','პ':'p','ჟ':'zh','რ':'r','ს':'s','ტ':'t','უ':'u','ფ':'p','ქ':'k','ღ':'gh','ყ':'q','შ':'sh','ჩ':'ch','ც':'ts','ძ':'dz','წ':'ts','ჭ':'ch','ხ':'kh','ჯ':'j','ჰ':'h'}
for frag in ['წყენ','ჩხენკ','ხენკ','ენკელ','წყენკ']:
    m=sorted([(w,c) for w,c in words.items() if frag in w],key=lambda x:-x[1])
    print(frag,len(m),m[:10])
for frag in ['tsqen','enkeli','nkeli','keli']:
    m=sorted([(w,c) for w,c in lat.items() if frag in w],key=lambda x:-x[1])
    print(frag,len(m),m[:10])
# vilka mkhedruli-sekvenser ger 'tsq' i var translitterering?
cnt=collections.Counter()
raw=''.join(ch for ch in open('corpus/ka_wikisource.txt').read() if '\u10d0'<=ch<='\u10ff')
for i in range(len(raw)-1):
    if KA.get(raw[i],'')+KA.get(raw[i+1],'')=='tsq' or (KA.get(raw[i],'')=='ts' and KA.get(raw[i+1],'')=='q'):
        cnt[raw[i:i+2]]+=1
print('mkhedruli-par som ger tsq:',cnt.most_common())
