# For segmenten 40-52 (kelsqekruloba), sertili, snobebit, tsqenkeli: narmaste korpusord (redigeringsavstand) under olika konventioner, inklusive k=ხ
import json,collections,re,itertools
exec(open('t4_items.py').read().split("items=[]")[0])
words=collections.Counter(re.findall('[\u10d0-\u10ff]+',open('corpus/ka_wikisource.txt').read()))
vocab=[w for w,c in words.items() if c>=1 and 4<=len(w)<=16]
def lev(a,b):
    d=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        prev=d[0]; d[0]=i
        for j,cb in enumerate(b,1):
            cur=d[j]; d[j]=min(d[j]+1,d[j-1]+1,prev+(ca!=cb)); prev=cur
    return d[-1]
def variants(geo):
    idx=[i for i,c in enumerate(geo) if c in 'კთპ']
    alt={'კ':'ქ','თ':'ტ','პ':'ფ'}
    res=[]
    for mask in itertools.product([0,1],repeat=len(idx)):
        s=list(geo)
        for i,b in zip(idx,mask):
            if b: s[i]=alt[s[i]]
        res.append(''.join(s))
        # aven k=ხ
    idx2=[i for i,c in enumerate(geo) if c=='კ']
    for mask in itertools.product([0,1],repeat=len(idx2)):
        s=list(geo)
        for i,b in zip(idx2,mask):
            if b: s[i]='ხ'
        res.append(''.join(s))
    return sorted(set(res))
segs={'kelsqekruloba':A[39:52],'sertili':'sertili','snobebit':'snobebit','tsqenkeli':'tsqenkeli','ardadvat':A[52:60],'mogvesi':'mogvesi','hogvesi':'hogvesi','hidim':'hidim','midis':'midis','qra':'qra'}
convs={'std':{'s':'ს','ts':'ც','q':'ყ','h':'ჰ','k':'კ','t':'თ'},
       's=შ':{'s':'შ','ts':'ც','q':'ყ','h':'ჰ','k':'კ','t':'თ'},
       'ts=ჩ q=ხ':{'s':'ს','ts':'ჩ','q':'ხ','h':'ჰ','k':'კ','t':'თ'},
       's=შ ts=ჩ q=ხ':{'s':'შ','ts':'ჩ','q':'ხ','h':'ჰ','k':'კ','t':'თ'},
       's=შ ts=ჩ q=ხ h=ხ':{'s':'შ','ts':'ჩ','q':'ხ','h':'ხ','k':'კ','t':'თ'}}
out={}
for sn,s in segs.items():
    print('=====',sn)
    for cn,opt in convs.items():
        g=conv(s,opt)
        best=[]
        for v in variants(g):
            for w in vocab:
                if abs(len(w)-len(v))<=2:
                    d=lev(v,w)
                    if d<=2: best.append((d,-words[w],v,w))
        best.sort()
        seen=set(); show=[]
        for d,nc,v,w in best:
            if w in seen: continue
            seen.add(w); show.append(f'{v}->{w} d{d} n{-nc}')
            if len(show)>=6: break
        print('  ',cn,'|',g,'|',' ; '.join(show))
