# Kansklighet: 4-gram-poang (ka_lat) nar en symbol byter bokstav, utgaende fran den basta substitutionslosningen
import json,numpy as np
R=json.load(open('s5_real_subst.json')); D=json.load(open('data.json')); G=D['G']
key=dict(R['G_ka_lat']['key'])
Q=np.fromfile('q4_ka_lat.bin',dtype=np.float32)
def sc(k):
    t=[ord(k[g])-97 for g in G]
    x=np.array(t); idx=x[:-3]*17576+x[1:-2]*676+x[2:-1]*26+x[3:]
    return float(Q[idx].mean())
base=sc(key); print('bas %.3f'%base)
for sym in ['ez','dn','oa','tg','ti','dz','sz','on','sa','di','dg','da','sn','tn']:
    res=[]
    for ch in 'abcdefghijklmnopqrstuvwxyz':
        k=dict(key); k[sym]=ch; res.append((sc(k),ch))
    res.sort(reverse=True)
    print(sym,'nu',key[sym],'| basta:', ' '.join('%s %.3f'%(c,s) for s,c in res[:6]))
