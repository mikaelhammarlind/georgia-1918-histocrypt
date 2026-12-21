import json
R=json.load(open('s5_real_subst.json'));key=dict(R['G_ka_lat']['key'])
D=json.load(open('data.json'));G=D['G']
lat=json.load(open('ka_wordfreq.json'))
for ch in ['m','s','n']:
    k=dict(key); k['ez']=ch
    t=''.join(k[g] for g in G)
    print('ez=',ch)
    for i in range(0,len(t),31): print('%4d %s'%(i+1,t[i:i+31]))
for w in ['tavistavis','tavistavis','tavis','tavistvis','dros','droze','droit','drois','tavistavisdroze','drouli','drosve','vnisi','nisani','gzavnili','gamogzavnili','aris','aravis','aravin','araferi','araperi','ara']:
    print(w,lat.get(w,0),end='; ')
print()
print(sorted([(w,c) for w,c in lat.items() if 'tavis' in w and c>=3],key=lambda x:-x[1])[:15])
print(sorted([(w,c) for w,c in lat.items() if 'gzavn' in w],key=lambda x:-x[1])[:15])
