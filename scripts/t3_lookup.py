# Slar upp kandidatord i mchedruli-korpusen (exakt och som del av ord)
import collections,re
words=collections.Counter(re.findall('[\u10d0-\u10ff]+',open('corpus/ka_wikisource.txt').read()))
cands=['ხელშეკრულება','ხელშეკრულობა','ხელშეკრულების','შეკრულობა','კელშეკრულობა','შერთილი','შერთილ','სერთილი','წერილი','ცნობებით','ცნობები','სნობებით','მოგვესი','ჰოგვესი','მოგვეცი','სიტყვა','თვრამეტი','ჩხენკელი','ცხენკელი','წყენკელი','ჩყენკელი','არავითარი','თქვენი','არავის','დროზე','საქმე','კარგად','კარგათ','მიდის','ბერლინი','ჰიდიმ','მიდიმ','არდად','დადვა','თავის','არავისთან','ექვსი','ერთი','ხელ','შეკრულ','კრულობა','ჰოგვე']
for w in cands:
    inside=sum(c for x,c in words.items() if w in x)
    print(f'{w}: exakt {words.get(w,0)}, som del av ord {inside}')
for frag in ['კრულობ','შეკრულ','ხელშე','რთილი','რთილ','ნობებ','ოგვეს','ოგვე','ჰოგვ','ცხენ','ჩხენ','ყენკ','ენკელ']:
    m=sorted([(w,c) for w,c in words.items() if frag in w],key=lambda x:-x[1])[:8]
    print(frag,m)
