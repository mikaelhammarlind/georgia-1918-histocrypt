import json
exec(open('t4_items.py').read().split("items=[]")[0])
items=json.load(open('tr/items.json'))
# k=ქ for ord dar det ar troligt: tkveni
extra={'tkveni k=ქ':'თქვენი','sakme k=ქ':'საქმე','tvrameti t=ტ':'თვრამეტი','kargad':'კარგად','khelshekruleba':'ხელშეკრულება','khelshekruloba':'ხელშეკრულობა',
 'A k=ქ':'','sertili s=შ':'შერთილი'}
for nm,g in extra.items():
    if g: items.append([nm,g])
# varianter av hela texten med k=ქ och t for ტ ej
std2=dict(std); std2['k']='ქ'
alt2=dict(alt); alt2['k']='ქ'
for nm,t in (('A',A),('C',C)):
    items.append([nm+' hel text, standard, k=ქ',conv(t,std2)])
    items.append([nm+' hel text, alt, k=ქ',conv(t,alt2)])
# blandad konvention: s=შ bara i vissa ord? hoppa
json.dump(items,open('tr/items.json','w'),ensure_ascii=False,indent=0)
print(len(items))
