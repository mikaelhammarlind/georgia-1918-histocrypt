#!/usr/bin/env python3
"""Builds the machine-readable files of the HistoCrypt package for the Georgian
delegation telegram of 18 June 1918, and checks them against the ciphertext.
Reads ../groups.json (groups as extracted by ../s0_text.py from the ww1ciphers page).
Footnote digits attached to groups in groups.json (dg2, oz3) are stripped; the
original line layout is taken from src/ww1_georgian.txt (see v4_lines.txt)."""
import json, csv, math
from fractions import Fraction

G = [g[:2] for g in json.load(open('../groups.json'))]
assert len(G) == 155

KEY = {
 'd': {'a':'l','g':'k','i':'o','n':'m','z':'n'},
 'e': {'i':'t','n':'r','z':'s'},
 'o': {'a':'g','z':'i','n':'h'},
 's': {'a':'b','g':'a','i':'e','n':'c','z':'d'},
 't': {'g':'u','i':'z','n':'v'},
}
k = {r+c: v for r, row in KEY.items() for c, v in row.items()}
assert len(k) == 19 and len(set(k.values())) == 19
lat = [k[g] for g in G]
PT = ''.join(lat)

# word segmentation of the final reading (positions 1-based, inclusive)
WORDS = [(1,7,'berlini','ბერლინი','Berlin'),
 (8,15,'tvrameti','თვრამეტი','eighteen'),
 (16,21,'ivnisi','ივნისი','June'),
 (22,30,'aravistan','არავისთან','with anyone'),
 (31,39,'aravitari','არავითარი','any ... whatsoever'),
 (40,52,'kelchekruloba','ხელშეკრულობა','agreement'),
 (53,54,'ar','არ','not'),
 (55,61,'dadvath','დადვათ','conclude (2 pl.)'),
 (62,68,'certili','წერტილი','STOP (lit. point)'),
 (69,74,'tkveni','თქვენი','of you'),
 (75,77,'ara','არა','not'),
 (78,83,'vicith','ვიცით','we know'),
 (84,85,'ra','რა','what (ara ... ra = nothing)'),
 (86,92,'certili','წერტილი','STOP (lit. point)'),
 (93,99,'cnobebi','ცნობები','reports, news'),
 (100,107,'tavtavis','თავ-თავის','each its own'),
 (108,113,'drozed','დროზედ','in time'),
 (114,121,'mogvecit','მოგვეცით','give us'),
 (122,128,'certili','წერტილი','STOP (lit. point)'),
 (129,130,'ak','აქ','here'),
 (131,135,'sakme','საქმე','matter, things'),
 (136,141,'kargat','კარგათ','well'),
 (142,146,'midis','მიდის','goes'),
 (147,155,'tchenkeli','ჩხენკელი','Chkhenkeli')]
GEO = {}
NOTE = {}
for a, b, l, geo, gl in WORDS:
    assert PT[a-1:b] == l, (a, b, PT[a-1:b], l)
    pos = list(range(a, b+1))
    # digraphs: ch = შ, th = თ, tch = ჩ(ხ)
    if l == 'kelchekruloba':
        g = list('ხელ') + ['შ','შ'] + list('ეკრულობა')
        NOTE[a+3] = 'ch = შ (c+h digraph)'
        NOTE[a+4] = 'ch = შ (c+h digraph)'
    elif l in ('dadvath', 'vicith'):
        base = 'დადვა' if l == 'dadvath' else 'ვიცი'
        g = list(base) + ['თ','თ']
        NOTE[b-1] = 'th = თ (t+h digraph)'
        NOTE[b] = 'th = თ (t+h digraph)'
    elif l == 'tchenkeli':
        g = ['ჩ','ჩ','ჩ/ხ'] + list('ენკელი')
        NOTE[a] = 'tch = ჩ; ხ of ჩხ not written separately (INFERENCE)'
        NOTE[a+1] = 'tch = ჩ'
        NOTE[a+2] = 'tch = ჩ; possibly tch = ჩხ (INFERENCE)'
    else:
        g = list(geo.replace('-', ''))
    assert len(g) == len(pos), (l, g)
    for p, x in zip(pos, g):
        GEO[p] = (x, l, geo, gl)
assert len(GEO) == 155

word_of = {}
for a, b, l, geo, gl in WORDS:
    for p in range(a, b+1):
        word_of[p] = (l, geo, gl)

INS = {130: 'inserted by hand (source note 2)', 140: 'inserted by hand (source note 2)'}

