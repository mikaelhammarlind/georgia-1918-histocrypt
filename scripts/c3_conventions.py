# Translittereringskonventioner: hur skrivs ჩ, ხ, ქ, ყ, წ, ც, შ i latinsk skrift? Rakna bokstavssekvenser i korpus och jamfor med losningens slut
import json,collections,re
lat=json.load(open('ka_wordfreq.json'))
R=json.load(open('s5_real_subst.json'));sol=R['G_ka_lat']['sol']
# korpusens konvention (S1): ჩ=ch, ხ=kh, ქ=k, ყ=q, წ=ts, ც=ts, შ=sh
for frag in ['chk','chkh','kh','tch','tsch','cx','chx','tsq','sq','qk','qen','kenk','khel','khel','chxenk','chkhenk']:
    m=sorted([(w,c) for w,c in lat.items() if frag in w],key=lambda x:-x[1])
    print(frag,len(m),m[:6])
# mkhedruli: ord som innehaller ჩხ
raw=open('corpus/ka_wikisource.txt').read()
words=collections.Counter(re.findall('[\u10d0-\u10ff]+',raw))
for frag in ['ჩხ','ჩხე','ხელ','თქვ','სიტყვ','წერ','ცნობ']:
    m=sorted([(w,c) for w,c in words.items() if frag in w],key=lambda x:-x[1])
    print(frag,len(m),m[:8])
print('losningens bokstaver:', ''.join(sorted(set(sol))))
