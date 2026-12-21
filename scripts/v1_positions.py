# Positionskarta: position -> digram -> bokstav i variant C (homofoner dn=m, ez=s)
import json
G=[g[:2] for g in json.load(open('groups.json'))]
key={'da':'l','dg':'k','di':'o','dn':'m','dz':'n','ei':'t','en':'r','ez':'s','oa':'g','on':'q','oz':'i','sa':'b','sg':'a','si':'e','sn':'s','sz':'d','tg':'u','ti':'z','tn':'v'}
C='berlinitvrametiivnisiaravistanaravitarikelsqekrulobaardadvatqsertilitkveniaravisitqrasertilisnobebitavtavisdrozedmogvesitsertiliaksakmekargatmidistsqenkeli'
pt=''.join(key[g] for g in G)
print('digram',len(G),'pt matchar C',pt==C)
from collections import defaultdict
inv=defaultdict(list)
for d,l in key.items(): inv[l].append(d)
print('invers',dict(inv))
for a,b,w in [(1,7,'berlini'),(8,15,'tvrameti'),(16,21,'ivnisi'),(22,30,'aravistan'),(31,39,'aravitari'),(40,52,'kelsqekruloba'),(53,60,'ardadvat'),(61,61,'q'),(62,68,'sertili'),(69,74,'tkveni'),(75,80,'aravisi'),(81,81,'i'),(82,85,'tqra'),(86,92,'sertili'),(93,100,'snobebit'),(101,107,'avtavis'),(108,113,'drozed'),(114,121,'mogvesit'),(122,128,'sertili'),(129,130,'ak'),(131,135,'sakme'),(136,141,'kargat'),(142,146,'midis'),(147,155,'tsqenkeli')]:
    print(a,b,w,C[a-1:b],' '.join(f"{i}:{G[i-1]}={C[i-1]}" for i in range(a,b+1)))
