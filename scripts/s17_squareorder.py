# Kan den harledda nyckeln vara ett nyckelordsalfabet last radvis eller kolumnvis, for nagon ordning av rad- och kolumnetiketter?
# Saknade celler far vara vilken bokstav som helst. Test: sekvensen ska vara ett ord + resten av alfabetet i ordning (ev. utan j).
import json,itertools
R=json.load(open('s5_real_subst.json')); key=R['G_ka_lat']['key']
M={}
for r in 'deost':
    for c in 'aginz':
        M[(r,c)]=key.get(r+c)
res=[]
for rp in itertools.permutations('deost'):
  for cp in itertools.permutations('aginz'):
    for mode in ('row','col'):
        if mode=='row': seq=[M[(r,c)] for r in rp for c in cp]
        else: seq=[M[(r,c)] for c in cp for r in rp]
        for alpha in ('abcdefghijklmnopqrstuvwxyz','abcdefghiklmnopqrstuvwxyz'):
            # basta nyckelordslangd: sekvensen ska folja alfabetet efter ett prefix dar bokstaver ar unika
            known=[(i,s) for i,s in enumerate(seq) if s]
            # kolla om kanda positioner kan ligga i ett nyckelordsalfabet: for nagon start p (langd pa nyckelord) maste positionerna p.. folja alfabetet utan upprepning
            best=None
            for p in range(0,26):
                tail=alpha
                ok=True
                # position i>=p ska vara tail[i-p] om den ar kand; och kanda bokstaver fore p far inte finnas i tail-delen? (nyckelord innehaller inte senare bokstaver om de redan anvants)
                for i,s in known:
                    if i>=p:
                        if i-p>=len(tail) or tail[i-p]!=s: ok=False;break
                if ok:
                    # kontroll: prefixets kanda bokstaver unika
                    pre=[s for i,s in known if i<p]
                    if len(pre)==len(set(pre)):
                        best=p; break
            if best is not None:
                res.append((best,''.join(rp),''.join(cp),mode,alpha[:3],''.join(s or '.' for s in seq)))
res.sort()
print('antal matchande kombinationer',len(res))
for x in res[:15]: print(x)
json.dump(res[:50],open('s17_squareorder.json','w'))
