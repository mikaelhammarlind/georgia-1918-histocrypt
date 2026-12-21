import json
R=json.load(open('s5_real_subst.json')); s=R['G_ka_lat']['sol']
lat=json.load(open('ka_wordfreq.json'))
for i in range(len(s)): print(i+1, s[i], end=' | ')
print()
for w in ['sitqva','sitqvas','sitqvit','tsnobebit','tsnobebis','tsnobebi','tsnobebs','cnobebit','cnobebi','kargad','aravin','aravis','araperi','magram','magram','mxolod','mkholod','unda','rom','tu','imitom','imitrom','radgan','radganac','shesadzlo','shesadzloa','shesadzlebelia','amitom','mere','mere','jer','jerjerobit','jer','am','es','is','chven','chveni','chvens','tkven','tkveni','tkvens','tkvenma','mtavrobam','mtavrobis','mtavroba','mtavrobas','tavmjdomare','tavmjdomares','tavmjdomaris','brdzaneba','brdzanebit','gadawyvetileba','pasukhi','pasukhs','pasukhis','pasukhad','pasukhi','pasukhi','gtxovt','gtxov','gtxovt','mogaxseneb','mogakhsenebt','mogaxsenebt','mogakhseneb','vatsnobeb','vatsnobebt','vatsnobeb','vtხოვთ']:
    if w in lat: print(w, lat[w], end='; ')
print()
# alla ord som borjar pa 'sert' eller innehaller 'ertil'
print([ (w,c) for w,c in lat.items() if 'ertil' in w][:20])
print([ (w,c) for w,c in lat.items() if w.startswith('tseril') or w.startswith('seril')][:20])
