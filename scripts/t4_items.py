import json
A='berlinitvrahetiivnimiaravimtanaravitarikelsqekrulobaardadvatqsertilitkveniaravisitqrasertilisnobebitavtavimdrozedhogvesitsertiliakmakhekargathidimtsqenkeli'
C='berlinitvrametiivnisiaravistanaravitarikelsqekrulobaardadvatqsertilitkveniaravisitqrasertilisnobebitavtavisdrozedmogvesitsertiliaksakmekargatmidistsqenkeli'
base={'a':'ა','b':'ბ','g':'გ','d':'დ','e':'ე','v':'ვ','z':'ზ','i':'ი','l':'ლ','m':'მ','n':'ნ','o':'ო','r':'რ','u':'უ','p':'პ'}
def conv(s,opt):
    out='';i=0
    while i<len(s):
        two=s[i:i+2]
        if two=='ts': out+=opt['ts']; i+=2; continue
        if two=='kh': out+='ხ'; i+=2; continue
        c=s[i]
        if c in ('s','q','h','k','t'): out+=opt[c]
        else: out+=base.get(c,'?')
        i+=1
    return out
std={'s':'ს','ts':'ც','q':'ყ','h':'ჰ','k':'კ','t':'თ'}
alt={'s':'შ','ts':'ჩ','q':'ხ','h':'ხ','k':'კ','t':'თ'}
items=[]
for nm,t in (('A',A),('C',C)):
    items.append([nm+' hel text, standard',conv(t,std)])
    items.append([nm+' hel text, s=შ ts=ჩ q=ხ h=ხ',conv(t,alt)])
segs={'berlini':'berlini','tvrameti':'tvrameti','tvrahetii':'tvrahetii','aravitari':'aravitari','tkveni':'tkveni','aravisi':'aravisi','aravis':'aravis','droze':'droze','tavis':'tavis','sakme':'sakme','kargat':'kargat','midis':'midis','hidim':'hidim',
 'sertili':'sertili','tsertili':'tsertili','kelsqekruloba':'kelsqekruloba','ardadvat':'ardadvat','snobebit':'snobebit','hogvesi':'hogvesi','mogvesi':'mogvesi','qra':'qra','tqra':'tqra',
 'A16-30':A[15:30],'C16-30':C[15:30],'40-60':A[39:60],'81-100':A[80:100],'A113-121':A[112:121],'C113-121':C[112:121],'tsqenkeli':'tsqenkeli','A1-15':A[0:15],'C1-15':C[0:15]}
for nm,s in segs.items():
    a=conv(s,std); items.append([nm+' std',a])
    b=conv(s,alt)
    if a!=b: items.append([nm+' alt',b])
# extra kandidater i mchedruli
extra={'ხელშეკრულება':'treaty?','შერთილი':'?','ცნობებით':'?','ჩხენკელი':'?','ცნობები':'?','წერილი':'?','ჩერთილი':'?'}
for g in extra: items.append(['kandidat '+g,g])
json.dump(items,open('tr/items.json','w'),ensure_ascii=False,indent=0)
for it in items: print(it[0],'|',it[1])
