# Sokning i hela ka.wikisource via API (kompletterar den lokala delkorpusen)
import json,urllib.request,urllib.parse,time,re
terms=["წერტილი დეპეშა","წერტილი","ხელშეკრულობა","დადვათ","არავისთან","უთხრათ","კარგათ","ხელშეკრულობა დად","დადო ხელშეკრულება","დადვა"]
for t in terms:
    u="https://ka.wikisource.org/w/api.php?action=query&list=search&srsearch="+urllib.parse.quote('"'+t+'"')+"&srlimit=5&format=json&srinfo=totalhits"
    try:
        req=urllib.request.Request(u,headers={"User-Agent":"cipher-research/1.0 (read-only)"})
        j=json.load(urllib.request.urlopen(req,timeout=30))
        print(t,'totalhits=',j['query']['searchinfo']['totalhits'])
        for x in j['query']['search'][:5]: print('    ',x['title'],'::',re.sub('<[^>]+>','',x['snippet'])[:160])
    except Exception as e: print(t,'ERR',e)
    time.sleep(3)
