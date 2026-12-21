# Segmenterar de tva lasningarna med ordlista ur mchedruli-korpusen, under alternativa konventioner.
# Konvention = vilka latinska tecken/sekvenser som far motsvara vilka georgiska bokstaver.
import json,collections,re,math
J=json.load(open('t1_convert.json'))
A=J['A']['latin']; C=J['C']['latin']
words=collections.Counter(re.findall('[\u10d0-\u10ff]+',open('corpus/ka_wikisource.txt').read()))
BASE={'a':'ა','b':'ბ','g':'გ','d':'დ','e':'ე','v':'ვ','z':'ზ','i':'ი','l':'ლ','m':'მ','n':'ნ','o':'ო','r':'რ','u':'უ','zh':'ჟ','gh':'ღ','dz':'ძ','j':'ჯ'}
CONV={
 'std':   {'t':'თტ','k':'კქ','p':'პფ','s':'ს','sh':'შ','ts':'ცწ','ch':'ჩჭ','q':'ყ','kh':'ხ','h':'ჰ'},
 's=sh':  {'t':'თტ','k':'კქ','p':'პფ','s':'სშ','sh':'შ','ts':'ცწ','ch':'ჩჭ','q':'ყ','kh':'ხ','h':'ჰ'},
 's=sh,q=kh': {'t':'თტ','k':'კქ','p':'პფ','s':'სშ','sh':'შ','ts':'ცწ','ch':'ჩჭ','q':'ყხ','kh':'ხ','h':'ჰ'},
 's=sh,ts=ch': {'t':'თტ','k':'კქ','p':'პფ','s':'სშ','sh':'შ','ts':'ცწჩ','ch':'ჩჭ','q':'ყ','kh':'ხ','h':'ჰ'},
 's=sh,ts=ch,q=kh': {'t':'თტ','k':'კქ','p':'პფ','s':'სშ','sh':'შ','ts':'ცწჩ','ch':'ჩჭ','q':'ყხ','kh':'ხ','h':'ჰ'},
 'alla breda': {'t':'თტ','k':'კქ','p':'პფ','s':'სშ','sh':'შ','ts':'ცწჩ','ch':'ჩჭ','q':'ყხ','kh':'ხ','h':'ჰღ'},
}
def lat_options(conv):
    m=dict(BASE); m.update(CONV[conv]); return m
def tokenize_latin(s,m):
    # dela upp latintexten i enheter (digrafer om de finns i m)
    units=[];i=0
    digs=[d for d in m if len(d)==2]
    while i<len(s):
        for d in digs:
            if s.startswith(d,i): units.append(d); i+=2; break
        else: units.append(s[i]); i+=1
    return units
def word_to_units_match(w,units,m):
    pass
# bygg for varje konvention: for varje korpusord, mojliga latinska stavningar (omvand)
def latin_spellings(w,m):
    opts=[]
    for ch in w:
        c=[lat for lat,gs in m.items() if ch in gs]
        if not c: return []
        opts.append(c)
    res=['']
    for c in opts:
        res=[r+x for r in res for x in c]
        if len(res)>64: return res[:64]
    return res
MINC=2
for conv in CONV:
    m=lat_options(conv)
    idx=collections.defaultdict(list)
    for w,c in words.items():
        if c<MINC: continue
        for sp in latin_spellings(w,m):
            idx[sp].append((w,c))
    print('=== konvention',conv,'latinska ordformer',len(idx))
    for name,t in (('A',A),('C',C)):
        # DP: maximera summa log(freq) for ord med langd>=2, okanda tecken kostar
        N=len(t); best=[-1e18]*(N+1); back=[None]*(N+1); best[0]=0
        tot=sum(words.values())
        for i in range(N):
            if best[i]<-1e17: continue
            # okand enhet
            if best[i]-12>best[i+1]: best[i+1]=best[i]-12; back[i+1]=(i,None)
            for L in range(2,20):
                if i+L>N: break
                sub=t[i:i+L]
                if sub in idx:
                    c=sum(x[1] for x in idx[sub])
                    sc=math.log(c/tot)+0.6*L
                    if best[i]+sc>best[i+L]: best[i+L]=best[i]+sc; back[i+L]=(i,sub)
        out=[];i=N
        while i>0:
            j,sub=back[i]; out.append(sub if sub else '['+t[j:i]+']'); i=j
        out=list(reversed(out))
        print(' ',name, ' '.join(('%s(%s)'%(s,'/'.join(w for w,_ in idx[s][:2])) if not s.startswith('[') else s) for s in out))
