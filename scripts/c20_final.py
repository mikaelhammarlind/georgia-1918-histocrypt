# Slutjamforelse av lasningar: poang, tackning, homofoner, och ord som stods av korpusen
import json,re,collections
from c7_fixed import G,key,cover,sc
lat=json.load(open('ka_wordfreq.json'))
words=collections.Counter(re.findall('[\u10d0-\u10ff]+',open('corpus/ka_wikisource.txt').read()))
def mk(changes):
    k=dict(key); k.update(changes); return k
reads=[
 ('A nuvarande nyckel',{}),
 ('B dn=m, ez=m (homofon)',{'dn':'m'}),
 ('C dn=m, ez=s (homofon ez=sn=s)',{'dn':'m','ez':'s'}),
 ('D dn=m, ez=s, on=i (homofoner)',{'dn':'m','ez':'s','on':'i'}),
 ('E dn=m, ez=c (injektiv)',{'dn':'m','ez':'c'}),
]
out=[]
for name,ch in reads:
    k=mk(ch); t=''.join(k[g] for g in G)
    hom=len(k)-len(set(k.values()))
    hits=sorted(set((m.start()+1,w) for w,c in lat.items() if c>=3 and len(w)>=5 for m in re.finditer(re.escape(w),t)))
    print(f'{name}: poang {sc(t):.3f} tackning {cover(t):.3f} homofonoverskott {hom}')
    print('   ',t)
    print('    ord:',hits)
    out.append(dict(name=name,changes=ch,score=sc(t),cover=cover(t),hom=hom,pt=t,hits=hits))
json.dump(out,open('c20_final.json','w'),indent=1)
# positioner for dn
print('dn positioner',[i+1 for i,g in enumerate(G) if g=='dn'])
print('ez positioner',[i+1 for i,g in enumerate(G) if g=='ez'])
