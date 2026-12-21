import numpy as np, subprocess, random, time, json
A='abcdefghijklmnopqrstuvwxyz'
def load_ct(which='G'):
    G=json.load(open('data.json'))[which]
    syms=sorted(set(G)); m={s:i for i,s in enumerate(syms)}
    return [m[g] for g in G], syms
def run_subst(lang, seq, iters=6000, restarts=8, seed=1):
    inp=' '.join(map(str,seq))+'\n'
    r=subprocess.run(['./subst',f'q4_{lang}.bin',str(len(seq)),str(iters),str(restarts),str(seed)],input=inp,capture_output=True,text=True)
    sc,rest=r.stdout.split(' ',1)
    pt,key=rest.split(' | key ')
    return float(sc), pt.strip(), key.strip()
def corpus(lang): return open(f'corpus/clean_{lang}.txt').read()
def window(txt,L,rng): 
    i=rng.randrange(len(txt)-L); return txt[i:i+L]
def enc_subst(pt,rng):
    letters=sorted(set(pt)); perm=list(range(len(letters))); rng.shuffle(perm)
    # symbol = slumpmassigt unikt index
    syms=list(range(25)); rng.shuffle(syms)
    m={c:syms[i] for i,c in enumerate(letters)}
    return [m[c] for c in pt]
def acc(a,b): return sum(x==y for x,y in zip(a,b))/len(a)
