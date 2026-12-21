# Bygger 4-gram-modeller (log10 sannolikhet per 4-gram, add-k floor) for fr, en, de, ru_lat, ka_lat
import numpy as np, json
A='abcdefghijklmnopqrstuvwxyz'
out={}
for lang in ['fr','en','de','ru_lat','ka_lat']:
    t=open(f'corpus/clean_{lang}.txt').read()
    x=np.frombuffer(t.encode(),dtype=np.uint8).astype(np.int64)-97
    k=x[:-3]*17576+x[1:-2]*676+x[2:-1]*26+x[3:]
    cnt=np.bincount(k,minlength=456976).astype(np.float64)
    tot=cnt.sum()
    q=np.log10((cnt+0.01)/(tot+0.01*456976))
    q.astype(np.float32).tofile(f'q4_{lang}.bin')
    out[lang]=dict(chars=len(t),tetragrams=int(tot),distinct=int((cnt>0).sum()))
    # referens: poang for riktig text och blandad text, fonster 155
    rng=np.random.default_rng(2); real=[];shuf=[]
    for _ in range(300):
        i=rng.integers(0,len(x)-155); w=x[i:i+155]
        kk=w[:-3]*17576+w[1:-2]*676+w[2:-1]*26+w[3:]; real.append(q[kk].mean())
        ws=rng.permutation(w); kk=ws[:-3]*17576+ws[1:-2]*676+ws[2:-1]*26+ws[3:]; shuf.append(q[kk].mean())
    out[lang].update(real_mean=float(np.mean(real)),real_p5=float(np.percentile(real,5)),shuf_mean=float(np.mean(shuf)),shuf_p95=float(np.percentile(shuf,95)))
    print(lang, {a:(round(b,3) if isinstance(b,float) else b) for a,b in out[lang].items()})
json.dump(out,open('s3_models.json','w'),indent=1)