with open('alignment.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['position','digram','latin_letter','georgian_letter','word_latin','word_georgian','gloss','note'])
    for p in range(1, 156):
        l, geo, gl = word_of[p]
        notes = [n for n in (NOTE.get(p), INS.get(p)) if n]
        w.writerow([p, G[p-1], lat[p-1], GEO[p][0], l, geo, gl, '; '.join(notes)])

# portal-format alignment: ciphertext | key or operation | plaintext
with open('alignment_portal.txt', 'w', encoding='utf-8') as f:
    for p in range(1, 156):
        f.write(f'{p:03d} | {G[p-1]} = {lat[p-1]} | {lat[p-1]} ({GEO[p][0]})\n')

LINES = [(1,14),(15,30),(31,46),(47,62),(63,78),(79,94),(95,110),(111,126),(127,144),(145,155)]
with open('ciphertext.txt', 'w', encoding='utf-8') as f:
    f.write('# Ciphertext, Georgian delegation telegram No. 36, 18 June 1918.\n')
    f.write('# Source transcription: https://www.ww1ciphers.com/message/paaa-rz201-7309-img289-unidentified\n')
    f.write('# Archival reference: Politisches Archiv des Auswaertigen Amts (PAAA), RZ 201/7309, image 289 (leaf 000216).\n')
    f.write('# Line divisions follow the source transcription (10 lines). Notation:\n')
    f.write('#   {dg} = group inserted by hand (source note 2: fourth group of line 9, dg, position 130)\n')
    f.write('#   {sg} = group inserted by hand (source note 2: fourteenth group of line 9, sg, position 140)\n')
    f.write('#   The source footnote markers 1, 2, 3 are not part of the ciphertext.\n')
    f.write('#   Transcription not checked against the archival image (image not available).\n')
    for i, (a, b) in enumerate(LINES, 1):
        row = []
        for p in range(a, b+1):
            row.append('{' + G[p-1] + '}' if p in INS else G[p-1])
        f.write(f'{i:03d} | ' + ' '.join(row) + '\n')

with open('ciphertext_groups_flat.txt', 'w') as f:
    f.write(' '.join(G) + '\n')

with open('plaintext_latin.txt', 'w', encoding='utf-8') as f:
    f.write(' '.join(w_[2] for w_ in WORDS) + '\n')
with open('plaintext_georgian.txt', 'w', encoding='utf-8') as f:
    f.write('ბერლინი თვრამეტი ივნისი. არავისთან არავითარი ხელშეკრულობა არ დადვათ. წერტილი. თქვენი არა ვიცით რა. წერტილი. ცნობები თავ-თავის დროზედ მოგვეცით. წერტილი. აქ საქმე კარგათ მიდის. ჩხენკელი.\n')
with open('translation_en.txt', 'w', encoding='utf-8') as f:
    f.write('Berlin, 18 June. Do not conclude any agreement whatsoever with anyone. STOP. We know nothing of you. STOP. Send us reports, each in due time. STOP. Here things are going well. Chkhenkeli.\n')

# plaintext in the line order of the ciphertext, for the portal
GEOWORD = {'kelchekruloba':'ხელშეკრულობა','dadvath':'დადვათ','vicith':'ვიცით','tchenkeli':'ჩხენკელი'}
with open('plaintext_portal.txt', 'w', encoding='utf-8') as f:
    f.write('# Proposed plaintext in the line order of the ciphertext. Each line: line | Latin letters as deciphered | Georgian words.\n')
    f.write('# Word divisions and the Georgian rendering are editorial (no word spaces in the ciphertext).\n')
    f.write('# In the Georgian column, digraphs are rendered as one letter (ch = შ, th = თ, tch = ჩ) and თავ-თავის keeps its hyphen.\n')
    for i, (a, b) in enumerate(LINES, 1):
        lat_parts, geo_parts = [], []
        p = a
        while p <= b:
            wa = [w_ for w_ in WORDS if w_[0] <= p <= w_[1]][0]
            e = min(b, wa[1])
            lat_parts.append(PT[p-1:e])
            if p == wa[0] and e == wa[1]:
                geo_parts.append(wa[3])
            else:
                geo_parts.append(wa[3] + ('-' if e < wa[1] else '') if p == wa[0] else '-' + wa[3] + ('-' if e < wa[1] else ''))
            p = e + 1
        f.write(f'{i:03d} | ' + ' '.join(lat_parts) + ' | ' + ' '.join(geo_parts) + '\n')

GEORGIAN_VALUES = {
 'da': 'ლ', 'dg': 'კ / ქ / ხ', 'di': 'ო', 'dn': 'მ', 'dz': 'ნ',
 'ei': 'თ / ტ (ჩ in tch)', 'en': 'რ', 'ez': 'ს',
 'oa': 'გ', 'oz': 'ი', 'on': 'h, used in ch = შ, th = თ, tch = ჩ',
 'sa': 'ბ', 'sg': 'ა', 'si': 'ე', 'sn': 'c, used for წ / ც / შ (ch) / ჩ (tch)', 'sz': 'დ',
 'tg': 'უ', 'ti': 'ზ', 'tn': 'ვ',
}
key = {
 'system': 'Monoalphabetic substitution of single plaintext letters by digrams; equivalent to a 5x5 checkerboard (Polybius square) whose rows are labelled d, e, o, s, t and whose columns are labelled a, g, i, n, z. 19 of the 25 cells occur. No transposition.',
 'rows': ['d','e','o','s','t'],
 'columns': ['a','g','i','n','z'],
 'square': {r: {c: KEY[r].get(c) for c in 'aginz'} for r in 'deost'},
 'unused_cells': ['ea','eg','og','oi','ta','tz'],
 'mapping': {d: {'latin': k[d], 'georgian': GEORGIAN_VALUES[d], 'count': G.count(d)} for d in sorted(k)},
 'plaintext_alphabet': 'Georgian written in Latin letters; c is the letter written by sn and h the letter written by on. Transliteration conventions (ch = შ, tch = ჩ, th = თ, merged k and t sounds) are inferences.',
 'status': 'PROVISIONAL (proposed solution, not confirmed against the archival image or by an original key)',
}
json.dump(key, open('key.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ez/sn split
EZ_S = [20, 27, 107, 131, 146]
sn_pos = [p for p in range(1, 156) if G[p-1] == 'sn']
ez_pos = [p for p in range(1, 156) if G[p-1] == 'ez']
print('ez', ez_pos, 'sn', sn_pos)
print('sn georgian:', [(p, GEO[p][0]) for p in sn_pos])
print('ez georgian:', [(p, GEO[p][0]) for p in ez_pos])
print('on:', [(p, lat[p-1], GEO[p][0], word_of[p][0]) for p in range(1,156) if G[p-1]=='on'])
print(open('plaintext_portal.txt').read())
