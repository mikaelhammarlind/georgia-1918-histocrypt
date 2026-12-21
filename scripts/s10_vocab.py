# Pr(o)var alternativa lasningar av enskilda digram: for varje position skrivs de mojliga bokstaverna for nagra kandidatbyten
import json,collections,re
R=json.load(open('s5_real_subst.json')); D=json.load(open('data.json')); G=D['G']
key=R['G_ka_lat']['key']
lat=json.load(open('ka_wordfreq.json'))
# ordlista: ord som innehaller kandidatfragment
def show(words):
    for w in words:
        m=[(k,v) for k,v in lat.items() if w in k]
        m.sort(key=lambda x:-x[1])
        print(w, m[:8])
show(['gza','gzavn','gamogzavn','werili','tserili','cnoba','gtxov','gtxovt','mimartva','mtavroba','mtavrobas','tavmjdomare','eloba','saelcho'])
