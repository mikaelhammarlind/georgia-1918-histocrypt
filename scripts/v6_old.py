# Aldre former: bindestreck, -ედ, ხელშეკრულობა, დადვა i sammanhang
import re
raw=open('corpus/ka_wikisource.txt').read()
flat=re.sub(r'\s+',' ',raw)
for pat in [r'თავ-თავის',r'თავთავის',r'თავ თავის',r'დროზედ',r'დროზე\b',r'ხელშეკრულობ',r'ხელ-შეკრულ',r'დადვა',r'წერტილ',r'კარგათ',r'არავისთან',r'მოგვეცით']:
    ms=[m.start() for m in re.finditer(pat,flat)]
    print(pat,len(ms))
    for i in ms[:4]: print('    ',flat[max(0,i-80):i+80])
