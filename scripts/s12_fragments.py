import json
lat=json.load(open('ka_wordfreq.json'))
for frag in ['gzavnil','gzavnil','ara','aravin','kruloba','sruloba','dadast','tkveni','tsnobeb','cnobeb','cnoba','droze','dges','tsertil','tseril','akmak','migvigh','mivigh','kargat','chkhenkel','chxenk','khenk','mdgomare','mdgomareoba','elchi','elchma','delegats','delegatsia','delegatsiis','tavmjdomar','tavjdomare','mtavrobis','mtavrobas','tavmdgomare','gtxovt','gtxov','gtxovt','patavi','pativ','pat']:
    m=sorted([(k,v) for k,v in lat.items() if frag in k],key=lambda x:-x[1])[:6]
    print(frag, m)
