# Lagger den georgiska substitutionsnyckeln i 5x5-rutnatet (rader d,e,o,s,t; kolumner a,g,i,n,z)
import json
R=json.load(open('s5_real_subst.json'))
for which in ['G','V']:
    key=R[which+'_ka_lat']['key']
    print('==',which,'   ','  '.join('aginz'))
    for r in 'deost':
        print('   ',r,' '+'  '.join(key.get(r+c,'.') for c in 'aginz'))
    # bakvant: ar det ett nyckelordsalfabet last radvis?
    rows=[''.join(key.get(r+c,'.') for c in 'aginz') for r in 'deost']
    cols=[''.join(key.get(r+c,'.') for r in 'deost') for c in 'aginz']
    print('   radvis:', ' '.join(rows), ' kolumnvis:', ' '.join(cols))
