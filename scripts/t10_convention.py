# Testar konventioner: for varje kandidatkonvention, konvertera segment till mchedruli (med tvetydiga k/t/p) och se om det matchar korpusord eller kandidatord
import json,collections,re,itertools
exec(open('t4_items.py').read().split("items=[]")[0])
words=collections.Counter(re.findall('[\u10d0-\u10ff]+',open('corpus/ka_wikisource.txt').read()))
extra_words={'ხელშეკრულება','ჩხენკელი','ცნობებით','შერთილი','ჩერთილი','წერილი','თვრამეტი','ივნისი'}
def variants_k(geo):
    # k/ქ, t/ტ, p/ფ tvetydighet: generera alla kombinationer for de positioner dar vi skrev k, t
    idx=[i for i,c in enumerate(geo) if c in 'კთპ']
    alt={'კ':'ქ','თ':'ტ','პ':'ფ'}
    res=[]
    for mask in itertools.product([0,1],repeat=len(idx)):
        s=list(geo)
        for i,b in zip(idx,mask):
            if b: s[i]=alt[s[i]]
        res.append(''.join(s))
    return res
segs={'kelsqekruloba':A[39:52],'sertili':'sertili','snobebit':'snobebit','tsqenkeli':'tsqenkeli','tkveni':'tkveni','sakme':'sakme','kargat':'kargat','qra':'qra','tsertili':'tsertili','ardadvat':A[52:60]}
convs={}
for s_ in ['ს','შ']:
  for ts in ['ც','წ','ჩ']:
    for q in ['ყ','ხ']:
      for h in ['ჰ','ხ']:
        convs[f's={s_} ts={ts} q={q} h={h}']={'s':s_,'ts':ts,'q':q,'h':h,'k':'კ','t':'თ'}
res=[]
for cn,opt in convs.items():
    row={'conv':cn}
    for sn,s in segs.items():
        g=conv(s,opt)
        hits=[v for v in variants_k(g) if v in words or v in extra_words]
        row[sn]=(g,hits)
    res.append(row)
# skriv bara konventioner dar minst ett segment traffar
for row in res:
    hits={sn:v[1] for sn,v in row.items() if sn!='conv' and v[1]}
    if hits: print(row['conv'],'|',hits)
print('antal konventioner',len(res))
json.dump(res,open('tr/t10_convention.json','w'),ensure_ascii=False,indent=1)
