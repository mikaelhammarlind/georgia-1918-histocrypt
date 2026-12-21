# Georgiska delegationen i Berlin till Georgiens regering, 18 juni 1918: digramchiffer

Rapport, 16 december 2026. Alla siffror kommer från skripten s0-s29 i den här mappen, och utdata ligger i motsvarande .txt/.json. Katalogerna decode_candidates_1122 och easy_cipher_candidates_3 har bara lästs. de-crypt.org har inte använts. Inget har skickats eller publicerats.

Etiketter: SÄKER, PROVISORISK, FALSIFIERAD, OTILLRÄCKLIG. Slutsatser som inte är direkt mätta märks INFERENS.

## Sammanfattning

- **Status i källan:** ww1ciphers anger "Not deciphered" och "Cipher not identified". Meddelandet finns kvar på listan över odechiffrerade (835 unika meddelandelänkar, hämtad 16 dec 2026). SÄKER som uppgift om källans status.
- **Resultat:** chiffret är med stor sannolikhet en enkel substitution där varje digram står för en bokstav i **georgiska skriven med latinska bokstäver**. Attacken gav en delvis läsbar text som börjar `berlinit...` och innehåller georgiska ord som `aravitari`, `tkveni`, `aravisi`, `droze` och `kargat`. PROVISORISK.
- Texten är **inte** helt läst. Flera ställen ger inga georgiska ord, till exempel den tre gånger upprepade strängen `sertili`, och poängen ligger under riktig georgisk text. Den fullständiga läsningen är OTILLRÄCKLIG.
- Playfair, tvåkvadrat, fyrkvadrat och bifid är FALSIFIERADE. Kolumntransposition av digramenheterna med bredd 2-9 ovanpå substitutionen ger sämre poäng än ingen transposition och är FALSIFIERAD för dessa bredder.

## 1. Källa och text

Källor, alla hämtade 16 dec 2026:
- https://www.ww1ciphers.com/message/paaa-rz201-7309-img289-unidentified (sparad som src/ww1_georgian.html, identisk med kopian i easy_cipher_candidates_3)
- https://www.ww1ciphers.com/messages/non-german-unidentified/x-georgian-delegation-berlin-tiflis-1918-two-letter-groups (seriesidan)
- https://www.ww1ciphers.com/collection/unidentified-georgian (samlingen har 1 meddelande, 1 odechiffrerat)
- https://www.ww1ciphers.com/messages/undeciphered

Arkiv: PAAA, RZ 201/7309, bild 289 (blad 000216).

Rubrik i klartext: "Tiflis. N 36 Monsieur le Président du Gouvernement de la République Géorgienne."

Chiffertexten (s0_text.py, ciphertext_groups.txt), 155 grupper:

```
sa si en da oz dz oz ei tn en sg dn si ei
oz oz tn dz oz ez oz sg en sg tn oz ez ei sg dz
sg en sg tn oz ei sg en oz dg si da sn on si dg
en tg da di sa sg sg en sz sg sz tn sg ei on sn
si en ei oz da oz ei dg tn si dz oz sg en sg tn
oz sn oz ei on en sg sn si en ei oz da oz sn dz
di sa si sa oz ei sg tn ei sg tn oz ez sz en di
ti si sz dn di oa tn si sn oz ei sn si en ei oz
da oz sg dg ez sg dg dn si dg sg en oa sg ei dn oz sz
oz ez ei sn on si dz dg si da oz.
```

Kontext enligt källsidans noter:
- Telegrammet lämnades till Auswärtiges Amt med ett franskt brev från delegationens sekreterare, Berlin 18 juni 1918 (bild 288, A 26102).
- Utkastet på brevet, daterat 19 juni, säger att telegrammet ska skickas med Hughes-telegraf till Sebastopol och därifrån med radio till greve Schulenburg i Tiflis, för premiärminister Ramisjvili, och då chiffreras om med ett av Schulenburgs chiffer.
- Seriesidan säger att telegrammet lämnades på uppdrag av ministern Akaki Chkhenkeli.
- Not 2: "The fourth group of this line, dg, and the fourteenth, sg, are inserted by hand." Raden är den näst sista chifferraden. Där är grupp 4 `dg` (grupp 130 totalt) och grupp 14 `sg` (grupp 140 totalt). Båda står alltså kvar i texten som inskott. Jag testade även varianten utan dem (153 grupper).
- Not 3: första bokstaven i varje grupp är d, e, o, s eller t och den andra a, g, i, n eller z.
- Ingen bild finns länkad på sidan, så transkriptionen har inte kunnat kontrolleras mot originalet: OTILLRÄCKLIG.
- **Klartext, crib eller löst syskonmeddelande:** inget hittat. Samlingen har bara detta ena georgiska meddelande. Webbsökningar på engelska, tyska och georgiska gav ingen lösning. Rubriken på franska är klartext men ingår inte i chiffret.

## 2. Struktur (s1_stats.py, s1b_repeats.py)

- 155 grupper, 310 bokstäver, jämnt antal.
- 10 olika bokstäver: a, d, e, g, i, n, o, s, t, z.
- Udda positioner i bokstavsströmmen använder bara d, e, o, s, t. Jämna positioner använder bara a, g, i, n, z. De två mängderna är disjunkta.
- Digram med dubblerad bokstav: 0.
- 19 olika digram av 25 möjliga. Saknas: ea, eg, og, oi, ta, tz.
- Vanligaste digram: oz 24, sg 20, ei 15, si 14, en 14, tn 10, sn 8.
- IC för bokstäverna 0,1105. IC för digramsekvensen 0,0778 (slump 1/25 = 0,0400). Varianten med 153 grupper: 0,0777.
- Långa upprepningar: `sn si en ei oz da oz` (7 digram) på position 62, 86 och 122. `sg en sg tn oz` på position 22, 31 och 75.

### Familjediagnos (s28_families.py)

Jag simulerade varje familj 300 gånger på georgisk text om 155 bokstäver med slumpade rutor och mätte hur ofta alla digram har första bokstaven i {d,e,o,s,t} och andra i {a,g,i,n,z}.

| Familj | andel digram i den uppdelningen | högsta antal av ca 77-78 | körningar där alla digram passar |
|---|---|---|---|
| Playfair | 0,0455 | 13 | 0 av 300 |
| Tvåkvadrat | 0,0617 | 14 | 0 av 300 |
| Fyrkvadrat | 0,0393 | 11 | 0 av 300 |
| Bifid, period 5 | 0,0506 | 10 | 0 av 300 |
| Bifid, period 7 | 0,0517 | 9 | 0 av 300 |
| Bifid, period 155 | 0,0470 | 12 | 0 av 300 |
| Chiffret | 1,0000 (155 av 155) | 155 | - |

