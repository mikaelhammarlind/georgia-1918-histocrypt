# Skiljer homofonerna sn och ez at de georgiska s-ljuden enligt Claudes lasning?
import json
from collections import Counter
G=[g[:2] for g in json.load(open('groups.json'))]
spos={20:'ს',27:'ს',43:'შ(sq)',62:'წ',80:'ს',86:'წ',93:'ც',107:'ს',119:'ც',122:'წ',146:'ს',148:'ჩ(ts)'}
c=Counter((G[p-1],v) for p,v in spos.items())
for k,v in sorted(c.items()): print(k,v)
print('sn totalt',G.count('sn'),'ez totalt',G.count('ez'))
print('sn-positioner',[i+1 for i,g in enumerate(G) if g=='sn'])
print('ez-positioner',[i+1 for i,g in enumerate(G) if g=='ez'])
