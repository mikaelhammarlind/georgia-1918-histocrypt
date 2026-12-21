# Konverterar de tva lasningarna till mchedruli under olika translittereringskonventioner
import json
A='berlinitvrahetiivnimiaravimtanaravitarikelsqekrulobaardadvatqsertilitkveniaravisitqrasertilisnobebitavtavimdrozedhogvesitsertiliakmakhekargathidimtsqenkeli'
C='berlinitvrametiivnisiaravistanaravitarikelsqekrulobaardadvatqsertilitkveniaravisitqrasertilisnobebitavtavisdrozedmogvesitsertiliaksakmekargatmidistsqenkeli'
assert len(A)==155 and len(C)==155
# standard (national/korpus): digrafer forst
STD=[('zh','ჟ'),('gh','ღ'),('sh','შ'),('ch','ჩ'),('ts','ც'),('dz','ძ'),('kh','ხ'),
     ('a','ა'),('b','ბ'),('g','გ'),('d','დ'),('e','ე'),('v','ვ'),('z','ზ'),('t','თ'),('i','ი'),('k','კ'),('l','ლ'),('m','მ'),('n','ნ'),('o','ო'),('p','პ'),('r','რ'),('s','ს'),('u','უ'),('q','ყ'),('j','ჯ'),('h','ჰ')]
def conv(s,rules):
    out=[];i=0;flags=[]
    R=sorted(rules,key=lambda x:-len(x[0]))
    while i<len(s):
        for a,b in R:
            if s.startswith(a,i):
                out.append(b); 
                if len(b)>1: flags.append((i+1,a,b))
                i+=len(a);break
        else:
            out.append('?'+s[i]); i+=1
    return ''.join(out),flags
# konvention 2: s kan vara შ, ts kan vara ჩ, q kan vara ხ (gissning utifran anvandarens forslag)
res={}
for name,t in (('A',A),('C',C)):
    g,fl=conv(t,STD)
    print(name,'standard:',g)
    print('   tvetydiga stallen (digrafer):',fl)
    res[name]={'latin':t,'mkhedruli_std':g}
json.dump(res,open('t1_convert.json','w'),ensure_ascii=False,indent=1)
# vilka latinska bokstaver ar tvetydiga i standardkonventionen?
print('obs: t=თ/ტ, k=კ/ქ, p=პ/ფ, ts=ც/წ, ch=ჩ/ჭ kan inte skiljas at i latinsk skrift')
