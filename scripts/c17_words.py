# Ordforekomster i de tre huvudlasningarna, samt test om 'akaki' kan sta nagonstans i texten
import json,re
lat=json.load(open('ka_wordfreq.json'))
D=json.load(open('data.json'));G=D['G']
R=json.load(open('s5_real_subst.json'));key=dict(R['G_ka_lat']['key'])
reads={'A nuvarande':''.join(key[g] for g in G)}
k=dict(key); k['ez']='s'; k['dn']='m'; reads['B ez=s,dn=m (homofon ez=sn=s)']=''.join(k[g] for g in G)
k=dict(key); k['sn']='c'; k['ez']='s'; k['dn']='m'; reads['C sn=c,ez=s,dn=m']=''.join(k[g] for g in G)
for name,t in reads.items():
    print('==',name)
    for i in range(0,len(t),31): print('%4d %s'%(i+1,t[i:i+31]))
    hits=[]
    for w,c in lat.items():
        if c>=2 and len(w)>=4:
            for m in re.finditer(re.escape(w),t): hits.append((m.start()+1,w,c))
    hits.sort()
    print('   ',hits)
    print('    akaki forekomster:',[m.start()+1 for m in re.finditer('akaki',t)])
# kan akaki sta nagonstans? sok monster a k a k i i grupperna
pat='akaki'
for name,t in reads.items():
    pass
# for varje startposition, vilka tilldelningar kravs och ar de konsistenta med nyckeln
print('inpassning av akaki pa alla positioner (krav: konsistent med nuvarande nyckel dar den ar saker):')
for st in range(1,len(G)-3):
    seg=G[st-1:st+4]
    a={}; ok=True
    for g,ch in zip(seg,pat):
        if g in a and a[g]!=ch: ok=False
        a[g]=ch
    if not ok: continue
    diff=[(g,key[g],ch) for g,ch in a.items() if key[g]!=ch]
    print('  pos',st,' '.join(seg),'skillnader',diff)