- Playfair, tvåkvadrat, fyrkvadrat och bifid: FALSIFIERADE. Dessa familjer skriver chiffertexten med bokstäver ur samma alfabet i båda positionerna.
- Egenskapen stämmer däremot med en schackbrädesersättning (Polybios-ruta) där raderna heter d, e, o, s, t och kolumnerna a, g, i, n, z, utan efterföljande transposition av enskilda bokstäver. PROVISORISK som systembeskrivning.
- En transposition av hela digram som enheter skulle bevara egenskapen och kan inte uteslutas av strukturen ensam. Se avsnitt 4.

### Språk (s2_lang.py, s8_kafreq.py)

IC för digramsekvensen är 0,0778. Medel-IC för fönster om 155 tecken: franska 0,0775, tyska 0,0725, georgiska i latinsk skrift 0,0719, engelska 0,0666, ryska i latinsk skrift 0,0645, ryska med kyrilliska 0,0561, georgiska med mchedruli 0,0712.

Antal olika bokstäver i fönster om 155: andel fönster med högst 19 olika är 0,282 för franska, 0,270 för georgiska i latinsk skrift, 0,120 för tyska, 0,055 för ryska i latinsk skrift och 0,000 för ryska med kyrilliska och georgiska med mchedruli. Chiffret har 19 olika digram.

Georgiska med mchedruli och ryska med kyrilliska har fler än 25 bokstäver och får aldrig så få som 19 olika i 155 tecken. De passar alltså inte med ett digram per bokstav i eget alfabet. INFERENS: om språket är georgiska eller ryska är det skrivet med latinska bokstäver.

## 3. Attack: enkel substitution av digram till bokstav (s3-s5, s20)

Metod: simulerad härdning på 4-gram. Varje digram mappas injektivt till en latinsk bokstav. Modeller byggdes för franska, engelska, tyska, ryska i latinsk skrift och georgiska i latinsk skrift (s3_models.py). Georgiska och ryska kommer från slumpade sidor på ka.wikisource.org och ru.wikisource.org.

**Validering (s4_validate.py):** 6 syntetiska enkla substitutioner om 155 tecken per språk löstes med 0,987-1,000 rätt bokstäver. Blandade kontroller gav poäng mellan -5,3 och -6,0. Riktig text ligger på cirka -3,9 till -4,3. Metoden fungerar alltså.

**Verkligt chiffer (s5_real_subst.py), 155 grupper:**

| Språk | poäng | blandade kontroller, medel | blandade kontroller, max | riktig text, medel |
|---|---|---|---|---|
| georgiska, latinsk skrift | -4,549 | -5,260 | -5,144 | -4,063 |
| ryska, latinsk skrift | -4,694 | -5,277 | -5,082 | -4,115 |
| engelska | -4,924 | -5,461 | -5,311 | -4,079 |
| franska | -5,012 | -5,508 | -5,372 | -3,924 |
| tyska | -5,186 | -5,561 | -5,401 | -3,881 |

Varianten med 153 grupper ger nästan samma sak, bäst georgiska -4,553.

Georgiska ger klart bäst poäng. Den ligger över alla blandade kontroller men under riktig georgisk text (cirka -4,06). Det tyder på en delvis riktig, men inte helt riktig, lösning.

**Bästa georgiska lösning (s6_mapping.py):**

```
berlinitvrahetiivnimiaravimtanaravitarikelsqekrulobaardadvatqs
ertilitkveniaravisitqrasertilisnobebitavtavimdrozedhogvesitser
tiliakmakhekargathidimtsqenkeli
```

Nyckel (digram = bokstav): da=l dg=k di=o dn=h dz=n ei=t en=r ez=m oa=g on=q oz=i sa=b sg=a si=e sn=s sz=d tg=u ti=z tn=v.

Läsbara delar (ord som finns i den georgiska ordlistan från Wikisource, s9b_words.py, s18_fuzzy.py):
- `berlini` i början, alltså Berlin på georgiska.
- `aravitari` (position 31), `tkveni` (69), `aravisi` (75), `droze` (108), `karga`/`kargat` (136, nära `kargad`).
- Nära ord med ett fel: `aravim` nära `aravin`, `sitqra` nära `sitqva`, `snobebi` nära `tsnobebi`, `kargat` nära `kargad`.
- Inte förklarat: `sertili` (position 62, 86 och 122, den upprepade 7-gruppen) och `tsertili` (121). Strängen `ertil` finns inte i något ord i korpusen. Inte heller slutet `...tsqenkeli` är förklarat.

**Kontroll av ordträffarna (s20_controls.py):** andelen tecken som täcks av georgiska ordlistord på minst 5 bokstäver är 0,200 för den verkliga lösningen. För 12 blandade digramsekvenser är medel 0,023 och max 0,071. För 12 slumpsekvenser med samma digramfördelning är medel 0,023 och max 0,110. Ordträffarna är alltså inte slump.

Bedömning:
- Chiffret är en enkel substitution av digram till bokstäver i georgiska med latinsk skrift: PROVISORISK.
- Den föreslagna nyckeln är i huvudsak riktig men inte helt: PROVISORISK. De vanliga digramen oz=i, sg=a, si=e, en=r, ei=t ger de läsbara orden.
- De sällsynta digramen är osäkra. Känslighetstestet (s15_sens.py) visar att ez, dn, on och dg kan bytas mot andra bokstäver med liten eller positiv poängändring, eftersom injektiviteten tvingar dem.
- Fullständig klartext: OTILLRÄCKLIG. Jag ger ingen sammanhängande översättning.

Andra försök som inte hjälpte:
- Homofon substitution, där flera digram får bli samma bokstav (s16_hom.py), urartar till text med bara några få bokstäver. Ingen läsbar text.
- Att stryka en grupp i taget i området 127-144 (s21_variants.py) gav ingen klart bättre läsning. Att stryka grupp 130 gav -4,570 och att stryka grupp 139 gav -4,512, mot -4,549 för hela texten.

## 4. Transposition av digramenheterna ovanpå substitutionen (s26, s27)

