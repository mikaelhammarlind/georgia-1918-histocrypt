# Visar chiffergrupperna och den basta georgiska substitutionslosningen sida vid sida, samt gruppositioner
import json
D=json.load(open('data.json'));G=D['G']
R=json.load(open('s5_real_subst.json'))
for which in ['G','V']:
    sol=R[which+'_ka_lat']['sol']; key=R[which+'_ka_lat']['key']
    seq=D[which]
    print('==',which)
    for i in range(0,len(seq),12):
        print('%4d '%(i+1)+' '.join('%3s'%g for g in seq[i:i+12]))
        print('     '+' '.join('%3s'%c for c in sol[i:i+12]))
    print('nyckel',key)
