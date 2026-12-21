import json
exec(open('t4_items.py').read().split("items=[]")[0])
for nm,t in (('A',A),('C',C)):
    print(nm)
    for i in range(0,155,10): print('  %3d %s'%(i+1,t[i:i+10]))
print('C 16-21:',C[15:21],' C 22-30:',C[21:30])
print('A 16-21:',A[15:21],' A 22-30:',A[21:30])
print('40-60:',A[39:60])
print('81-100 A:',A[80:100])
print('113-121 A:',A[112:121],' C:',C[112:121])
print('101-112 A:',A[100:112],' C:',C[100:112])
print('129-146 A:',A[128:146],' C:',C[128:146])