- Validering (s26_tp_check.py): syntetisk substitution plus kolumntransposition löstes helt vid bredd 7 (träffandel 1,000) men bara delvis vid bredd 5 (0,632). Metoden är alltså inte helt tillförlitlig.
- Verkligt chiffer (s27_tp_real.py): bästa poäng per bredd var -5,414 (2), -5,404 (3), -5,255 (4), -5,040 (5), -5,120 (6), -5,101 (7), -4,884 (8) och -4,943 (9). Alla är sämre än utan transposition (-4,549). Ingen läsbar text.
- Kolumntransposition av digramen med bredd 2-9: FALSIFIERAD, med förbehållet att valideringen vid bredd 5 var svag. Andra transpositioner: OTILLRÄCKLIG.

## 5. Vad som återstår

- De olästa ställena kan bero på en annan latinsk stavning av georgiska än korpusens, på förkortningar, på fel i transkriptionen eller på att några digram står för annat än en bokstav. INFERENS, inte avgjort.
- Sex celler i rutan saknas i texten (ea, eg, og, oi, ta, tz). De kan vara sällsynta bokstäver eller tecken. OTILLRÄCKLIG.

Realistiska nästa steg:
1. Låt någon som läser georgiska titta på den delvisa läsningen ovan. Det kostar ingen beräkning.
2. Beställ bild 288 och 289 ur PAAA RZ 201/7309 för att kontrollera transkriptionen och se om följebrevet ger ledtrådar.
3. Leta efter fler telegram från samma delegation med samma system. Inget syskonmeddelande finns på ww1ciphers.

Beräkning: den längsta körningen tog 324 sekunder (s27). Totalt uppskattningsvis under 10 CPU-minuter.

## Crib-förfining

Tillägg 17 december 2026. Alla siffror kommer från skripten c1-c21 i den här mappen. Hypotesen är en INFERENS: att slutet `...dimtsqenkeli` är underskriften av minister Akaki Chkhenkeli (ჩხენკელი), eventuellt med "akaki" strax före.

### 1. Stavningar och inpassning (c1_align.py, c2_tail.py, c6_cribs.py)

Svansen, grupp 136-155: `dg sg en oa sg ei dn oz sz oz ez ei sn on si dz dg si da oz`. Nuvarande läsning: `kargathidimtsqenkeli`.

Jag prövade 24 stavningar byggda av ჩ = ch, tch, tsch, c, tsh, ts och ხ = kh, x, h, q, följt av `enkeli`, med och utan `akaki` före, och med slut i position 151-155.

- De sista fem grupperna `dz dg si da oz` läses `n k e l i` och stämmer med slutet av alla stavningar. SÄKER som observation.
- `tsqenkeli` på position 147-155 stämmer exakt med den nuvarande nyckeln (0 skillnader). Det är den enda stavningen utan skillnader.
- `chkhenkeli` på position 146-155 är internt omöjlig med injektiv nyckel. Bokstaven h skulle motsvara både `ei` och `on`, och bokstaven k både `sn` och `dg`. Även `tchkhenkeli`, `ckhenkeli`, `chhenkeli`, `tshkhenkeli` och `tschkhenkeli` är omöjliga av samma skäl. Under antagandet att ett digram motsvarar en bokstav och att olika digram motsvarar olika bokstäver: FALSIFIERADE som slut på texten.
- `chxenkeli` kräver ei=c, sn=h och on=x, alltså att ei, som är en vanlig symbol (15 gånger), inte är t. Att byta ei=t mot ei=c ger poäng -5,616 mot -4,549 (c5_ei.py). Andra stavningar som är möjliga men skiljer sig från nyckeln: `cqenkeli` (sn=c), `tsxenkeli` (on=x), `cxenkeli` (sn=c, on=x) och `tshenkeli` (on=h).
- `akaki` direkt före namnet är omöjligt. För `akakitsqenkeli` och `akakichxenkeli` gäller att position 143 och 145 båda är `oz`, men cribben kräver k respektive i. Ingen placering av `akaki` någonstans i texten stämmer med den nuvarande nyckeln; minsta antal skillnader är 2 (c17_words.py). `akaki` i texten: FALSIFIERAD under den nuvarande nyckeln.
- Translitterering: i korpusen (ka_lat, konventionen ჩ=ch, ხ=kh, წ=ts, ყ=q) kommer `tsq` från წყ (1472 gånger) eller ცყ (18 gånger), aldrig från ჩხ. ჩხ blir `chkh` (70 ord). Om texten följer den konventionen är `tsqenkeli` inte Chkhenkeli. Att `tsqenkeli` ändå är namnet kräver en annan konvention, till exempel ts för ჩ och q för ხ. INFERENS, inte styrkt. Namnet finns inte i korpusen.

### 2. Låst crib och kontroller (c7_fixed.py, c11_controls.py)

Lösaren låser de digram som cribben bestämmer och optimerar resten injektivt. 10 blandade kontroller per variant.

| Crib | Poäng | Ordtäckning | Blandade med samma crib, poäng medel / max | Blandade med crib, täckning medel / max |
|---|---|---|---|---|
| ingen crib | -4,549 | 0,200 | -5,316 / -5,146 | 0,040 / 0,129 |
| tsqenkeli | -4,549 | 0,200 | -5,516 / -5,322 | 0,014 / 0,077 |
| tshenkeli | -4,575 | 0,200 | -5,512 / -5,321 | 0,017 / 0,065 |
| tsxenkeli | -4,772 | 0,200 | -5,599 / -5,366 | 0,021 / 0,097 |
| cqenkeli | -4,963 | 0,316 | -5,684 / -5,538 | 0,017 / 0,039 |
| cxenkeli | -5,028 | 0,316 | -5,771 / -5,607 | 0,023 / 0,097 |

- Cribben `tsqenkeli` ändrar ingenting, eftersom den redan är uppfylld. Den kan alltså inte bekräfta eller falsifiera namnet.
- Alla cribvarianter ligger över sina blandade kontroller, så ingen är falsifierad av poängen. Men alla utom `tsqenkeli` och `tshenkeli` ger sämre poäng än lösningen utan crib.
- `cqenkeli` och `cxenkeli` ger högre ordtäckning (0,316) men klart sämre poäng. De gör sn=c, och i korpusens konvention är c nästan bara en del av `ch` (7570 av 7708 c). Med ც/წ = c finns `cnobebi` (4) men inte `certili` (0) (c13_c.py). Sn=c: OTILLRÄCKLIG.
- Slutsats om cribben: att slutet är Chkhenkeli är OTILLRÄCKLIG. Bara stavningen `tsqenkeli` är förenlig med nyckeln, och den säger inget nytt.

