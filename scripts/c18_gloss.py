# Kontrollera ord och boejningsformer i korpusen (mkhedruli) for den tentativa segmenteringen
import collections,re
words=collections.Counter(re.findall('[\u10d0-\u10ff]+',open('corpus/ka_wikisource.txt').read()))
for w in ['ბერლინი','ბერლინით','ბერლინიდან','ბერლინში','თვრამეტი','მეტი','რამე','არავის','არავისთან','არავისთანა','არავინ','არავითარი','ხელშეკრულობა','ხელშეკრულება','ხელშეკრულობ','კრულობა','არდად','დადვა','თქვენი','სიტყვა','სიტყვას','წერილი','წერილის','ცნობები','ცნობებით','ცნობების','თავის','დროზე','დროზედ','თავისდროზე','მიიღეს','მივიღეთ','მივიღე','საქმე','კარგად','კარგა','მიდის','ჩხენკელი','ჩხენკელის','ექვსი','თქვენს','მოწყენილი','წყენა']:
    print(w, words.get(w,0), end='; ')
print()
for frag in ['თვრამეტ','ხელშეკრულ','ცნობებ','მიდის','დროზე','ჩხენკ','არავის','არავითარ']:
    print(frag, sorted([(w,c) for w,c in words.items() if frag in w],key=lambda x:-x[1])[:8])
