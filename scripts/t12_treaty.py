# Avstand mellan kelsqekruloba i olika konventioner (inkl k=ხ) och ხელშეკრულება / ხელშეკრულობა
import itertools
exec(open('t4_items.py').read().split("items=[]")[0])
def lev(a,b):
    d=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        prev=d[0]; d[0]=i
        for j,cb in enumerate(b,1):
            cur=d[j]; d[j]=min(d[j]+1,d[j-1]+1,prev+(ca!=cb)); prev=cur
    return d[-1]
seg=A[39:52]
print('segment',seg)
for s_ in 'სშ':
  for q in 'ყხ':
    for k in 'კქხ':
        opt={'s':s_,'ts':'ც','q':q,'h':'ჰ','k':k,'t':'თ'}
        g=conv(seg,opt)
        print(f's={s_} q={q} k={k}: {g}  avstand till ხელშეკრულება {lev(g,"ხელშეკრულება")}  till ხელშეკრულობა {lev(g,"ხელშეკრულობა")}')
# om sq vore ett tecken? testa att ta bort q
for k in 'კხ':
    g=conv(seg,{'s':'შ','ts':'ც','q':'','h':'ჰ','k':k,'t':'თ'})
    print('q borttaget, k=',k,g, 'avstand', lev(g,'ხელშეკრულება'))
