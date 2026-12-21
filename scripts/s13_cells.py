# Celler utan observation: mojliga fyllnadstecken; frekvensjamforelse digram mot georgiska bokstaver i mkhedruli och i tva translittereringar
import json,collections,re
D=json.load(open('data.json'));G=D['G']
c=collections.Counter(G)
print('observerade',len(c),'saknade', [r+k for r in 'deost' for k in 'aginz' if r+k not in c])
R=json.load(open('s5_real_subst.json')); key=R['G_ka_lat']['key']
print('anvanda bokstaver i losningen:',''.join(sorted(set(key.values()))), ' oanvanda: ', ''.join(ch for ch in 'abcdefghijklmnopqrstuvwxyz' if ch not in key.values()))
ka=''.join(ch for ch in open('corpus/ka_wikisource.txt').read() if '\u10d0'<=ch<='\u10ff')
S1={'ა':'a','ბ':'b','გ':'g','დ':'d','ე':'e','ვ':'v','ზ':'z','თ':'t','ი':'i','კ':'k','ლ':'l','მ':'m','ნ':'n','ო':'o','პ':'p','ჟ':'zh','რ':'r','ს':'s','ტ':'t','უ':'u','ფ':'p','ქ':'k','ღ':'gh','ყ':'q','შ':'sh','ჩ':'ch','ც':'ts','ძ':'dz','წ':'ts','ჭ':'ch','ხ':'kh','ჯ':'j','ჰ':'h'}
# alternativ: tysk-inspirerad, ch=tsch, sh=sch, zh=sh, kh=ch, gh=gh, ts=z? vi tar: ღ gh, ყ kh, ხ ch, ჩ tsch, შ sch, ჟ sh, ც z, წ tz, ძ dz, ჭ tsch
S2={'ა':'a','ბ':'b','გ':'g','დ':'d','ე':'e','ვ':'v','ზ':'s','თ':'t','ი':'i','კ':'k','ლ':'l','მ':'m','ნ':'n','ო':'o','პ':'p','ჟ':'sh','რ':'r','ს':'ss','ტ':'t','უ':'u','ფ':'p','ქ':'k','ღ':'gh','ყ':'kh','შ':'sch','ჩ':'tsch','ც':'z','ძ':'dz','წ':'tz','ჭ':'tsch','ხ':'ch','ჯ':'dj','ჰ':'h','ქ':'kh'}
def freq(s): 
    c=collections.Counter(s); n=len(s); return {k:v/n for k,v in c.items()}, n
for name,M in (('S1',S1),('S2',S2)):
    t=''.join(M.get(ch,'') for ch in ka)
    f,n=freq(t)
    ic=sum(v*v for v in f.values())
    print(name,'bokstaver',n,'IC(sum p^2) %.4f'%ic)
    print('   '+' '.join('%s %.3f'%(k,v) for k,v in sorted(f.items(),key=lambda x:-x[1])))
fk=collections.Counter(ka); nk=len(ka)
print('mkhedruli IC %.4f'%sum((v/nk)**2 for v in fk.values()))
fc=collections.Counter(G); ng=len(G)
print('chiffer digram IC (sum p^2) %.4f'%sum((v/ng)**2 for v in fc.values()))
print('chiffer sorterade frekvenser',' '.join('%.3f'%(v/ng) for _,v in fc.most_common()))
# mkhedruli sorterade
print('mkhedruli sorterade',' '.join('%.3f'%(v/nk) for _,v in fk.most_common(19)))
