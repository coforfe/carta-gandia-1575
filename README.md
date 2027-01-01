# The Duke of Gandía's letter of 1575: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).** It gathers all the letters in historical order, with [the context and the people of this one](https://github.com/coforfe/cartas-cifradas/blob/main/README.md#carta-1575-genova).

> **Status: the key has been found and the letter reads as continuous text.** The key was drawn from another letter in the same volume, which survives with a clear copy of the time, and tested on a passage that had been set aside. One doubtful word remains, along with two gaps hidden by the binding. It still needs review by a human expert. [The reading is here](lectura_carta_gandia_1575.en.md).

**Go to:** [Context and people](#historical-context-and-people) · [What it says](#what-the-letter-says-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [What comes next](#what-comes-next) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 26 December 2026, after tests 1 and 2 and the first reading.*

On 26 October 1575 the Duke of Gandía, sent by Philip II to mediate in the revolt of Genoa, wrote from Bosco to Don John of Austria a letter that is almost entirely in cipher. It is kept at the Biblioteca Nacional de España (Mss/783, f. 612r-v). We looked for earlier readings and found none, though the search was not exhaustive; archives have not been searched.

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to those sixteenth-century texts.

![First page of the letter: the heading "Ser.mo Señor" and, below it, lines of letters, numbers and signs; a red box marks three of them](docs/img/carta_gandia.jpg)

*Folio 612r. On this page only the heading is in clear: "Serenísimo Señor" (Most Serene Lord). The box marks the lines about the cardinal's departure. Photo: Biblioteca Nacional de España, Mss/783, CC BY 4.0; cropped, with the mark added.*

### What we know

- **What it is about.** The envoys have at last left Genoa and brought the cardinal away with them. They will meet at Casale in six days to discuss the government, and the duke asks Don John for orders as soon as possible.
- **The system is very regular:** the sign gives the consonant and a mark gives the vowel. There are also nulls, and words with a sign of their own.
- **The key works on text that was not used to make it.** On the passage set aside from Zúñiga's letter, the reading is 87% similar to the copy of the time. 70% was required, and the best of 200 shuffled keys reached 31% (test 1).
- **The same key gives Spanish in Gandía's letter** (test 2). It already gave a value to 97.5% of its signs before we read it.
- **Other letters support it.** Between 22 and 30 October, Gandía and the ambassador Juan de Idiáquez tell Philip II the same story: "acabamos oy de arrancarle de Génova" (today we finally dragged him out of Genoa), of Cardinal Morone, and that they would go to Casale. They were not used for the key.
- **The numbered words run in Spanish alphabetical order:** 45 *cardenal*, 66 *como*, 101 *dicho*, 112 *duque*.

### What we do not know

- **One word:** "aquela s[eñor]i[a]", which would be the republic of Genoa.
- **Two gaps hidden by the binding:** the end of a verb, and who it is that writes to Don John "at length".
- **Two values deduced from the sense:** `7` is "o" and `lis` is "Su Magestad" (His Majesty). They do not occur in the letter the key comes from.
- **How often the transcription is wrong.** The same reader, a Claude model, made it and rechecked it.

It is a sister project of the [Paris letter of 1575](https://github.com/coforfe/carta-paris-1575), from the same volume; of the London letters of [1687](https://github.com/coforfe/carta-londres-1687) and [1624](https://github.com/coforfe/carta-londres-1624); and of the [letters of Charles V of 1530](https://github.com/coforfe/cartas-carlosv-1530).

<!-- contexto -->
## Historical context and people

**Why it was written.** In March 1575 a revolt gave power in Genoa to the new nobles, and the old nobles left. Genoa was a key piece for Spain: its port linked the Peninsula with Milan, and its bankers lent money to the king.

**What was worrying them.** That war among the Genoese might open the door to France. Philip II sent mediators, and so did the pope. The duke asks Don John for orders “very soon”, because he expects that agreeing on the government will be hard. The new laws came in 1576.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:John_of_Austria_portrait.jpg"><img src="docs/img/retratos/1573_don_juan_de_austria.jpg" width="110" alt="Portrait of Don John of Austria"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/John_of_Austria">Don John of Austria</a></b><br>recipient</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Anonimo_Giovanni_Morone.jpg"><img src="docs/img/retratos/1575_genova_cardenal_morone.jpg" width="110" alt="Portrait of Cardinal Morone"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Giovanni_Morone">Cardinal Morone</a></b><br>papal legate</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Portrait_of_Philip_II_of_Spain_by_Sofonisba_Anguissola_-_002b.jpg"><img src="docs/img/retratos/1575_genova_felipe_ii.jpg" width="110" alt="Portrait of Philip II"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Philip_II_of_Spain">Philip II</a></b><br>King of Spain</sub></td>
</tr>
</table>

- *Writer:* the **[Duke of Gandía](https://en.wikipedia.org/wiki/Duchy_of_Gand%C3%ADa)** (the title), Carlos de Borja, Philip II's envoy.
- *Recipient:* **[Don John of Austria](https://en.wikipedia.org/wiki/John_of_Austria)**.
- *Mentioned:* **[Cardinal Giovanni Morone](https://en.wikipedia.org/wiki/Giovanni_Morone)**, the pope's legate; **[Philip II](https://en.wikipedia.org/wiki/Philip_II_of_Spain)**; “those inside”, the new nobles, and “those outside”, the old ones.

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Don John of Austria:** Alonso Sánchez Coello, 1567. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:John_of_Austria_portrait.jpg)
- **Cardinal Morone:** anonymous, 18th century. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Anonimo_Giovanni_Morone.jpg)
- **Philip II:** Sofonisba Anguissola, 1565. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portrait_of_Philip_II_of_Spain_by_Sofonisba_Anguissola_-_002b.jpg)

</details>

<!-- /contexto -->

## What the letter says, in Spanish and English

The Spanish keeps the spelling of the paper; punctuation and capitals are ours. "[ ]" is supplied from the sense; "[…]" is missing. In italics, a sign that stands for a whole word. Reading by a Claude model, without expert review.

<!-- texto -->
| Spanish | English |
|:---|:---|
| **Encabezado, sin cifra** | **Heading, in clear** |
| Ser(enissi)mo Señor | Most Serene Lord |
| **En cifra** | **In cipher** |
| La constancia y la paciencia han hecho el buen efecto que suelen, pues hemos salido de Genova con la autoridad de *Su Magestad* y buena reputacion de sus criados que se deseava, y tan bien con satisfacion de los de dentro y contento de los de fuera, sacando de alli al cardenal, de [que] no se ha hecho poco, ni inportava menos tenelle fuera. | Constancy and patience have had the good effect they usually have, for we have left Genoa with the authority of *His Majesty* and the good reputation of his servants that was desired, and also to the satisfaction of those inside and the contentment of those outside, bringing the cardinal away from there, [which] was no small thing, and it mattered no less to have him out. |
| Hemos venido junto[s] hasta Otajio, y asi nos hemos apartado con resolucion de juntarnos todos en Casal San Vaso de aqui a seys dias para entender en la forma del govierno de aquela s[eñor]i[a], para lo qual sera necesario que *Vuestra Alteza* con mucha brevedad nos mande dar la luz y orden [que] conviene que tengamos para acertar en este negocio al servicio de *Su Magestad*, prosuponiendo desde agora que no ha de aver poca dificultad en el concertarnos en respecto del govierno, aunque en la justicia conformasemo[s]. | We have come together as far as Otajio, and so we have parted, resolved to meet all together at Casal San Vaso six days from now to deal with the form of government of that s[ignor]i[a]. For this it will be necessary for *Your Highness* to have us given very soon the light and orders [that] we ought to have in order to succeed in this business in the service of *His Majesty*, assuming from now on that there will be no small difficulty in reaching agreement on the government, even if we should agree on the matter of justice. |
| [Quie]ra nuestro senor alunbrarnos y a[lun]brar a los demas para que todo se en[…] bien. Del estado en que quedan las co[sas] no dare quenta a *Vuestra Alteza*, pues lo haze el […] [lar]gamente. Confio que se ha de ase[ntar] la tregua y se ha de pacificar to[do co]mo se ha procurado y se dese[a. Dios] lo haga | May Our Lord [be pleased] to enlighten us and enlighten the others, so that everything may […] well. I shall not give *Your Highness* an account of the state in which things stand, since the […] does so [at l]ength. I trust that the truce will be se[ttled] and that every[thing] will be pacified, as has been sought and is desir[ed. May God] do so |
| **Sin cifra** | **In clear** |
| y guarde y ensalçe la Ser[enissima per]sona de V. A. con la grandeza [que] desseo. Del Bosco a 26 de octub[re]. | and keep and exalt the Most Ser[ene per]son of Y. H. with the greatness [that] I desire. From Bosco, 26 Octob[er]. |
| **Posdata, de otra mano, quizá la del duque** | **Postscript, in another hand, perhaps the duke's own** |
| De la salud de V. A. estare con el may[or] cuydado que devo hasta que V. A. se[a servido] de mandarme avisar que la tien[e. Dios] la de a V. A. como todos emos m[enester] y desea quien es (rúbrica). | I shall be as greatly concerned for Y. H.'s health as I ought until Y. H. [is pleased] to have me informed that you enjoy it. [May God] give it to Y. H. as we all n[eed] and as is desired by one who is (flourish). |
| D[e] V. A. verdadero servidor, El duq[ue] de Gand[ia]. | Y. H.'s true servant, the Du[ke] of Gand[ía]. |

<!-- /texto -->

With the doubts and the notes on names: [reading in English](lectura_carta_gandia_1575.en.md) · [in Spanish](lectura_carta_gandia_1575.md).

<!-- clave -->
## The key and the cipher system

**What system it is.** A **regular syllabic cipher with nulls and a nomenclator**, done by hand, of the kind used by Philip II's ministers. Almost every sign is a syllable. *Nulls* are signs that stand for nothing, put there to mislead. The *nomenclator* is the list of words with a sign of their own.

**What the key is.** It is a table of equivalences, not a secret word. We have not found it written down: it was **reconstructed** by comparing the letter Diego de Zúñiga wrote to Don John on 9 October 1575 with its clear copy of the time. It is not the key of [Zúñiga's letter of 2 October](https://github.com/coforfe/carta-paris-1575), where the vowel is marked in another way.

![Above, a line of cipher from Zúñiga's letter with the value of each sign below: quiso bolver a verse mas con su madre. Below, the same words in the copy of the time](docs/img/quiso_bolver.jpg)

*Zúñiga's letter of 9 October, f. 603r, line 7, and below it the clear copy of the time (f. 606r): “no quiso bolver a verse mas con su madre” (he would not see his mother again). In red, the value of each sign. Photo: Biblioteca Nacional de España, Mss/783, CC BY 4.0; cropped, with the values added.*

**1. The rule: the sign gives the consonant and the mark gives the vowel.**

| Mark | Written here as | Adds | Example |
|:---:|:---:|:---:|:---:|
| Tail like a b or a 6 | `b` | a | `pb` = ta |
| Small upright after | `-` | e | `p-` = te |
| Long tail, like a p or an e | `s` | i | `ps` = ti |
| Cross after | `+` | o | `p+` = to |
| Dot after | `.` | u | `9.` = su |
| No mark | | nothing | `p` = t |
| Downward angle or tilde above | `~` | r | `p~b` = tra |
| Upward angle above | `^` | l | `g^b` = pla |
| Dot above | `*` | doubles the letter | `e*b` = lla, `f*b` = ña |
| Slanting stroke above | `'` | null sign | `f'` = nothing |

**2. Consonant and vowel.** Only signs seen in the two letters are shown; “·” means it has not turned up.

| Value | a | e | i | o | u | alone |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **b** | `ab` | · | `as` | `a+` | `a.` | · |
| **c** | `2b` | `2-` | `2s` | `2+` | `2.` | `2` |
| **ç** | `2,b` | · | · | `2,+` | · | · |
| **ch** | `Zb` | · | · | `Z+` | · | `Z` |
| **d** | `bb` | `b-` | `bs` | `b+` | `b.` | `b` |
| **f** | `cb` | `c-` | `cs` | `c+` | `c.` | `c` |
| **g** | `4b` | `4-` | · | `4+` | `4.` | `4` |
| **h** | `Db` | `D-` | `Ds` | `D+` | `D.` | `D` |
| **j** | · | · | `ss` | `s+` | `s.` | · |
| **l** | `eb` | `e-` | `es` | `e+` | `e.` | `e` |
| **ll** | `e*b` | `e*-` | `e*s` | `e*+` | · | `e*` |
| **m** | `6b` | `6-` | `6s` | `6+` | `6.` | `6` |
| **n** | `fb` | `f-` | `fs` | `f+` | `f.` | `f` |
| **ñ** | `f*b` | · | `f*s` | · | · | · |
| **p** | `gb` | `g-` | `gs` | `g+` | `g.` | `g` |
| **qu** | · | `8-` | `8s` | · | · | `8.` |
| **r** | `hb` | `h-` | `hs` | `h+` | · | `h` |
| **s** | `9b` | `9-` | `9s` | `9+` | `9.` | `9` |
| **ss** | `9*b` | `9*-` | · | `9*+` | · | · |
| **t** | `pb` | `p-` | `ps` | `p+` | `p.` | `p` |
| **v** | `qb` | `q-` | `qs` | `q+` | · | · |
| **x** | `xb` | `x-` | · | `x+` | · | · |
| **y** | `vb` | `v-` | · | `v+` | · | · |
| **z** | `Eb` | `E-` | `Es` | `E+` | · | `E` |

**3. Groups with r and l.**

| Value | a | e | i | o | u | alone |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **bl** | `a^b` | `a^-` | `a^s` | · | · | · |
| **br** | `a~b` | `a~-` | `a~s` | · | · | · |
| **cr** | · | · | `2~s` | · | · | · |
| **dr** | · | `b~-` | `b~s` | · | · | · |
| **fr** | `c~b` | `c~-` | · | · | · | · |
| **gr** | `4~b` | · | · | · | · | · |
| **pl** | `g^b` | `g^-` | · | · | `g^.` | · |
| **pr** | · | `g~-` | `g~s` | `g~+` | · | · |
| **tr** | `p~b` | `p~-` | · | `p~+` | `p~.` | · |

**4. Letters with a sign of their own.** `o` `A` = a · `3` `12` = e · `s` = i · `14` = o · `7` = *o* · `q` = u · `R` = u · `v` = y.

**5. Words with a sign of their own.** The numbered ones run in Spanish alphabetical order within each series, u and v counting as the same letter. In italics, what is deduced from the sense alone; the rest is given by the copy of the time.

| Series | Sign and word |
|:---:|:---|
| Number with a bar above | 3 agora (now) · 5 Alemania (Germany) · 8 amigo (friend) · 12 antes (before) (?) · 22 assi (thus) · 25b avisa- (inform, advise (stem)) · 27 aunque (although) · 45 cardenal (cardinal) · 54 cavallero(s) (horseman, gentleman) · 66 como (like, as) · 76 consejo (council) · 85 cosa (thing) · 99 despues (afterwards) · 101 dicho (the said) · 101b dicha (the said (f.)) · 112 duque (duke) · 142 España (Spain) |
| Bare number | 16 muy (very) · 48 para (for, to) · 49 para que (so that) · 52 paz (peace) · 56 pero (but) · 66 porque (because) · 84 quando (when) · 99 rey (king) |
| Letters | `fe` francese(s) (French) · `hu` Genova (Genoa) · `ho` gente (people) · `Lo` guerra (war) · `me` hasta (until) · `mo` hermano (brother) · `que` Inglaterra (England) · `xa` manera (manner) · `ye` -mente (-ly) · `Zi` mucho (much) · `so` parte (part) · `6as` reyna (queen) · `6es` reyno (kingdom) · `dus` secretario (secretary) · `ges` servicio (service) · `fus` señor (lord) · `gus` siempre (always) · `lis` *su magestad* (His Majesty) · `quus` verdad (truth) · `tis` vuestra alteza (Your Highness) |

**How certain it is.** Of the 510 signs in Gandía's letter, 497 (97.5%) have a value that was already in the key closed before reading it; 12 (the ten `7` and the two `lis`) are deduced from the sense, and 1 is cut off and unread. That measures the key, not the mistakes made when looking at each sign.

<!-- /clave -->

## Recent changes and conclusions

*The latest is at the top. Earlier sections are kept below, as they were written.*

---

### The same key, worked out by another route · 1 January 2027

**In one sentence:** another Spanish letter, from Genoa and of December 1576, uses this same key, and there it has been worked out from the cipher alone.

- **They agree** on the 20 letters and 5 marks that can be compared. It is [Pedro de Mendoza's letter](https://github.com/coforfe/carta-mendoza-1576) to Philip II about Finale.
- **`7` = o**, which here came from the sense, comes there from the cipher alone, nine times.
- **`lis` = Su Majestad** fits the alphabetical order of its series: *secretario* `dus`, *señor* `fus`, *servicio* `ges`, *siempre* `gus`, *Su Majestad* `lis`, *verdad* `quus`, *Vuestra Majestad* `tes`.

### Tests 1 and 2 and first reading · 26 December 2026

![A line of Gandía's letter with the value of each sign below: de alli al cardenal de no se ha hecho poco](docs/img/al_cardenal.jpg)

*Folio 612r, line 7: "de alli al cardenal, de [que] no se ha hecho poco" (the cardinal away from there, which was no small thing). In red, the value of each sign. Photo: Biblioteca Nacional de España, Mss/783, CC BY 4.0; cropped, with the values added.*

**In one sentence:** the clear copy of a letter from Paris has given the key to another written in Italy seventeen days later.

- **The key comes from Zúñiga's letter of 9 October,** by comparing its signs with the copy of the time (ff. 606-607).
- **It works where it had not been used:** 87% similarity, against 31% for the best shuffled key (test 1).
- **It reads Gandía's letter** without changing anything in the closed key; `7` and `lis` were added afterwards, from the sense.
- **The edition was checked letter by letter** against what the key gives: 876 letters, with no differences beyond what is marked.

**Predictions that failed.** None; there have been only two tests.

**What cannot be claimed.** That the reading is exact, or that we are the first to read it.

## All the tests, in order

| No. | Question | Result |
|:---:|:---|:---|
| 1 | Does the closed key read the passage set aside from Zúñiga's letter of 9 October? | **Yes**: similarity 0.87; 0.70 was required, and the best shuffled key gives 0.31 |
| 2 | Does the same key give Spanish in Gandía's letter? | **Yes**: score -0.85, like Zúñiga's letter (-0.89 to -0.85); -0.95 was required, and the best shuffled key gives -1.01 |

The score in test 2 measures how closely the sequences of letters resemble the Spanish of *Don Quixote*: the closer to 0, the more Spanish.

## What comes next

1. Review of the reading by an expert in palaeography or in the period.
2. A second, independent transcription, preferably human.
3. Photographs with the volume opened wider, to see the line ends of f. 612v.
4. A search in archives for a clear copy of the letter.

## Limits

- A single transcription, rechecked by a reader who already knew the key.
- **The check is not fully blind:** whoever copied the signs could already guess the system, in the passage set aside and in Gandía's letter too.
- Gandía's letter has no old copy to compare it with: its support is that the same key gives continuous Spanish in it and that other letters tell the same facts.
- The edition of those other letters was already known from another project, although the comparison came after the reading.
- The prediction was saved in the history before the result, but that history was made on the author's computer and published later.
- The signature and the date can be seen on the sheet. That "Your Highness" is Don John of Austria is inferred from the volume and the content.

## Where to read the results

| File | Contents |
|:---|:---|
| [`lectura_carta_gandia_1575.en.md`](lectura_carta_gandia_1575.en.md) | **Reading** as continuous text, with doubts and notes |
| [`lectura_carta_gandia_1575.md`](lectura_carta_gandia_1575.md) | The same reading, in Spanish, with a modern Spanish version |
| [`informe_carta_gandia_1575.md`](informe_carta_gandia_1575.md) | Work log: tests and decisions (in Spanish) |
| [`resultados/edicion_gandia.txt`](resultados/edicion_gandia.txt) | The edition, line by line |
| [`resultados/transcripcion_v2_gandia.txt`](resultados/transcripcion_v2_gandia.txt) | The signs of Gandía's letter |
| [`resultados/transcripcion_v1_zuniga9.txt`](resultados/transcripcion_v1_zuniga9.txt) | The signs of Zúñiga's letter of 9 October |
| [`resultados/f606_transcripcion_epoca.txt`](resultados/f606_transcripcion_epoca.txt), [`f607`](resultados/f607_transcripcion_epoca.txt) | Transcription of the copy of the time |
| [`analisis/tabla_gandia_1575.py`](analisis/tabla_gandia_1575.py) | The closed key used in the tests |
| [`analisis/tabla_gandia_1575_v2.py`](analisis/tabla_gandia_1575_v2.py) | What was added afterwards |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origin of the photos: URL, date, licence and SHA-256 |

## How to reproduce it

Python 3.11 is needed; for the figures, also Pillow and PyMuPDF. The photos and *Don Quixote* are not included: download them following [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/prueba_reserva.py . comprobar
python3 -I analisis/prueba_gandia.py . comprobar
python3 -I analisis/leer.py . gandia
python3 -I analisis/cotejar.py .
```

The first command compares hashes; the second and third repeat the tests and write their results again (the third needs *Don Quixote*); the fourth gives the letter syllable by syllable with the closed key; the fifth checks the edition against the key. The transcription was made by a model looking at the images, so a script cannot repeat it.

## Credits

- Photographs: Biblioteca Nacional de España, *Documentos relativos a don Juan de Austria*, Mss/783, images 521 to 525, 530 and 531 ([record](https://bnedigital.bne.es/bd/es/card?id=96dbbaf0-f5b9-43f1-aaf8-6f1d35c6fdc2)), CC BY 4.0.
- The clear copy on ff. 606-607, from which the key comes, is in a hand of the time.
- The hint that the letter was undeciphered comes from Cyphersolver ([entry 11982](https://cyphersolver.com/solve/11982.html)).
- Letters to Philip II used for comparison: A. Pacini, *Fonti spagnole sulla crisi genovese del 1575-1576*, volumes [1](https://zenodo.org/records/14530389) and [2](https://zenodo.org/records/14530764), CC BY 4.0; nos. 222, 229 and 234.
- Comparison text for test 2: Cervantes, *Don Quixote*, [Project Gutenberg](https://www.gutenberg.org/ebooks/2000).

The analyses were written and run with the help of Claude (Anthropic) as a programming assistant.

## Licence

- **Code** (`analisis/`): [MIT](LICENSE).
- **Reports, text, figures and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Photographs:** Biblioteca Nacional de España, CC BY 4.0.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
