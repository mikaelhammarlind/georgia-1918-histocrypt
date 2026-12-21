# Hur anvands bokstaven c i korpusens translitterering? och vilka ord motsvarar 'cnobebi' om c star for ც/წ
import collections,re,json
T=open('corpus/clean_ka_lat.txt').read()
c=collections.Counter()
for m in re.finditer('c',T):
    i=m.start(); c[T[i:i+2]]+=1
print('c foljt av:',c.most_common(8), 'totalt',sum(c.values()))
c2=collections.Counter()
for m in re.finditer('c',T):
    i=m.start(); c2[T[max(0,i-1):i+1]]+=1
print('tecken fore c:',c2.most_common(6))
# Georgian mkhedruli translittererad med c for ც/წ (alternativ konvention), hur ofta blir c ensamt?
KA={'ა':'a','ბ':'b','გ':'g','დ':'d','ე':'e','ვ':'v','ზ':'z','თ':'t','ი':'i','კ':'k','ლ':'l','მ':'m','ნ':'n','ო':'o','პ':'p','ჟ':'zh','რ':'r','ს':'s','ტ':'t','უ':'u','ფ':'p','ქ':'k','ღ':'gh','ყ':'q','შ':'sh','ჩ':'ch','ც':'c','ძ':'dz','წ':'c','ჭ':'ch','ხ':'kh','ჯ':'j','ჰ':'h'}
raw=''.join(ch for ch in open('corpus/ka_wikisource.txt').read() if '\u10d0'<=ch<='\u10ff')
A=''.join(KA.get(x,'') for x in raw)
print('alternativ konvention (ც/წ = c): andel c %.4f'%(A.count('c')/len(A)))
cc=collections.Counter(A[m.start():m.start()+2] for m in re.finditer('c',A))
print('  c foljt av:',cc.most_common(6))
for w in ['cnobebi','cnobebit','cerili','certili']:
    print(w, A.count(w))
