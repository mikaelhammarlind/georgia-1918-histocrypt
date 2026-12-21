# Korpuskontroll: forekommer foljder som 'თვრამეტი ივნის' och orden i sammanhang
import re,collections
raw=open('corpus/ka_wikisource.txt').read()
flat=re.sub(r'\s+',' ',raw)
for pat in ['თვრამეტ ივნის','ივნის','ჩხენკელ','ხელშეკრულ','ცნობებ','არავისთან','არავითარ']:
    ms=[m.start() for m in re.finditer(pat,flat)]
    print(pat,len(ms))
    for i in ms[:3]: print('    ',flat[max(0,i-70):i+80])