### 3. De sällsynta digramen ez, dn, on och dg (c14_rare.py, c15_combo.py, c16_injective.py, c19_dn.py)

- Bland alla injektiva nycklar som skiljer sig från den nuvarande med högst två symboler (12 464 prövade) har den nuvarande nyckeln bäst poäng: -4,549 (c16_injective.py). SÄKER inom den sökningen.
- dn=m ger `tvrameti` (თვრამეტი, 18) på position 8-15: `berlini tvrameti ...`. Telegrammet är daterat 18 juni 1918, vilket gör läsningen lockande. INFERENS.
- Men dn=m kräver att ez inte är m om nyckeln ska vara injektiv. Med dn=m och ez=m (homofon) blir poängen -4,420. Bästa injektiva alternativet med dn=m är ez=p eller ez=h, -4,663 respektive -4,673, alltså sämre än -4,549 (c19_dn.py).
- ez=s tillsammans med dn=m ger poäng -4,339 och täckning 0,355, men ez=s är en homofon till sn=s. Då uppstår `aravis` (22), `tavis droze` (103-112), `sakme` (131, საქმე) och `midis` (142).
- dg=k har bäst täckning av sina alternativ. on=q är inte bäst på poäng (on=a ger -4,413) men on=q ger `tsqenkeli` i slutet.
- Homofoner förbättrar poängen men är ett svagare antagande. Om systemet har homofoner: OTILLRÄCKLIG.

### 4. Den upprepade strängen `sertili` (c8_sertili.py, c9_anagram.py, c10_windows.py)

- `sertili` står på position 62, 86 och 122, med grupperna `sn si en ei oz da oz`. Före står `on`, `sg` respektive `ei`, efter står `ei`, `sn` respektive `sg`.
- `sertili` och `certili` finns inte i ordlistan, inte heller något ord på avstånd 1. `sertili` är ett anagram av `tserili` (წერილი), och det är det enda anagrammet i ordlistan.
- Anagramträffar är dock vanliga: i 300 fönster riktig georgisk text finns i medel 11,61 fönster om 7 tecken som är anagram av ett ord utan att själva vara ett ord. Alla 300 fönster hade minst ett sådant. Anagrammet är alltså inget stöd. INFERENS: kopplingen till `tserili` är obestyrkt.
- Inget byte av en enskild nyckelbokstav i sn, si, en, ei, oz eller da gör strängen till ett ordlisteord och behåller samtidigt poängen.
- `sertili`: OTILLRÄCKLIG. Om det är ett namn, ett kodord eller en fel läsning går inte att avgöra.

### 5. Förbättrad läsning

Bästa injektiva läsningen är oförändrad (A):

```
berlini t vrahetii vnimia ravim tan aravitari kelsqekruloba ardadvat q sertili tkveni aravisi t qra sertili s nobebit avtavi m droze d hogvesi t sertili ak makhe karga t hidim tsqenkeli
```

Alternativ läsning med homofoner dn=m och ez=s (C), poäng -4,339, täckning 0,355:

```
berlini tvrameti i vnisi aravis tan aravitari kelsqekruloba ardadvat q sertili tkveni aravisi t qra sertili s nobebit av tavis droze d mogvesi t sertili ak sakme karga t midis tsqenkeli
```

Segmentering och stöd:

| Del | Läsning | Stöd | Etikett |
|---|---|---|---|
| 1-7 | berlini | ortnamnet Berlin på georgiska; finns inte i korpusen (0 träffar) | PROVISORISK |
| 8-15 | tvrameti (bara med dn=m) | თვრამეტი = 18, 2 träffar; datum 18 juni | PROVISORISK, bygger på homofon |
| 8-15 | tvrahetii (med dn=h) | inget ord | OTILLRÄCKLIG |
| 16-30 | ... | inga säkra ord | OTILLRÄCKLIG |
| 31-39 | aravitari | არავითარი, 5 träffar | PROVISORISK |
| 40-60 | kelsqekruloba ardadvat | inget ord i korpusen; liknar inte ხელშეკრულება i stavning | OTILLRÄCKLIG |
| 62-68, 86-92, 122-128 | sertili | inget ord | OTILLRÄCKLIG |
| 69-74 | tkveni | თქვენი, 100 träffar | PROVISORISK |
| 75-80 | aravisi | არავის, 47 träffar, med extra i | PROVISORISK |
| 81-85 | tqra / itqra | nära სიტყვა men med r i stället för v | OTILLRÄCKLIG |
| 93-100 | snobebit | nära ცნობები men utan t i början | OTILLRÄCKLIG |
| 103-112 | tavis droze (bara med ez=s) | თავის 178, დროზე 8 | PROVISORISK, bygger på homofon |
| 113-121 | ... | inga säkra ord | OTILLRÄCKLIG |
| 131-135 | sakme (bara med ez=s) | საქმე, 127 träffar | PROVISORISK, bygger på homofon |
| 136-141 | kargat | nära კარგად (76), med t i stället för d | PROVISORISK |
| 142-146 | midis (bara med dn=m) | მიდის, 4 träffar | PROVISORISK, bygger på homofon |
| 147-155 | tsqenkeli | se avsnitt 1 | OTILLRÄCKLIG som namn |

Tentativ översättning, bara för de stödda delarna: "Berlin ... 18 (?) ... ingen ... ert ... ingens ... i rätt tid (?) ... sak (?) ... bra ... går (?) ...". Frågetecknen gäller delar som kräver homofoner eller avviker med en bokstav. En sammanhängande översättning är inte möjlig: OTILLRÄCKLIG.

### 6. Vad som ändrats och vad som återstår

- Ingen nyckeländring förbättrar den injektiva lösningen. Den tidigare läsningen står sig.
- Nytt: `chkhenkeli`, `tchkhenkeli` och `akaki` direkt före namnet är oförenliga med textens upprepade digram. `tsqenkeli` är förenligt men obevisat som namn.
- Nytt: `tvrameti` (18) dyker upp om dn=m, vilket kräver en homofon eller en sämre injektiv nyckel.
- Oläst: position 16-30, 40-60, alla tre `sertili`, 81-100 delvis, 113-121 och slutet.
- Nästa steg är fortfarande en läsare av georgiska, och bilderna 288-289 från PAAA för att kontrollera transkriptionen.

