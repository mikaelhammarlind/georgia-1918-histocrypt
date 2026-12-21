# Grupperar losningen i 5-grupper for lasbarhet och listar ordlistetraffer med position
import json
R=json.load(open('s5_real_subst.json')); s=R['G_ka_lat']['sol']
D=json.load(open('data.json'));G=D['G']
for i in range(0,len(s),25):
    print('%4d'%(i+1), ' '.join(s[j:j+5] for j in range(i,min(len(s),i+25),5)))
    print('    ', ' '.join(''.join(G[j:j+5]) for j in range(i,min(len(s),i+25),5)))
lat=json.load(open('ka_wordfreq.json'))
for w in ['kruleba','khelshekruleba','xelshekruleba','khelshekrulebis','saqme','saqmis','saqmeebi','midis','mivida','mivides','gamogzavnili','gzavnili','gzavnilia','gzavnil','momtsera','momtseres','momweres','pasuxi','pasukhi','cnoba','ambavi','ambebi','ambebit','ambebze']:
    print(w, lat.get(w,0), end='; ')
print()
print([ (w,c) for w,c in lat.items() if 'kruleba' in w][:10])
print([ (w,c) for w,c in lat.items() if 'gzavnil' in w][:10])
