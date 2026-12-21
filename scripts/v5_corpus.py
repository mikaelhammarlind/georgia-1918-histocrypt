# Test 3: korpuskontroll av Claudes ord (ka.wikisource)
import re
from collections import Counter
raw=open('corpus/ka_wikisource.txt').read()
toks=re.findall(r'[ა-ჰ]+',raw)
wf=Counter(toks)
flat=' '.join(toks)
print('ordformer',len(toks),'unika',len(wf))
words=['ბერლინი','ბერლინში','თვრამეტი','ივნისი','ივნისს','არავისთან','არავის','არავითარი','ხელშეკრულობა','ხელშეკრულობას','ხელშეკრულება','ხელშეკრულებას',
'დადვათ','დადვა','დადვას','დადვან','დადოთ','დასდვათ','დასდოთ','დასდებთ','დადებულ','წერტილი','წერტილით','თქვენ','თქვენი','უთხრა','უთხრათ','უთხარი',
'ცნობები','ცნობებით','ცნობებ','თავთავის','თავთავისს','დროზედ','დროზე','მოგვეცით','მოგვეცი','აქ','საქმე','კარგად','კარგათ','მიდის','ჩხენკელი','ჩხენკელმა','შეკრულობა']
for w in words:
    sub=sum(1 for t in toks if w in t)
    print(f'{w:16s} exakt {wf[w]:4d}  som del av ordform {sub:4d}')
print()
for a,b in [('თვრამეტ','ივნის'),('არავისთან','არავითარი'),('არ','დად'),('არავის','უთხრ'),('თავ','დროზ'),('აქ','საქმე'),('კარგა','მიდის'),('წერტილი',None)]:
    pat=a+r'S*s+'+b if b else a
    ms=[m.start() for m in re.finditer(pat,flat)]
    print(pat,len(ms))
    for i in ms[:3]: print('    ',flat[max(0,i-60):i+70])
