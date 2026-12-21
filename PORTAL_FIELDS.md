# HistoCrypt 2027 portal fields: Georgian delegation telegram, 18 June 1918 (draft)

## 01 Identity and source

Project title: Georgian delegation telegram No. 36, Berlin to Tiflis, 18 June 1918 (PAAA RZ 201/7309, image 289): a checkerboard digram cipher

Primary solver's real name (from account): Mikael Hammarlind

Primary solver's affiliation (from account): Independent researcher

Additional solvers: none.

Source and precise reference: Politisches Archiv des Auswaertigen Amts (Berlin), RZ 201/7309, image 289 (leaf 000216). Telegram No. 36 of the Georgian delegation in Berlin to the President of the Government of the Georgian Republic in Tiflis, 18 June 1918, handed to the German Foreign Office with a French covering letter (image 288, A 26102). Transcription published by ww1ciphers, which lists it as "Not deciphered". The archival image was not available to the solver; the transcription used is the ww1ciphers transcription.

Link to manuscript images: https://www.ww1ciphers.com/message/paaa-rz201-7309-img289-georgian-checkerboard (transcription page; no image of the telegram is shown there). No archival image is included in the repository. Original: PAAA, RZ 201/7309, image 289 (leaf 000216).

References:
ww1ciphers. PAAA RZ 201/7309, image 289. https://www.ww1ciphers.com/message/paaa-rz201-7309-img289-unidentified (retrieved 16 December 2026).
ww1ciphers. Georgian delegation, Berlin-Tiflis 1918, two-letter groups (series page). https://www.ww1ciphers.com/messages/non-german-unidentified/x-georgian-delegation-berlin-tiflis-1918-two-letter-groups
Georgian Wikisource. https://ka.wikisource.org/ (word attestation).
English Wiktionary. https://en.wiktionary.org/ (word lookups).

## 02 Transcription and solution

Ciphertext transcription: contents of `ciphertext.txt` (10 lines; `{dg}` and `{sg}` = groups inserted by hand, source note 2).

Proposed plaintext: contents of `plaintext_portal.txt` (Latin letters as deciphered and Georgian words, in ciphertext line order).

Ciphertext-key-plaintext alignment: contents of `alignment_portal.txt`.

Generated or reconstructed key (Georgian values are the readings of the proposed plaintext; merged sounds noted):
da = l (ლ)
dg = k (კ / ქ / ხ)
di = o (ო)
dn = m (მ)
dz = n (ნ)
ei = t (თ / ტ; ჩ in tch)
en = r (რ)
ez = s (ს)
oa = g (გ)
oz = i (ი)
on = h (in ch = შ, th = თ, tch = ჩ)
sa = b (ბ)
sg = a (ა)
si = e (ე)
sn = c (წ / ც; ch = შ; tch = ჩ)
sz = d (დ)
tg = u (უ)
ti = z (ზ)
tn = v (ვ)
Cells ea, eg, og, oi, ta, tz do not occur [unresolved].
The key as a digram-to-Latin-letter mapping is the solver's result; the Latin-to-Georgian conventions are partly inferred.

Original key or reference (if available): No original key is known to the solver.

## 03 Method and verification

Replicable method description (limit 6,000 characters): see the Method, Key, Result and Uncertainties sections of `README.md`. [Check the character count after editing.]

Artificial Intelligence systems and other tools used:
Own Python and C scripts and simulated-annealing substitution solvers; solver's working computer; used December 2026; default script settings as in the scripts; structural statistics, family simulations, substitution attack, controls and verification; outputs saved in scripts/outputs and reproduced in part by verify.py.
Grok Bot; [version not recorded]; used 16-17 December 2026; settings not recorded; AI assistant for analysis, scripting and documentation; results checked by scripts and by M. Hammarlind.
Anthropic Claude; Anthropic; latest public version; accessed 2026-12-17; settings not recorded; used by the author for a second reading of the Georgian text (segmentation and translation) in two rounds: round 1 proposed sertili = წერტილი (STOP), round 2 proposed the segmentation "tkveni ara visitq ra" and q = h; each proposal checked against the cipher groups by scripts (v1-v9, verify.py).
Google Translate; Google; used December 2026; Georgian to English; word and phrase lookups; compared with corpus attestation.
MyMemory; [provider not recorded]; used December 2026; Georgian to English; word lookups; treated as unreliable where it returned errors.
Wiktionary; Wikimedia Foundation; used December 2026; word lookups.

Public or permanent project repository: https://github.com/mikaelhammarlind-spec/georgia-1918-histocrypt

Analysis of unresolved or ambiguous parts:
U-01 | whole text | transcription not checked against the archival image | transcription errors cannot be excluded.
U-02 | positions 40, 46, 70, 130, 133, 136, 152 (dg = k) | one cell for კ, ქ and ხ | Georgian letter chosen from the word, not from the cipher.
U-03 | ei = t positions | one cell for თ and ტ | Georgian letter chosen from the word.
U-04 | positions 8, 28, 36, 69, 100, 103, 121, 141 | თ written t, but th in dadvath (60-61) and vicith (82-83) | spelling convention inconsistent.
U-05 | positions 40-52 and 55-61 | ხელშეკრულობა and დადვათ not attested in ka.wikisource | meaning relies on context and translation tools.
U-06 | positions 147-149, tchenkeli | ხ of ჩხენკელი not written separately if tch = ჩ | transliteration convention is an inference.
U-07 | unused cells ea, eg, og, oi, ta, tz | values unknown | no effect on this text; relevant for other messages.
U-08 | positions 62, 86, 122 | use of წერტილი as telegraphic STOP not attested | reading supported by repetition and position.

Additional notes (optional): The source page listed the message as undeciphered on 16 December 2026. Update 17 December 2026: the ww1ciphers page now lists the message under "Georgian two-letter checkerboard (1918)" as "Modern decryption by Mikael Hammarlind, December 2026", with the same key, Latin plaintext, Georgian text and English translation as in this package. Current URL: https://www.ww1ciphers.com/message/paaa-rz201-7309-img289-georgian-checkerboard (the earlier URL redirects there). The page shows no image of the telegram.

## Declarations
Author declaration, publication permission and consent to internal AI-assisted pre-review: to be confirmed by the solver in the portal.
