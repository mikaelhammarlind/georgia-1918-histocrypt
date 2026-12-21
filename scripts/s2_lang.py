# Jamfor digramsekvensens fordelning med bokstavsfordelningar i olika sprak (inkl. translittererad ryska/georgiska)
import json,collections,re,unicodedata,random,glob
D=json.load(open('data.json'));G=D['G'];V=D['V']
def strip_pg(s):
    a=s.find('*** START'); b=s.find('*** END')
    return s[a:b] if a>0 and b>0 else s
def latin(s):
    s=s.lower().replace('ß','ss').replace('æ','ae').replace('œ','oe')
    s=unicodedata.normalize('NFKD',s)
    return ''.join(c for c in s if 'a'<=c<='z')
RU={'а':'a','б':'b','в':'v','г':'g','д':'d','е':'e','ё':'e','ж':'zh','з':'z','и':'i','й':'i','к':'k','л':'l','м':'m','н':'n','о':'o','п':'p','р':'r','с':'s','т':'t','у':'u','ф':'f','х':'kh','ц':'ts','ч':'ch','ш':'sh','щ':'shch','ъ':'','ы':'y','ь':'','э':'e','ю':'iu','я':'ia','і':'i','ѣ':'e','ѳ':'f','ѵ':'i'}
KA={'ა':'a','ბ':'b','გ':'g','დ':'d','ე':'e','ვ':'v','ზ':'z','თ':'t','ი':'i','კ':'k','ლ':'l','მ':'m','ნ':'n','ო':'o','პ':'p','ჟ':'zh','რ':'r','ს':'s','ტ':'t','უ':'u','ფ':'p','ქ':'k','ღ':'gh','ყ':'q','შ':'sh','ჩ':'ch','ც':'ts','ძ':'dz','წ':'ts','ჭ':'ch','ხ':'kh','ჯ':'j','ჰ':'h'}
def translit(s,M):
    return latin(''.join(M.get(c,c) for c in s.lower()))
C={}
fr=''.join(strip_pg(open(f,encoding='utf-8',errors='ignore').read()) for f in sorted(glob.glob('/workspace/figaro_crad_1896/corpus/g*.txt')))
en=''.join(strip_pg(open(f,encoding='utf-8',errors='ignore').read()) for f in sorted(glob.glob('/workspace/figaro_crad_1896/corpus/en*.txt')))
de=''.join(strip_pg(open(f,encoding='utf-8',errors='ignore').read()) for f in sorted(glob.glob('/workspace/figaro_ksv_1885/corpus/de_*.txt')))
ru=open('corpus/ru_wikisource.txt').read(); ka=open('corpus/ka_wikisource.txt').read()
C['fr']=latin(fr);C['en']=latin(en);C['de']=latin(de);C['ru_lat']=translit(ru,RU);C['ka_lat']=translit(ka,KA)
for k,v in C.items(): open(f'corpus/clean_{k}.txt','w').write(v)
# ryska/georgiska i eget alfabet
RUOWN=re.sub('[^\u0430-\u044f\u0451\u0456\u0463]','',ru.lower())
KAOWN=re.sub('[^\u10d0-\u10ff]','',ka)
def ic(seq):
    n=len(seq); k=collections.Counter(seq); return sum(v*(v-1) for v in k.values())/(n*(n-1))
def sortedfreq(seq):
    c=collections.Counter(seq); n=len(seq); return sorted([v/n for v in c.values()],reverse=True)
def cmp_sorted(a,b):
    fa=sortedfreq(a); fb=sortedfreq(b); L=max(len(fa),len(fb))
    fa+= [0]*(L-len(fa)); fb+=[0]*(L-len(fb))
    return sum((x-y)**2 for x,y in zip(fa,fb))*1000
random.seed(1)
print('korpusstorlek (tecken):',{k:len(v) for k,v in C.items()}, 'ru_egen',len(RUOWN),'ka_egen',len(KAOWN))
print('IC for chiffrets digramsekvens: 155 grupper %.4f, 153 grupper %.4f'%(ic(G),ic(V)))
L=155
for name,txt in list(C.items())+[('ru_cyr',RUOWN),('ka_mkhedruli',KAOWN)]:
    ics=[];ds=[]
    for _ in range(400):
        i=random.randrange(len(txt)-L); w=txt[i:i+L]; ics.append(ic(w)); ds.append(cmp_sorted(G,w))
    ics_s=sorted(ics); ds_s=sorted(ds)
    print('%-13s alfabet %2d  IC medel %.4f (5-95%%: %.4f-%.4f)  andel fonster med IC<=chiffrets %.3f   sorterad-avvikelse medel %.3f median %.3f'%(name,len(set(txt)),sum(ics)/len(ics),ics_s[20],ics_s[380],sum(1 for x in ics if x<=ic(G))/len(ics),sum(ds)/len(ds),ds_s[200]))
# antal olika symboler
for name,txt in list(C.items())+[('ru_cyr',RUOWN),('ka_mkhedruli',KAOWN)]:
    u=[]
    for _ in range(400):
        i=random.randrange(len(txt)-L); u.append(len(set(txt[i:i+L])))
    print('%-13s olika bokstaver i 155 tecken: medel %.1f, andel <= 19: %.3f'%(name,sum(u)/len(u),sum(1 for x in u if x<=19)/len(u)))
print('chiffret: olika digram',len(set(G)))
