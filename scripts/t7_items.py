import json
exec(open('t4_items.py').read().split("items=[]")[0])
std_k=dict(std); std_k['k']='ქ'
items=[]
def add(nm,g): items.append([nm,g])
# segment C med standard + k=ქ
parts_C=[('C 1-7 berlini',C[0:7]),('C 8-15 tvrameti',C[7:15]),('C 16-21 ivnisi',C[15:21]),('C 22-27 aravis',C[21:27]),('C 28-30 tan',C[27:30]),
 ('31-39 aravitari',C[30:39]),('40-52 kelsqekruloba',C[39:52]),('53-60 ardadvat',C[52:60]),('61 q',C[60:61]),('62-68 sertili',C[61:68]),('69-74 tkveni',C[68:74]),
 ('75-80 aravisi',C[74:80]),('81-85 itqra',C[80:85]),('86-92 sertili',C[85:92]),('93-100 snobebit',C[92:100]),('101-112 avtavisdroze',C[100:112]),
 ('113-121 dmogvesit',C[112:121]),('122-128 sertili',C[121:128]),('129-130 ak',C[128:130]),('131-135 sakme',C[130:135]),('136-141 kargat',C[135:141]),
 ('142-146 midis',C[141:146]),('147-155 tsqenkeli',C[146:155])]
for nm,s in parts_C:
    add(nm+' std',conv(s,std_k))
    a=conv(s,dict(alt,k='ქ'))
    if a!=conv(s,std_k): add(nm+' alt',a)
parts_A=[('A 8-15 tvrahetii',A[7:15]),('A 16-21 ivnimi',A[15:21]),('A 22-30 aravimtan',A[21:30]),('A 101-112 avtavimdroze',A[100:112]),('A 113-121 dhogvesit',A[112:121]),('A 131-135 makhe',A[130:135]),('A 142-146 hidim',A[141:146])]
for nm,s in parts_A:
    add(nm+' std',conv(s,std_k))
    a=conv(s,dict(alt,k='ქ'))
    if a!=conv(s,std_k): add(nm+' alt',a)
# fraser
phr={'C 1-30':'berlinitvrametiivnisiaravistan','A 1-30':A[0:30],'C 1-21':'berlinitvrametiivnisi','ivnisi':'ivnisi','aravistan':'aravistan','tan':'tan',
 'C 61-100':'qsertilitkveniaravisitqrasertilisnobebit','C 101-121':'avtavisdrozedmogvesit','C 122-155':'tsertiliaksakmekargatmidistsqenkeli',
 'C 101-155':C[100:155],'C 61-80':'qsertilitkveniaravisi'}
for nm,s in phr.items():
    add(nm+' std',conv(s,std_k))
    a=conv(s,dict(alt,k='ქ'))
    if a!=conv(s,std_k): add(nm+' alt',a)
# kandidater
for g in ['ივნისი','ივნისს','ივნისში','არავისთან','თვრამეტი','მოგვესმა','მოგვეცით','ჩერთილი','შეერთილი','შეერთებული','შერთვა','ერთობა','ხელშეკრულობა','ცნობებით','ცნობები','მიღებული','მიიღეს','ჩხენკელმა','ჩხენკელის']:
    add('kandidat '+g,g)
# konvention: bara ts=ჩ och q=ხ, s=ს, for C
mix={'s':'ს','ts':'ჩ','q':'ხ','h':'ჰ','k':'ქ','t':'თ'}
add('C hel text, ts=ჩ q=ხ, s=ს, k=ქ',conv(C,mix))
mix2={'s':'ს','ts':'ჩ','q':'ხ','h':'ჰ','k':'ქ','t':'თ'}
add('A hel text, ts=ჩ q=ხ, s=ს, k=ქ',conv(A,mix2))
json.dump(items,open('tr/items2.json','w'),ensure_ascii=False,indent=0)
print(len(items))
