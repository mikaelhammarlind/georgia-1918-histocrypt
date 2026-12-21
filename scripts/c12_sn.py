# Jamfor sn=s (nuvarande) med sn=c: ord som uppstar, och hur c anvands i korpusens translitterering
import json,collections,re
lat=json.load(open('ka_wordfreq.json'))
J=json.load(open('c7_fixed.json'))
for name in ['tsqenkeli (nuvarande nyckel)','cqenkeli']:
    t=J[name]['pt']
    print('==',name)
    for i in range(0,len(t),31): print('%4d %s'%(i+1,t[i:i+31]))
    hits=sorted(set((w,t.find(w)+1) for w,c in lat.items() if c>=3 and len(w)>=5 and w in t),key=lambda x:x[1])
    print('   ordtraffar:',hits)
# c i korpus: vilka mkhedruli-tecken ger c?
KA={'ა':'a','ბ':'b','გ':'g','დ':'d','ე':'e','ვ':'v','ზ':'z','თ':'t','ი':'i','კ':'k','ლ':'l','მ':'m','ნ':'n','ო':'o','პ':'p','ჟ':'zh','რ':'r','ს':'s','ტ':'t','უ':'u','ფ':'p','ქ':'k','ღ':'gh','ყ':'q','შ':'sh','ჩ':'ch','ც':'ts','ძ':'dz','წ':'ts','ჭ':'ch','ხ':'kh','ჯ':'j','ჰ':'h'}
T=open('corpus/clean_ka_lat.txt').read()
print('andel c i korpus ka_lat: %.4f'%(T.count('c')/len(T)), 'andel x %.5f'%(T.count('x')/len(T)))
# ord med c
print('ord med c:',sorted([(w,c) for w,c in lat.items() if 'c' in w],key=lambda x:-x[1])[:8])
# mkhedruli-ord som motsvarar 'cnobebi' om c=ც? vara translitterering ger ts
words=collections.Counter(re.findall('[\u10d0-\u10ff]+',open('corpus/ka_wikisource.txt').read()))
print('ცნობებ',[ (w,c) for w,c in words.items() if 'ცნობებ' in w][:5])
print('წერილ',[ (w,c) for w,c in words.items() if 'წერილ' in w][:8])
