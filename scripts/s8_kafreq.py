# Bokstavsfrekvenser i georgisk mkhedruli och i den latinska translittereringen; jamfor med chiffrets digramfrekvenser
import collections,json
ka=open('corpus/ka_wikisource.txt').read()
ka=''.join(c for c in ka if '\u10d0'<=c<='\u10ff')
c=collections.Counter(ka); n=len(c and ka)
print('mkhedruli, antal',n); print(' '.join('%s %.3f'%(k,v/n) for k,v in c.most_common()))
lat=open('corpus/clean_ka_lat.txt').read(); c2=collections.Counter(lat); n2=len(lat)
print('ka_lat'); print(' '.join('%s %.3f'%(k,v/n2) for k,v in c2.most_common()))
G=json.load(open('data.json'))['G']; cg=collections.Counter(G)
print('chiffer'); print(' '.join('%s %.3f'%(k,v/len(G)) for k,v in cg.most_common()))
