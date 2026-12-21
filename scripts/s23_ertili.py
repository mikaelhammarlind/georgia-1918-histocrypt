import json
lat=json.load(open('ka_wordfreq.json'))
for frag in ['ertil','rtili','ertili','rtil','tilit','ertil','tsnob','cnob','nobeb','nobebi','sitq','tqva','tqvi','sz','gzavn','mogzavn','gamogzavn','gamogzavnil','gza','vra','moxseneb','mokhseneb','moxseneba','mokhseneba','pasuk','pasukh','brdzaneb','mtavrob','mtavroba','tavmjdomar','chkhenkel','chkh','berlin','berlinid','berlinshi','berlins','saqme','saqmi','mdgomareob','serioz','mdgomareoba']:
    m=sorted([(k,v) for k,v in lat.items() if frag in k],key=lambda x:-x[1])[:7]
    print(frag, m)
