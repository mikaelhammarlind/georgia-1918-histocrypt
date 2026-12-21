# Kontext for kandidatorden i mchedruli-korpusen, och frekvens for narliggande former
import collections,re
raw=open('corpus/ka_wikisource.txt').read()
words=collections.Counter(re.findall('[\u10d0-\u10ff]+',raw))
for w in ['შერთილი','ჩერთილი','შეერთილი','შერთულ','შეერთებული','ჩართული','ცნობებით','ცნობები','ხელშეკრულება','ჩხენკელი','მოგვესმა','ივნისი','თვრამეტი']:
    print(w, words.get(w,0), sorted([(x,c) for x,c in words.items() if w in x and x!=w],key=lambda x:-x[1])[:6])
for w in ['შეერთ','ჩერთ','შერთ']:
    idx=[m.start() for m in re.finditer(w,raw)][:3]
    for i in idx:
        print(w,'...',re.sub('\s+',' ',raw[max(0,i-80):i+100]))
