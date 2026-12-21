import json
D=json.load(open('data.json'));G=D['G']
for i in range(0,len(G),15): print('%3d '%(i+1)+' '.join(G[i:i+15]))
for pat in ['sn si en ei oz da oz','sg en sg tn oz','oz sg en sg tn']:
    p=pat.split(); L=len(p)
    print(pat, [i+1 for i in range(len(G)-L+1) if G[i:i+L]==p])
