# Manuell kontroll av fragment: forekomst av kandidatord i den translittererade ordlistan, samt positionerna for 'sertili'
import json
lat=json.load(open('ka_wordfreq.json'))
R=json.load(open('s5_real_subst.json')); s=R['G_ka_lat']['sol']
for w in ['berlinit','berlinidan','berlini','gzavnili','gamogzavnili','aravin','araperi','ara','aravitari','sertili','tserili','tserilit','tkveni','tkvens','tsnobebit','cnobebit','cnobebi','tavtavi','mtavrobis','droze','tavdroze','tavtavze','tsertili','tserili','chkhenkeli','chxenkeli','chkhenkeli','gh','kr','moxseneba','mokhseneba','pasukhi','pasuxi']:
    print(w, lat.get(w,0))
import re
print([m.start()+1 for m in re.finditer('sertili',s)], [m.start()+1 for m in re.finditer('tsertili',s)])
for i in range(0,len(s),31): print('%4d %s'%(i+1,s[i:i+31]))
