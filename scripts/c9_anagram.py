# Ar sertili ett anagram av ett ordlisteord (t.ex. om ordningen inom strangen ar fel)?
import json,collections
lat=json.load(open('ka_wordfreq.json'))
for target in ['sertili','certili']:
    sig=sorted(target)
    m=sorted([(w,c) for w,c in lat.items() if sorted(w)==sig],key=lambda x:-x[1])
    print(target,'anagram:',m)
    sig6=None
# ord med samma bokstaver men langd 6-8 som innehaller sertili:s bokstaver
for target in ['tserili','tsnobebi']:
    print(target, lat.get(target,0))
