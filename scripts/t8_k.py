import json
exec(open('t4_items.py').read().split("items=[]")[0])
std_k=dict(std); std_k['k']='კ'
alt_k=dict(alt); alt_k['k']='კ'
items=[]
def add(nm,g): items.append([nm,g])
for nm,s in [('kargat',C[135:141]),('40-52 kelsqekruloba',C[39:52]),('147-155 tsqenkeli',C[146:155]),('129-135 aksakme',C[128:135]),('C 122-155',C[121:155]),('C hel text',C),('A hel text',A),('69-74 tkveni',C[68:74])]:
    add(nm+' std k=კ',conv(s,std_k))
    a=conv(s,alt_k)
    if a!=conv(s,std_k): add(nm+' alt k=კ',a)
# k=ქ for tkveni: tkveni med ქ
add('tkveni თქვენი','თქვენი')
add('sakme საქმე','საქმე')
json.dump(items,open('tr/items3.json','w'),ensure_ascii=False,indent=0)
