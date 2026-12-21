#!/usr/bin/env python3
"""Standalone verification for the proposed solution of the Georgian delegation
telegram of 18 June 1918 (PAAA RZ 201/7309, image 289).

Usage:  python3 verify.py
Reads, from the directory of this script:
  ciphertext.txt      line-based transcription (lines starting with '#' are comments)
  key.json            reconstructed key
  alignment.csv       position-by-position alignment incl. the Georgian reading
  plaintext_latin.txt proposed Latin plaintext with word divisions
Only the Python standard library is used.

Checks:
  1. the key deciphers the ciphertext to plaintext_latin.txt
  2. alignment.csv agrees with key and ciphertext at every position
  3. every digram has its first letter in {d,e,o,s,t} and its second in {a,g,i,n,z}
  4. the ez / sn split: ez is read as Georgian ს, sn as წ, ც, შ or ჩ
     p = 1 / C(13,5), the probability that 5 of the 13 ez/sn positions chosen
     at random are exactly the 5 ez positions
  5. on = h positions, the repeated STOP string, the hand-inserted groups
"""
import csv, json, os, re, sys
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
def path(n): return os.path.join(HERE, n)

ok = True
def check(cond, msg):
    global ok
    print(('PASS ' if cond else 'FAIL ') + msg)
    ok = ok and bool(cond)

# ciphertext
G, lines = [], []
for line in open(path('ciphertext.txt'), encoding='utf-8'):
    if line.startswith('#') or not line.strip():
        continue
    body = line.split('|', 1)[1]
    groups = [g.strip('{}') for g in body.split()]
    lines.append(groups)
    G += groups
print(f'ciphertext: {len(G)} groups in {len(lines)} lines')
check(len(G) == 155, '155 groups')

# key
key = json.load(open(path('key.json'), encoding='utf-8'))
k = {d: v['latin'] for d, v in key['mapping'].items()}
sq = {r + c: v for r, row in key['square'].items() for c, v in row.items() if v}
check(sq == k, 'square and mapping in key.json agree')
check(len(k) == 19 and len(set(k.values())) == 19, '19 digrams map to 19 distinct Latin letters')
check(all(g in k for g in G), 'every ciphertext group is in the key')

lat = [k[g] for g in G]
pt = ''.join(lat)
ref = open(path('plaintext_latin.txt'), encoding='utf-8').read().strip()
check(pt == ref.replace(' ', ''), 'deciphered text equals plaintext_latin.txt (ignoring spaces)')
print('plaintext:', ref)

# alignment
rows = list(csv.DictReader(open(path('alignment.csv'), encoding='utf-8')))
check(len(rows) == 155, 'alignment has 155 rows')
check(all(int(r['position']) == i and r['digram'] == G[i-1] and r['latin_letter'] == lat[i-1]
          for i, r in enumerate(rows, 1)), 'alignment agrees with ciphertext and key')

# checkerboard property
split = [g[0] in 'deost' and g[1] in 'aginz' for g in G]
check(all(split), f'checkerboard property holds for {sum(split)} of {len(G)} groups')

# ez / sn split according to the Georgian reading in alignment.csv
geo = {int(r['position']): r['georgian_letter'] for r in rows}
ez = [p for p in range(1, 156) if G[p-1] == 'ez']
sn = [p for p in range(1, 156) if G[p-1] == 'sn']
ez_s = [p for p in ez if geo[p] == 'ს']
other = set('წცშჩ')
sn_o = [p for p in sn if geo[p] in other]
print('ez positions:', [(p, geo[p]) for p in ez])
print('sn positions:', [(p, geo[p]) for p in sn])
check(len(ez_s) == len(ez) == 5, f'ez read as ს in {len(ez_s)} of {len(ez)} positions')
check(len(sn_o) == len(sn) == 8, f'sn read as წ/ც/შ/ჩ in {len(sn_o)} of {len(sn)} positions')
n, m = len(ez) + len(sn), len(ez)
p = 1 / comb(n, m)
print(f'p = 1 / C({n},{m}) = 1/{comb(n, m)} = {p:.6f}')
check(comb(n, m) == 1287, 'C(13,5) = 1287')

# on = h
on = [i for i in range(1, 156) if G[i-1] == 'on']
print('on positions:', on, 'letters:', [lat[i-1] for i in on])
check(on == [44, 61, 83, 149] and all(lat[i-1] == 'h' for i in on), 'on occurs at 44, 61, 83, 149 and deciphers to h')

# STOP string
stop = 'sn si en ei oz da oz'.split()
stops = [i for i in range(1, 156 - len(stop) + 2) if G[i-1:i-1+len(stop)] == stop]
print('STOP string positions:', stops, '->', [pt[i-1:i+6] for i in stops])
check(stops == [62, 86, 122] and all(pt[i-1:i+6] == 'certili' for i in stops), 'STOP string at 62, 86, 122 reads certili')

# hand-inserted groups
print('position 130:', G[129], '->', lat[129], '; position 140:', G[139], '->', lat[139])
check((G[129], lat[129]) == ('dg', 'k') and pt[128:130] == 'ak', 'hand-inserted group 130 (dg) reads k in ak = აქ')
check((G[139], lat[139]) == ('sg', 'a') and pt[135:141] == 'kargat', 'hand-inserted group 140 (sg) reads a in kargat = კარგათ')

print('ALL CHECKS PASSED' if ok else 'SOME CHECKS FAILED')
sys.exit(0 if ok else 1)
