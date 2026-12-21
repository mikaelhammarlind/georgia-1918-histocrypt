# Georgian delegation telegram No. 36, Berlin to Tiflis, 18 June 1918: proposed decipherment

Prepared 17 December 2026 for the HistoCrypt 2027 cipher-solutions portal (https://ciphersolutions.histocrypt.org/).
Human solver: Mikael Hammarlind (affiliation: Independent researcher).
Status of the proposed solution: PROVISIONAL. Nothing in this package has been submitted or uploaded. Repository: https://github.com/mikaelhammarlind-spec/georgia-1918-histocrypt

## Source

- Transcription: ww1ciphers, https://www.ww1ciphers.com/message/paaa-rz201-7309-img289-unidentified (retrieved 16 December 2026; current URL https://www.ww1ciphers.com/message/paaa-rz201-7309-img289-georgian-checkerboard). The page lists the message as "Not deciphered", "Cipher not identified".
- Archive: Politisches Archiv des Auswaertigen Amts (PAAA), RZ 201/7309, image 289 (leaf 000216).
- Clear header: "Tiflis. N 36 Monsieur le President du Gouvernement de la Republique Georgienne."
- Context given on the source page: handed to the German Foreign Office with a French letter from the secretary of the delegation, Berlin, 18 June 1918 (image 288, A 26102); handed in on behalf of the minister Akaki Chkhenkeli. To be forwarded via Sebastopol to Count Schulenburg in Tiflis for Prime Minister Ramishvili.
- 155 two-letter groups in 10 lines. Source note 2: groups 130 (dg) and 140 (sg) are inserted by hand. Source note 3: the first letter of every group is d, e, o, s or t and the second a, g, i, n or z.
- The archival image was not available, so the transcription has not been checked against the original.

## Method

1. Transcription extracted from the saved source page (`scripts/s0_text.py`). Structural statistics (`s1_stats.py`, `s1b_repeats.py`): 19 distinct digrams, odd letters only d/e/o/s/t, even letters only a/g/i/n/z.
2. Family diagnosis (`s28_families.py`): Playfair, two-square, four-square and bifid were each simulated 300 times on Georgian text of 155 letters with random squares. None produced the observed split in any run (0 of 300 each), whereas the cipher has it in 155 of 155 groups. These families are therefore rejected. A checkerboard (Polybius square) substitution fits the structure.
3. Language and substitution attack: simulated-annealing substitution solvers with 4-gram models (`s3_models.py`, `s4_validate.py`, `s5_real_subst.py`, C solvers in `scripts/*.c`). Georgian in Latin letters scored best. Word coverage against shuffled controls (`s20_controls.py`): 0.200 of characters covered by Georgian dictionary words, control maximum 0.110. Columnar transposition of the digrams on top of the substitution, widths 2-9, scored worse than no transposition (`s26_tp_check.py`, `s27_tp_real.py`).
4. The first injective solution left several passages unreadable, including the string read as `sertili`, repeated three times, and the ending `tsqenkeli`.
5. Georgian word lookups with Google Translate, MyMemory and Wiktionary, and corpus checks against ka.wikisource (`t*.py`, `v5_corpus.py`, `v6_old.py`, `v7_ws.py`).
6. External reading rounds: the user consulted Claude (Anthropic). Round 1 proposed that `sertili` is წერტილი, "point", used as the telegraphic STOP. Round 2 proposed the segmentation `tkveni ara visitq ra` ("we know nothing of you") and that q stands for Latin h (sq = sh = შ, tq = th = თ, tsq = ჩხ).
7. Verification against the cipher groups (`v1`-`v9`, and `verify.py`): with the Latin letters c (for the group sn) and h (for the group on), the key becomes fully one-to-one, 19 digrams to 19 letters, with no homophones. The two groups previously both read as s separate cleanly: ez is read as Georgian ს in 5 of 5 positions, sn as წ, ც, შ or ჩ in 8 of 8 positions. If 5 of the 13 ez/sn positions were chosen at random, the probability that they are exactly the 5 ez positions is 1/C(13,5) = 1/1287 = 0.000777.

## Key

5x5 checkerboard, rows d, e, o, s, t and columns a, g, i, n, z (see `key.json`):

|   | a | g | i | n | z |
|---|---|---|---|---|---|
| d | l | k | o | m | n |
| e | - | - | t | r | s |
| o | g | - | - | h | i |
| s | b | a | e | c | d |
| t | - | u | z | v | - |

Unused cells: ea, eg, og, oi, ta, tz.

## Result

Latin plaintext as deciphered (`plaintext_latin.txt`):

    berlini tvrameti ivnisi aravistan aravitari kelchekruloba ar dadvath certili tkveni ara vicith ra certili cnobebi tavtavis drozed mogvecit certili ak sakme kargat midis tchenkeli

Georgian (`plaintext_georgian.txt`):

    ბერლინი თვრამეტი ივნისი. არავისთან არავითარი ხელშეკრულობა არ დადვათ. წერტილი. თქვენი არა ვიცით რა. წერტილი. ცნობები თავ-თავის დროზედ მოგვეცით. წერტილი. აქ საქმე კარგათ მიდის. ჩხენკელი.

English (`translation_en.txt`):

    Berlin, 18 June. Do not conclude any agreement whatsoever with anyone. STOP. We know nothing of you. STOP. Send us reports, each in due time. STOP. Here things are going well. Chkhenkeli.

Supporting observations (all reproduced by `verify.py`):

- ez/sn split as above, p = 0.000777.
- on = h at positions 44 (ch in kelchekruloba), 61 (th in dadvath), 83 (th in vicith) and 149 (tch in tchenkeli).
- The repeated string sn si en ei oz da oz starts at positions 62, 86 and 122 and reads certili = წერტილი.
- The hand-inserted groups fit: position 130 (dg) = k in ak = აქ, position 140 (sg) = a in kargat = კარგათ.
- "Berlin, 18 June" matches the date in the source metadata, and the signature Chkhenkeli matches the minister named on the source page.
- Inference: c and h combine as ch = შ and tch = ჩ, which looks like French-style transliteration; the covering letter was in French.

## Publication status

- Update 17 December 2026: the ww1ciphers page now lists the message under "Georgian two-letter checkerboard (1918)" as "Modern decryption by Mikael Hammarlind, December 2026", with the same key, Latin plaintext, Georgian text and English translation as in this package. Current URL: https://www.ww1ciphers.com/message/paaa-rz201-7309-img289-georgian-checkerboard (the earlier URL redirects there). The page shows no image of the telegram.
- The page shows no image of the telegram, and the archival image has not been obtained, so the transcription is still unchecked against the original.

## What is not included, and why

- **No archival image.** No image of the telegram is included or linked. The original is Politisches Archiv des Auswaertigen Amts, RZ 201/7309, image 289 (leaf 000216). The transcription used is the one published at https://www.ww1ciphers.com/message/paaa-rz201-7309-img289-georgian-checkerboard. No image was obtained from PAAA, so the transcription has not been checked against the original.
- **Saved ww1ciphers pages are excluded.** The analysis used local copies of the ww1ciphers pages (retrieved 16 December 2026). They are left out because the site's terms (https://www.ww1ciphers.com/terms) reserve republication of its protected material. The pages are: https://www.ww1ciphers.com/message/paaa-rz201-7309-img289-georgian-checkerboard (formerly .../paaa-rz201-7309-img289-unidentified), https://www.ww1ciphers.com/messages/non-german-unidentified/x-georgian-delegation-berlin-tiflis-1918-two-letter-groups, https://www.ww1ciphers.com/collection/unidentified-georgian and https://www.ww1ciphers.com/messages/undeciphered. The ciphertext needed for verification is in `ciphertext.txt` and `scripts/groups.json`.
- **External text corpora are excluded** (about 12 MB of third-party texts under their own licences): Georgian and Russian texts sampled from https://ka.wikisource.org/ and https://ru.wikisource.org/, and French, English and German texts from the solver's earlier working corpora. Saved outputs of every script are in `scripts/outputs/`, so results can be inspected without rerunning.

## Running the scripts

- `verify.py` needs only the files in the repository root and the Python 3 standard library.
- Scripts that read `scripts/corpus/` or the 4-gram models `q4_*.bin` (among them `common.py`, `s2_lang.py`, `s3_models.py`, `s8_kafreq.py`, `s9_segment.py`, `s9b_words.py`, `s13_cells.py`, several `c*` and `t*` scripts, `v5_corpus.py` and `v6_old.py`) need the corpora to be rebuilt first. `s2_lang.py` builds `corpus/clean_*.txt` from the Wikisource texts and from French, English and German texts at paths on the solver's machine; `s3_models.py` then builds `q4_*.bin`.
- `s0_text.py` and `v4_lines.py` read `src/ww1_georgian.html`, a saved copy of the ww1ciphers page that is not included. Their outputs are in `scripts/groups.json` and `scripts/outputs/v4_lines.txt`.
- `build_package.py` reads `../groups.json` from the original working folder; `scripts/groups.json` is the same file.
- The C solvers compile with `gcc -O2 -o subst subst.c -lm` (likewise `subst_fixed`, `subst_hom`, `tp`).
- The analysis logic of the scripts has not been changed for this repository.

## Uncertainties

- One cell stands for all k sounds (კ, ქ, ხ), and one cell for both t sounds (თ, ტ).
- th is inconsistent: თ is written th in dadvath and vicith, but t elsewhere (tvrameti, aravistan, tkveni, kargat).
- ხელშეკრულობა and დადვათ gave 0 hits in the local ka.wikisource extract and in a search of all of ka.wikisource. The use of წერტილი as STOP in Georgian telegrams was not attested.
- In tchenkeli the ხ of ჩხენკელი is not written separately if tch stands only for ჩ.
- The transcription has not been checked against the archival image.
- Word divisions and the English translation are editorial.

## AI systems and tools

- Own Python and C scripts and substitution solvers (in `scripts/`), run on the working computer.
- Grok Bot, AI assistant used for the analysis, scripting and documentation.
- Anthropic Claude, latest public version, accessed 2026-12-17, used by the author for a second reading of the Georgian text (segmentation and translation, two rounds; see Method, step 6), which was then verified by scripts.
- Google Translate, MyMemory and Wiktionary, used for word lookups.
- ka.wikisource corpus and search, used for word attestation.

## Files

- `ciphertext.txt`: transcription with the source line divisions; `{dg}` and `{sg}` mark the hand-inserted groups.
- `ciphertext_groups_flat.txt`: the 155 groups on one line.
- `key.json`: checkerboard and mapping with counts.
- `alignment.csv`: position, digram, Latin letter, Georgian letter, word, gloss, note.
- `alignment_portal.txt`: portal format `position | digram = Latin letter | Latin letter (Georgian)`.
- `plaintext_latin.txt`, `plaintext_georgian.txt`, `translation_en.txt`, `plaintext_portal.txt` (plaintext in ciphertext line order).
- `verify.py`: standalone check (Python 3 standard library only).
- `build_package.py`: builds the machine-readable files from `../groups.json` (needs the working folder).
- `scripts/`: analysis scripts, C solvers, saved outputs (`scripts/outputs/`) and lookup results (`scripts/tr/`). Run from `scripts/`; compile the C solvers with `gcc -O2 -o subst subst.c -lm` (likewise for the others). `s3_models.py` rebuilds the `q4_*.bin` models. `s0_text.py` and `v4_lines.py` read `src/ww1_georgian.html`, which is not included (see above).
- `SHA256SUMS`: checksums of all files.
- `REPORT_worklog_sv.md`: working report in Swedish, including earlier superseded readings.
- `PORTAL_FIELDS.md`: portal fields with draft content. `CHECKLISTA_sv.md`: what is still missing.

## References

- ww1ciphers, "PAAA RZ 201/7309, image 289": https://www.ww1ciphers.com/message/paaa-rz201-7309-img289-unidentified
- ww1ciphers, series page: https://www.ww1ciphers.com/messages/non-german-unidentified/x-georgian-delegation-berlin-tiflis-1918-two-letter-groups
- ww1ciphers, collection "Georgian": https://www.ww1ciphers.com/collection/unidentified-georgian
- Georgian Wikisource: https://ka.wikisource.org/
- English Wiktionary: https://en.wiktionary.org/