## Översättning

Tillägg 17 december 2026. Alla siffror och korpuskontroller kommer från skripten t1-t14 i den här mappen; webbresultaten är sparade i tr/.

### Källor och vad de svarade

- **Google Translate** via https://translate.googleapis.com/translate_a/single?client=gtx&sl=ka&tl=en&dt=t&q=... fungerade med WebFetch men gav en "Sorry"-sida med curl. Svaren finns i tr/google_translate.json, tr/google_translate2.json och tr/google_translate3.json.
- **MyMemory** (https://api.mymemory.translated.net/get?q=...&langpair=ka|en) svarade "June" för ივნისი, "Chkhenkeli" för ჩხენკელი och "Case" för საქმე, men "Read your own session limits" för თქვენი. Den är alltså inte tillförlitlig.
- **Engelska Wiktionary** via API:t https://en.wiktionary.org/w/api.php?action=parse&page=...&prop=wikitext. Betydelserna står i tr/wiktionary.txt. Saknade sidor: ცნობები, ცნობებით, შერთილი, ჩერთილი, ჩხენკელი, ხელშეკრულობა, არავის, კარგათ.
- **Georgiska Wiktionary**: შერთილი och ჩერთილი finns inte (missingtitle).
- **translate.ge** svarade 200 men är en JavaScript-app; online.translate.ge gick inte att nå. **dictionary.ge** svarade 200 men användes inte. **Georgian National Corpus** (gnc.gov.ge) gick inte att nå. I stället användes vår egen korpus från ka.wikisource.org.

### 1. Omskrivning till mchedruli (t1_convert.py, t4_items.py)

Standardkonventionen är samma som i korpusen: ჩ=ch, ხ=kh, შ=sh, ც/წ=ts, ყ=q, ჰ=h. Tvetydigt: t kan vara თ eller ტ, k kan vara კ, ქ eller ხ, ts kan vara ც eller წ.

Variant A, injektiv nyckel, standard:
ბერლინითვრაჰეთიივნიმიარავიმთანარავითარიკელსყეკრულობაარდადვათყსერთილითკვენიარავისითყრასერთილისნობებითავთავიმდროზედჰოგვესიცერთილიაკმახეკარგათჰიდიმცყენკელი

Variant C, homofoner dn=m och ez=s, standard:
ბერლინითვრამეთიივნისიარავისთანარავითარიკელსყეკრულობაარდადვათყსერთილითკვენიარავისითყრასერთილისნობებითავთავისდროზედმოგვესიცერთილიაკსაკმეკარგათმიდისცყენკელი

Alternativ konvention (s=შ, ts=ჩ, q=ხ, h=ხ), variant C:
ბერლინითვრამეთიივნიშიარავიშთანარავითარიკელშხეკრულობაარდადვათხშერთილითკვენიარავიშითხრაშერთილიშნობებითავთავიშდროზედმოგვეშიჩერთილიაკშაკმეკარგათმიდიშჩხენკელი

Den alternativa konventionen gör slutets tsqenkeli till ჩხენკელი, men förstör samtidigt aravis (არავიშ), tavis, sakme och midis. En och samma konvention kan alltså inte gälla för alla s. INFERENS: om s står för შ sker det bara i vissa ord, eller så är läsningen fel där.

### 2. Ord för ord, variant C (Google Translate om inget annat anges)

| Position | Latin | Mchedruli | Källa och svar | Etikett |
|---|---|---|---|---|
| 1-7 | berlini | ბერლინი | Google: "Berlin". Wiktionary: Berlin | PROVISORISK |
| 8-15 | tvrameti | თვრამეთი / თვრამეტი | Google: "Tvrameti" med თ, "eighteen" med ტ. Wiktionary თვრამეტი: "eighteen (18)" | PROVISORISK, kräver dn=m (homofon) |
| 16-21 | ivnisi | ივნისი | Google: "June". MyMemory: "June". Wiktionary: "June". Korpus: 1 träff | PROVISORISK, kräver ez=s (homofon) |
| 22-30 | aravis tan | არავისთან | Google: "with no one". თან, Wiktionary: "with, alongside" | PROVISORISK, kräver ez=s |
| 31-39 | aravitari | არავითარი | Google: "none". Wiktionary: "no kind of, not any kind of" | PROVISORISK |
| 40-52 | kelsqekruloba | კელსყეკრულობა | Google: "spine". Se avsnitt 3 | OTILLRÄCKLIG |
| 53-60 | ardadvat | არდადვათ | Google: "Do not hesitate". Inget korpusord | OTILLRÄCKLIG |
| 61 | q | ყ eller ხ | - | OTILLRÄCKLIG |
| 62-68, 86-92, 122-128 | sertili | სერთილი / შერთილი | Google: "Sertil" respektive "connected". Se avsnitt 3 | OTILLRÄCKLIG |
| 69-74 | tkveni | თქვენი | Google: "yours". Wiktionary: "your, yours" | PROVISORISK |
| 75-80 | aravisi | არავისი | Google: "nobody's" | PROVISORISK |
| 81-85 | itqra | ითყრა / ითხრა | Google: "threw up" respektive "said" | OTILLRÄCKLIG |
| 93-100 | snobebit | სნობებით | Google: "with snobs". Se avsnitt 3 | OTILLRÄCKLIG |
| 101-112 | av tavis droze | ავთავისდროზე | Google: "at the wrong time". თავის: genitiv av თავი. დროზე, Wiktionary: "on time" | OTILLRÄCKLIG som helhet |
| 113-121 | d mogvesi t | დმოგვესით | Google: "Let's go". Inget korpusord | OTILLRÄCKLIG |
| 129-130 | ak | აქ | Wiktionary: "here" | OTILLRÄCKLIG |
| 131-135 | sakme | საქმე | Google: "case". Wiktionary: "affair, business, matter, case" | PROVISORISK, kräver ez=s |
| 136-141 | kargat | კარგათ | Google: "good". კარგად, Wiktionary: "well" | PROVISORISK |
| 142-146 | midis | მიდის | Google: "is going" | PROVISORISK, kräver dn=m |
| 142-146 | hidim (variant A) | ჰიდიმ | Google: "Hidim" | OTILLRÄCKLIG |
| 147-155 | tsqenkeli | ცყენკელი / ჩხენკელი | Google: "sad" respektive "Chkhenkeli" | PROVISORISK som namn, se avsnitt 3 |

Variant A skiljer sig på position 8-30 (tvrahetii ivnimi aravimtan), 107 (avtavim...), 113-121 (dhogvesit), 131-135 (makhe) och 142-146 (hidim). Google gav "June" för ivnimi (ივნიმი), vilket inte är ett ord, och "trap" för მახე. Variant A:s motsvarande delar är OTILLRÄCKLIGA.

### 3. De särskilda frågorna

**kelsqekruloba och ხელშეკრულება (t12_treaty.py).** Avståndet (redigeringsavstånd) mellan segmentet och ხელშეკრულება är 4 med standardkonventionen och 3 med s=შ. Till ხელშეკრულობა är avståndet 3 respektive 2. Även om q stryks blir avståndet 2. Skillnaderna är alltså flera: k mot ხ i början, q som extra tecken och o mot e. ხელშეკრულობა finns inte i korpusen, medan former av ხელშეკრულება finns (10 träffar på ხელშეკრულ). Google översatte ხელშეკრულება och ხელშეკრულობა med "contract", men კელსყეკრულობა med "spine". Att segmentet är "fördrag": OTILLRÄCKLIG. Det ger alltså inget stöd för att sq betyder შ.

**sertili (t10_convention.py, t13_context.py).** Med s=შ blir det შერთილი, som Google översätter "connected". Ordet finns varken i korpusen eller på georgiska eller engelska Wiktionary. Med ts=ჩ blir tsertili (position 121-128, med t från position 121) ჩერთილი, som Google översätter "stuck" och som inte heller finns i korpusen. შერთილი som betydelse: OTILLRÄCKLIG.

**snobebit och ცნობებით.** Texten har s n o b e b i t. ცნობებით börjar med ც, som skrivs ts, alltså t+s. Bokstaven före snobebit (position 92) är i, inte t. სნობებით översätts av Google med "with snobs". ცნობებით översätts med "with references", och ცნობა betyder enligt Wiktionary "information, notice, news". Att snobebit är ცნობებით: OTILLRÄCKLIG, eftersom ett t saknas.

**tsqenkeli och ჩხენკელი (t10_convention.py).** Med ts=ჩ och q=ხ blir tsqenkeli exakt ჩხენკელი, som Google och MyMemory översätter "Chkhenkeli". Kombinationen ts=ჩ och q=ხ är den enda av 24 prövade konventioner som ger namnet. Samma konvention behåller თქვენი och საქმე om s=ს. Det stöder konventionen ts=ჩ, q=ხ: PROVISORISK. Men ჩ skrivs normalt ch och ხ skrivs kh, så det är en ovanlig konvention. INFERENS.

### 4. Hela löptexten (Google Translate)

| Text | Svar |
|---|---|
| A, standard | "In Berlin, in the summer, everyone is sad." |
| C, standard | "Berlin on the 4th of June" |
| C, s=შ ts=ჩ q=ხ h=ხ | "Berlin with us in June, with no history, with no history, with no worries, with no fear, with our connections, with each other, with each other" |
| C 1-21, standard | "Berlin, June 4th" |
| C 16-30, standard | "June walks with you" |

Maskinöversättningen av hela texten är inte tillförlitlig: "4th" motsvarar inget i texten, och svaren skiljer sig mellan konventionerna. OTILLRÄCKLIG.

### 5. Bästa tentativa översättning

Variant C, ord för ord, med de läsningar som har stöd:

**Berlin | arton (?) | juni (?) | med ingen | ingen (slags) | [kelsqekruloba ardadvat, oläst] | [q] | [sertili, oläst] | er/ert | ingens | [itqra, oläst] | [sertili, oläst] | [snobebit, oläst] | [av tavis droze, oklart] | [d mogvesi t, oläst] | [sertili, oläst] | här (?) | sak/ärende (?) | bra | går (?) | Chkhenkeli (?)**

Frågetecken: "arton", "juni", "med ingen", "sak" och "går" kräver homofonerna dn=m eller ez=s. "Chkhenkeli" kräver konventionen ts=ჩ, q=ხ.

Sammanfattande INFERENS: början kan läsas "Berlin, 18 juni, med ingen ... ingen ...", vilket passar ett telegram daterat 18 juni 1918, och slutet kan vara underskriften Chkhenkeli. Mitten är till största delen oläst.

### 6. Vad som håller och vad som är oklart

- Håller, PROVISORISK: Berlin, aravitari, tkveni, aravisi, kargat, samt i variant C tvrameti, ivnisi, aravis tan, sakme och midis.
- Oklart, OTILLRÄCKLIG: kelsqekruloba, ardadvat, sertili (tre gånger), itqra, snobebit, av tavis droze, mogvesi/hogvesi, hidim.
- Konventionen: ts=ჩ och q=ხ stöds av ჩხენკელი. Att s=შ gäller generellt motsägs av aravis, tavis, sakme och midis.

## Verifiering av läsning

Tillägg 17 december 2026. En annan AI (Claude) föreslog en läsning av homofonvarianten C. Den prövas här som en obetrodd hypotes. Alla siffror kommer från skripten v1-v9 i den här mappen, och webbresultaten finns i tr/ och nedan.

Claudes läsning: ბერლინი თვრამეტი ივნისი. არავისთან არავითარი ხელშეკრულობა არ დადვათ [q?] წერტილი. თქვენ(?) არავის უთხრა[თ](?) წერტილი. ცნობები თავ-თავის დროზედ მოგვეცით წერტილი. აქ საქმე კარგად მიდის. ჩხენკელი

### 1. Positioner och misstänkta fel (v1_positions.py, v2_cells.py)

Rutnätet har raderna d, e, o, s, t och kolumnerna a, g, i, n, z. Nyckeln för C är: da=l dg=k di=o dn=m dz=n ei=t en=r ez=s oa=g on=q oz=i sa=b sg=a si=e sn=s sz=d tg=u ti=z tn=v. Digrammen dg2 och oz3 i groups.json är dg och oz med fotnotssiffror och räknas som dg och oz.

| Ord | Positioner | Digram |
|---|---|---|
| berlini | 1-7 | sa si en da oz dz oz |
| tvrameti | 8-15 | ei tn en sg dn si ei oz |
| ivnisi | 16-21 | oz tn dz oz ez oz |
| aravistan | 22-30 | sg en sg tn oz ez ei sg dz |
| aravitari | 31-39 | sg en sg tn oz ei sg en oz |
| kelsqekruloba | 40-52 | dg si da sn **on** si dg en tg da di sa sg |
| ardadvat | 53-60 | sg en sz sg sz tn sg ei |
| q | 61 | **on** |
| sertili | 62-68 | sn si en ei oz da oz |
| tkveni | 69-74 | ei dg tn si dz **oz** |
| aravisi | 75-80 | sg en sg tn oz sn |
| itqra | 81-85 | **oz** ei on en sg |
| sertili | 86-92 | sn si en ei oz da oz |
| snobebit | 93-100 | sn dz di sa si sa oz ei |
| avtavis drozed | 101-113 | sg tn ei sg tn oz ez sz en di ti si sz |
| mogvesit | 114-121 | dn di oa tn si sn oz ei |
| sertili | 122-128 | sn si en ei oz da oz |
| ak sakme | 129-135 | sg dg ez sg dg dn si |
| kargat | 136-141 | dg sg en oa sg **ei** |
| midis | 142-146 | dn oz sz oz ez |
| tsqenkeli | 147-155 | ei sn on si dz dg si da oz |

| Misstänkt position | Digram | Förväntad bokstav enligt Claude | Avstånd i rutnätet | Bedömning |
|---|---|---|---|---|
| 44 q i kelsqe | on = q | ingen egen bokstav, sq = შ | - | Ingen felbokstav föreslås. Om q är överflödigt är det ett inskott, inte ett ersättningsfel. OTILLRÄCKLIG |
| 61 q efter dadvat | on = q | Claude lämnar [q?] | - | Oklart. OTILLRÄCKLIG |
| 74 sista i i tkveni | oz = i | Claude sätter (?) | - | თქვენ (155 träffar i den lokala korpusen) och თქვენი (100) är båda riktiga ord, så inget fel behöver antas. OTILLRÄCKLIG |
| 81 i i itqra | oz = i | u = tg | ortogonalt 5, med diagonal 3, Morse 3, båda tecknen i digrammet skiljer sig | Inte ett fel på en ruta. Talar emot ett enkelt skrivfel |
| 141 t i kargat | ei = t | d = sz | ortogonalt 4, med diagonal 2, Morse 4, båda tecknen skiljer sig | Inte ett fel på en ruta. Talar emot ett enkelt skrivfel |

Baslinje: bland alla kombinationer av en observerad bokstav och en annan bokstav ligger 14,9 % en ruta bort ortogonalt och 25,4 % om diagonaler räknas. Morseavståndet på digramnivå är högst 2 i 35,9 %, och i 34,7 % skiljer sig bara ett av de två tecknen i digrammet. Frekvensviktat blir det 16,3 %, 27,6 % och 35,0 %. De två föreslagna rättelserna, i till u och t till d, ligger alltså längre bort än en typisk slumpmässig felbokstav.

Bokstäver vars digram ligger en ruta bort ortogonalt: från on (q) i, r, s; från oz (i) d, q, s; från ei (t) o, r. Varken u eller d finns bland dem.

Fotnot 2 i källan: "The fourth group of this line, dg, and the fourteenth, sg, are inserted by hand." Det gäller position 130 (k i ak) och 140 (andra a i kargat). Ingen av de misstänkta positionerna är ett handskrivet inskott (v4_lines.py).

### 2. Nyckelns konsistens och transkriptionen (v3_consistency.py, v8_sn_ez.py)

- På chiffernivå är nyckeln konsekvent: 19 digram och 18 bokstäver, och inget digram får mer än en bokstav. Claudes läsning ändrar inga digram, bara hur de latinska bokstäverna tolkas som georgiska. De två rättelserna i till u och t till d bryter däremot mot nyckeln, om de inte förklaras som fel.
- Latinsk bokstav och georgisk bokstav enligt Claude:
  - s blir ს 6 gånger, წ 3, ც 2, შ 1 och ჩ 1.
  - q blir ხ 2 gånger, ingår i sq = შ 1 gång och är oklart 1 gång.
  - k blir კ 3 gånger, ქ 3 och ხ 1.
  - t blir თ 9 gånger, ტ 4, დ 1 och ingår i ts = ჩ 1 gång.
  - i blir უ 1 gång (position 81, rättelsen).
  - Övriga bokstäver har en enda motsvarighet.
- Homofonerna för s: ez står för ს alla 5 gångerna (position 20, 27, 107, 131, 146). sn står för ს 1 gång (80), შ 1 (43), წ 3 (62, 86, 122), ც 2 (93, 119) och ჩ 1 (148). ez motsvarar alltså alltid ს, medan sn bär de andra s-ljuden, med ett undantag. INFERENS: om detta inte är en slump var sn och ez inte homofoner, utan skilde mellan ს och de övriga s-ljuden. Det skulle tala emot homofonantagandet ez=sn=s som chiffernyckel, men bygger på bara 13 s-positioner. OTILLRÄCKLIG.
- Konventionen är inte enhetlig:
  - s står ensamt för წ i sertili, men ts står för ჩ i tsqenkeli.
  - sq står för შ i kelsqekruloba, men s står för ც i snobebi och mogvesit.
  - q står för ხ i tqra och tsqenkeli.
  En latinsk telegrafkonvention utan diakriter kan slå ihop ს och შ till s, men att წ, ც och ჩ skrivs med bara s, utan t, är ovanligt. Ingen sådan konvention är belagd här. OTILLRÄCKLIG.

### 3. Orden i källorna (v5_corpus.py, v6_old.py, v7_ws.py)

Lokal korpus: ka.wikisource-utdraget, 137 058 ordformer. Hela ka.wikisource söktes via https://ka.wikisource.org/w/api.php?action=query&list=search&srsearch=...

| Ord | Lokal korpus, exakt | Hela ka.wikisource, sidor | Övrigt |
|---|---|---|---|
| ბერლინი | 0 | - | Google: "Berlin" |
| თვრამეტი | 2 | - | Wiktionary: eighteen |
| ივნისი | 1 | - | Google: "June" |
| არავისთან | 0 | 7 | Finns belagt |
| არავითარი | 5 | - | |
| ხელშეკრულობა | 0 | 0 | Google: "contract". ხელშეკრულება: 5 som del av ordform lokalt |
| დადვათ | 0 | 0 | Google: "bet". არ დადოთ: Google "do not put" |
| წერტილი | 0 | 116 | Engelska Wiktionary: "dot, point". Georgiska Wiktionary: märke, punkt i skiljetecken med mera |
| თქვენ / თქვენი | 155 / 100 | - | |
| უთხრათ | 0 | 9 | Bland annat "არავის კი არ უთხრათ" |
| ცნობები | 4 | 334 | |
| თავ-თავის | 1 | 22 | Google: "individually" |
| დროზედ | 0 | 17 | Bland annat Iveria 1895. Alltså belagt i äldre georgiska |
| მოგვეცით | 1 | 5 | |
| აქ | 181 | - | |
| საქმე | 127 | - | |
| კარგად / კარგათ | 76 / 0 | - / 37 | კარგათ är belagt i hela ka.wikisource |
| მიდის | 4 | - | |
| ჩხენკელი | 0 | 2 | Google: "Chkhenkeli" |

Google Translate (https://translate.googleapis.com/translate_a/single?client=gtx&sl=ka&tl=en&dt=t&q=...), som det faktiskt svarade:
- ბერლინი თვრამეტი ივნისი = "Berlin, June 18"
- არავისთან არავითარი ხელშეკრულობა არ დადვათ = "Do not enter into any contract with anyone"
- არავისთან არავითარი ხელშეკრულობა არ დადოთ = "Do not enter into any contract with anyone"
- ხელშეკრულობის დადება = "conclusion of the contract"
- წერტილი = "point"
- თქვენ არავის უთხრათ = "You don't tell anyone"
- ცნობები თავ-თავის დროზედ მოგვეცით = "Please give us the information in a timely manner"
- დროზედ = "from time to time"
- აქ საქმე კარგად მიდის = "Things are going well here"
- Hela läsningen = "Berlin, June 18th, don't make any contract with anyone, full stop, don't tell anyone, full stop." Svaret bryts där, så resten återges inte.

Slutsatser om orden:
- დროზედ, თავ-თავის, არავისთან, უთხრათ och კარგათ är belagda i georgiska texter, och დროზედ även i äldre text från 1895. PROVISORISK som ordformer.
- ხელშეკრულობა gav 0 träffar både lokalt och i hela ka.wikisource, och saknar sida på georgiska Wiktionary. Google översätter det ändå med "contract". Formen med -ობა är alltså inte belagd här. OTILLRÄCKLIG.
- დადვათ gav 0 träffar. Google översätter det med "bet". Frasen som helhet översätts med "Do not enter into any contract with anyone", men det gör även varianten med დადოთ. Betydelsen "conclude" passar ხელშეკრულობის დადება, men själva formen დადვათ är inte belagd. OTILLRÄCKLIG.
- წერტილი betyder punkt eller skiljetecken. I hela läsningen återger Google det med "full stop". Att წერტილი användes som STOP i georgiska telegram har jag inte kunnat belägga: sökningen "წერტილი დეპეშა" i ka.wikisource gav 0 träffar, och webbsökningarna gav inga relevanta träffar. OTILLRÄCKLIG som belagd telegramkonvention, men rimligt som INFERENS.

### 4. Passning mot sammanhanget

Källans metadata (src/ww1_georgian.html): "PAAA RZ 201/7309, image 289, June 18, 1918", "Telegram No. 36 of the Georgian delegation in Berlin to the head of the Georgian Government in Tiflis ... handed to the Foreign Office on behalf of the minister Akaki Chkhenkeli." Avsändaren finns i Berlin, mottagaren är regeringen i Tiflis och telegrammet lämnades in för Chkhenkelis räkning.

- "Berlin, 18 juni" som datumrad passar datumet i metadatan. PROVISORISK.
- En underskrift "Chkhenkeli" passar att telegrammet lämnades in för hans räkning. PROVISORISK, men kräver ts=ჩ och q=ხ.
- "Meddela inga avtal med någon" och "ge oss information" är rimligt innehåll i ett telegram från delegationen till regeringen. Det är en innehållsbedömning, INFERENS, och inget bevis.

### 5. Klausul för klausul

| Klausul | Bedömning | Motivering |
|---|---|---|
| ბერლინი თვრამეტი ივნისი, "Berlin, 18 juni" | PROVISORISK | Ord belagda och översatta, passar datumet. Kräver homofonerna dn=m och ez=s |
| არავისთან არავითარი ..., "med ingen, ingen (slags)" | PROVISORISK | არავითარი 5 träffar, არავისთან 7 sidor |
| ხელშეკრულობა, "avtal" | OTILLRÄCKLIG | Kräver k=ხ och sq=შ. Formen -ობა är inte belagd (0 träffar) |
| არ დადვათ, "ingå inte" | OTILLRÄCKLIG | დადვათ 0 träffar. q på position 61 oförklarat |
| sertili = წერტილი, STOP | OTILLRÄCKLIG | Kräver s=წ tre gånger. STOP-bruket är inte belagt. Alla tre förekomsterna är identiska i chiffertexten (sn si en ei oz da oz), vilket stöder att de är samma ord |
| თქვენ(?) არავის უთხრა[თ], "ni, säg inte till någon" | OTILLRÄCKLIG | Kräver att i på position 81 blir u, vilket ligger 5 rutor bort. t saknas i texten om det ska vara უთხრათ |
| ცნობები, "information" | OTILLRÄCKLIG | Kräver s=ც. Ordet finns (4 träffar) |
| თავ-თავის დროზედ, "var och en i rätt tid" | PROVISORISK | Båda formerna belagda. Segmenteringen kräver att t på position 100 hör till თავ |
| მოგვეცით, "ge oss" | OTILLRÄCKLIG | Kräver s=ც. Ordet finns (1 träff) |
| აქ საქმე კარგად მიდის, "här går saken bra" | PROVISORISK | Alla orden belagda. კარგად kräver t till d på position 141, 4 rutor bort. კარგათ är dock en belagd stavning (37 sidor), så rättelsen behövs inte för betydelsen |
| ჩხენკელი | PROVISORISK | Kräver ts=ჩ och q=ხ. Passar metadatan |

Sammanfattning: Claudes läsning ger en sammanhängande och sammanhangsmässigt rimlig text. Början, datumraden och slutet "här går saken bra, Chkhenkeli" har stöd. Mitten bygger på att s står för წ, ც och შ och att sq står för შ, och den konventionen är inte belagd och inte enhetlig. De föreslagna rättelserna i till u och t till d ligger långt från de faktiska digrammen i rutnätet. Hela läsningen: OTILLRÄCKLIG, med PROVISORISKA delar.
