# Slar upp kandidatord pa engelska Wiktionary (wikitext) och hamtar betydelseraderna
import json,urllib.request,urllib.parse,re,time
words=['ბერლინი','თვრამეტი','ივნისი','არავის','თან','არავისთან','არავითარი','თქვენი','არავისი','სიტყვა','წერილი','ცნობები','ცნობებით','თავის','დროზე','საქმე','კარგად','კარგათ','მიდის','ჩხენკელი','შერთილი','ჩერთილი','ხელშეკრულება','ხელშეკრულობა','ჰოგვესი','მოგვესმა','არდადვა','ითხრა','თხრა','ერთობა','შეერთებული','მიიღეს','მიღებული','აქ','სნობ','ცნობა','მოგვესი','დადვა']
NL=chr(10)
out={}
for w in words:
    u='https://en.wiktionary.org/w/api.php?'+urllib.parse.urlencode({'action':'parse','page':w,'prop':'wikitext','format':'json','redirects':1})
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-bot/1.0 (cipher research)'}),timeout=30))
        t=d['parse']['wikitext']['*']
        i=t.find('==Georgian==')
        sec=t[i:] if i>=0 else t
        j=-1
        p=13
        while True:
            q=sec.find(NL+chr(61)*2,p)
            if q<0: break
            if not sec.startswith(NL+chr(61)*3,q): j=q; break
            p=q+1
        if j>0: sec=sec[:j]
        defs=[]
        for l in sec.split(NL):
            l=l.strip()
            if l.startswith('#') and not l.startswith('#:') and not l.startswith('#*'): defs.append(l)
        out[w]={'found':True,'defs':defs[:6]}
    except Exception as e:
        out[w]={'found':False,'err':str(e)[:80]}
    print(w,'|',out[w].get('defs',out[w].get('err')))
    time.sleep(0.3)
json.dump(out,open('tr/wiktionary.json','w'),ensure_ascii=False,indent=1)
