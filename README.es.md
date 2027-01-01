# La carta del duque de Gandía de 1575: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).** Allí están todas las cartas por orden histórico, con [el contexto y los personajes de esta](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1575-genova).

> **Estado: la clave está encontrada y la carta se lee de corrido.** La clave se sacó de otra carta del mismo tomo, que conserva una copia en claro de la época, y se comprobó en un trozo guardado aparte. Quedan una palabra dudosa y dos huecos que tapa la encuadernación. Falta que la revise una persona experta. [Aquí está la lectura](lectura_carta_gandia_1575.md).

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dice](#qué-dice-la-carta-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Lo siguiente](#lo-siguiente) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 26 de diciembre de 2026, tras las pruebas 1 y 2 y la primera lectura.*

El 26 de octubre de 1575 el duque de Gandía, enviado de Felipe II para mediar en la revuelta de Génova, escribió desde el Bosco a don Juan de Austria una carta casi toda en cifra. Se conserva en la Biblioteca Nacional de España (Mss/783, f. 612r-v). Hemos buscado lecturas anteriores y no hemos encontrado ninguna, sin agotar la búsqueda; no se ha mirado en archivos.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a esos textos del siglo XVI.

![Primera página de la carta: el encabezado «Ser.mo Señor» y, debajo, renglones de letras, números y signos; un recuadro rojo marca tres](docs/img/carta_gandia.jpg)

*Folio 612r. En esta página solo el encabezado va en claro: «Serenísimo Señor». El recuadro marca las líneas que cuentan la salida del cardenal. Foto: Biblioteca Nacional de España, Mss/783, CC BY 4.0; recortada y con la marca añadida.*

### Lo que sabemos

- **De qué trata.** Los enviados han salido por fin de Génova y se han llevado al cardenal. Se reunirán en Casale en seis días para tratar del gobierno, y el duque pide órdenes a don Juan cuanto antes.
- **El sistema es muy regular:** el signo da la consonante y una marca da la vocal. Hay además signos nulos y palabras con signo propio.
- **La clave funciona en texto que no se usó para hacerla.** En el trozo reservado de la carta de Zúñiga, lo leído se parece un 87 % a la copia de la época. Se pedía el 70 %, y la mejor de 200 claves barajadas llegó al 31 % (prueba 1).
- **La misma clave da castellano en la carta de Gandía** (prueba 2). Ya daba valor al 97,5 % de sus signos antes de leerla.
- **Otras cartas la apoyan.** Entre el 22 y el 30 de octubre, Gandía y el embajador Juan de Idiáquez cuentan a Felipe II lo mismo: «acabamos oy de arrancarle de Génova», por el cardenal Morone, y que irían a Casale. No se usaron para la clave.
- **Las palabras numeradas van por orden alfabético:** 45 *cardenal*, 66 *como*, 101 *dicho*, 112 *duque*.

### Lo que no sabemos

- **Una palabra:** «aquela s[eñor]i[a]», que sería la república de Génova.
- **Dos huecos que tapa la encuadernación:** el final de un verbo y quién es el que escribe «largamente» a don Juan.
- **Dos valores deducidos del sentido:** `7` es «o» y `lis`, «Su Magestad». No salen en la carta de la que viene la clave.
- **Cuánto falla la transcripción.** La hizo y la repasó el mismo lector, un modelo de Claude.

Es un proyecto hermano de la [carta de París de 1575](https://github.com/coforfe/carta-paris-1575), del mismo tomo; de las cartas de Londres de [1687](https://github.com/coforfe/carta-londres-1687) y [1624](https://github.com/coforfe/carta-londres-1624), y de las [cartas de Carlos V de 1530](https://github.com/coforfe/cartas-carlosv-1530).

<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** En marzo de 1575 una revuelta dio el poder en Génova a los nobles nuevos, y los nobles viejos se marcharon. Génova era una pieza clave para España: su puerto unía la Península con Milán y sus banqueros prestaban dinero al rey.

**Qué preocupaba.** Que la guerra entre genoveses abriera la puerta a Francia. Felipe II mandó mediadores, y también el papa. El duque pide a don Juan órdenes «con mucha brevedad», porque prevé que ponerse de acuerdo sobre el gobierno será difícil. Las nuevas leyes llegaron en 1576.

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:John_of_Austria_portrait.jpg"><img src="docs/img/retratos/1573_don_juan_de_austria.jpg" width="110" alt="Retrato de Don Juan de Austria"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Juan_de_Austria">Don Juan de Austria</a></b><br>recibe la carta</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Anonimo_Giovanni_Morone.jpg"><img src="docs/img/retratos/1575_genova_cardenal_morone.jpg" width="110" alt="Retrato de El cardenal Morone"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Giovanni_Girolamo_Morone">El cardenal Morone</a></b><br>legado del papa</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Portrait_of_Philip_II_of_Spain_by_Sofonisba_Anguissola_-_002b.jpg"><img src="docs/img/retratos/1575_genova_felipe_ii.jpg" width="110" alt="Retrato de Felipe II"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Felipe_II_de_Espa%C3%B1a">Felipe II</a></b><br>rey de España</sub></td>
</tr>
</table>

- *Escribe:* el **[duque de Gandía](https://es.wikipedia.org/wiki/Ducado_de_Gand%C3%ADa)** (el título), Carlos de Borja, enviado de Felipe II.
- *Recibe:* **[don Juan de Austria](https://es.wikipedia.org/wiki/Juan_de_Austria)**.
- *Se menciona a:* el **[cardenal Giovanni Morone](https://es.wikipedia.org/wiki/Giovanni_Girolamo_Morone)**, legado del papa; **[Felipe II](https://es.wikipedia.org/wiki/Felipe_II_de_Espa%C3%B1a)**; «los de dentro», los nobles nuevos, y «los de fuera», los viejos.

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Don Juan de Austria:** Alonso Sánchez Coello, 1567. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:John_of_Austria_portrait.jpg)
- **El cardenal Morone:** anónimo, siglo XVIII. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Anonimo_Giovanni_Morone.jpg)
- **Felipe II:** Sofonisba Anguissola, 1565. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portrait_of_Philip_II_of_Spain_by_Sofonisba_Anguissola_-_002b.jpg)

</details>

<!-- /contexto -->

## Qué dice la carta, en español y en inglés

Se conserva la ortografía del papel; la puntuación y las mayúsculas son nuestras. «[ ]» es lo completado por el sentido; «[…]», lo que falta. En cursiva, un signo que vale una palabra entera. Lectura de un modelo de Claude, sin revisión experta.

<!-- texto -->
| Español | Inglés |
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

Con las dudas y las notas sobre los nombres: [lectura en español](lectura_carta_gandia_1575.md) · [en inglés](lectura_carta_gandia_1575.en.md).

<!-- clave -->
## La clave y el sistema de cifrado

**Qué sistema es.** Una cifra **silábica regular con nulos y nomenclátor**, manual, de las que usaban los ministros de Felipe II. Casi todos los signos son una sílaba. *Nulos* son signos que no valen nada, puestos para despistar. El *nomenclátor* es la lista de palabras con signo propio.

**Cuál es la clave.** Es una tabla de equivalencias, no una palabra secreta. No la hemos encontrado escrita: está **reconstruida** comparando la carta que Diego de Zúñiga escribió a don Juan el 9 de octubre de 1575 con su copia en claro de la época. No es la de la [carta de Zúñiga del 2 de octubre](https://github.com/coforfe/carta-paris-1575): allí la vocal se marca de otra manera.

![Arriba, una línea en cifra de la carta de Zúñiga con el valor de cada signo debajo: quiso bolver a verse mas con su madre. Abajo, las mismas palabras en la copia de la época](docs/img/quiso_bolver.jpg)

*Carta de Zúñiga del 9 de octubre, f. 603r, línea 7, y debajo la copia en claro de la época (f. 606r): «no quiso bolver a verse mas con su madre». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/783, CC BY 4.0; recortada y con los valores añadidos.*

**1. La regla: el signo da la consonante y la marca da la vocal.**

| Marca | Se escribe aquí | Añade | Ejemplo |
|:---:|:---:|:---:|:---:|
| Cola en forma de b o de 6 | `b` | a | `pb` = ta |
| Palito detrás | `-` | e | `p-` = te |
| Cola larga, como una p o una e | `s` | i | `ps` = ti |
| Cruz detrás | `+` | o | `p+` = to |
| Punto detrás | `.` | u | `9.` = su |
| Sin marca | | nada | `p` = t |
| Ángulo hacia abajo o tilde, encima | `~` | r | `p~b` = tra |
| Ángulo hacia arriba, encima | `^` | l | `g^b` = pla |
| Punto encima | `*` | dobla la letra | `e*b` = lla, `f*b` = ña |
| Rasgo inclinado encima | `'` | signo nulo | `f'` = nada |

**2. Consonante y vocal.** Solo se ponen los signos vistos en las dos cartas; «·» quiere decir que no ha salido.

| Valor | a | e | i | o | u | sola |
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

**3. Grupos con r y con l.**

| Valor | a | e | i | o | u | solo |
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

**4. Letras con signo propio.** `o` `A` = a · `3` `12` = e · `s` = i · `14` = o · `7` = *o* · `q` = u · `R` = u · `v` = y.

**5. Palabras con signo propio.** Las numeradas van por orden alfabético dentro de cada serie, contando la u y la v como la misma letra. En cursiva, lo deducido solo por el sentido; lo demás lo da la copia de la época.

| Serie | Signo y palabra |
|:---:|:---|
| Número con raya encima | 3 agora · 5 Alemania · 8 amigo · 12 antes (?) · 22 assi · 25b avisa- · 27 aunque · 45 cardenal · 54 cavallero(s) · 66 como · 76 consejo · 85 cosa · 99 despues · 101 dicho · 101b dicha · 112 duque · 142 España |
| Número sin raya | 16 muy · 48 para · 49 para que · 52 paz · 56 pero · 66 porque · 84 quando · 99 rey |
| Letras | `fe` francese(s) · `hu` Genova · `ho` gente · `Lo` guerra · `me` hasta · `mo` hermano · `que` Inglaterra · `xa` manera · `ye` -mente · `Zi` mucho · `so` parte · `6as` reyna · `6es` reyno · `dus` secretario · `ges` servicio · `fus` señor · `gus` siempre · `lis` *su magestad* · `quus` verdad · `tis` vuestra alteza |

**Cuánta seguridad hay.** De los 510 signos de la carta de Gandía, 497 (97,5 %) tienen un valor que ya estaba en la clave cerrada antes de leerla; 12 (los diez `7` y los dos `lis`) se deducen del sentido, y 1 está cortado y no se lee. Eso mide la clave, no los errores al mirar cada signo.

<!-- /clave -->

## Cambios recientes y conclusiones

*Lo último, arriba. Los apartados anteriores se conservan debajo, tal como se escribieron.*

---

### La misma clave, sacada por otro camino · 1 de enero de 2027

**En una frase:** otra carta española, de Génova y de diciembre de 1576, usa esta misma clave, y allí se ha sacado solo de la cifra.

- **Coinciden** las 20 letras y las 5 marcas que se pueden comparar. Es la [carta de Pedro de Mendoza](https://github.com/coforfe/carta-mendoza-1576) a Felipe II sobre Finale.
- **`7` = o**, que aquí salía del sentido, allí sale de la cifra sola, nueve veces.
- **`lis` = Su Majestad** encaja en el orden alfabético de su serie: *secretario* `dus`, *señor* `fus`, *servicio* `ges`, *siempre* `gus`, *Su Majestad* `lis`, *verdad* `quus`, *Vuestra Majestad* `tes`.

### Pruebas 1 y 2 y primera lectura · 26 de diciembre de 2026

![Una línea de la carta de Gandía con el valor de cada signo debajo: de alli al cardenal de no se ha hecho poco](docs/img/al_cardenal.jpg)

*Folio 612r, línea 7: «de alli al cardenal, de [que] no se ha hecho poco». En rojo, lo que vale cada signo. Foto: Biblioteca Nacional de España, Mss/783, CC BY 4.0; recortada y con los valores añadidos.*

**En una frase:** la copia en claro de una carta de París ha dado la clave de otra escrita en Italia diecisiete días después.

- **La clave sale de la carta de Zúñiga del 9 de octubre,** comparando sus signos con la copia de la época (ff. 606-607).
- **Funciona donde no se había usado:** 87 % de parecido, frente al 31 % de la mejor clave barajada (prueba 1).
- **Lee la de Gandía** sin cambiar nada de lo cerrado; después se añadieron `7` y `lis`, por el sentido.
- **La edición se ha cotejado letra a letra** con lo que da la clave: 876 letras, sin diferencias fuera de lo marcado.

**Predicciones que fallaron.** Ninguna; solo ha habido dos pruebas.

**Lo que no se puede afirmar.** Que la lectura sea exacta, ni que seamos los primeros en leerla.

## Todas las pruebas, en orden

| N.º | Pregunta | Resultado |
|:---:|:---|:---|
| 1 | ¿Lee la clave cerrada la parte reservada de la carta de Zúñiga del 9 de octubre? | **Sí**: parecido de 0,87; hacía falta 0,70, y la mejor clave barajada da 0,31 |
| 2 | ¿Da la misma clave castellano en la carta de Gandía? | **Sí**: nota de -0,85, como la carta de Zúñiga (de -0,89 a -0,85); hacía falta -0,95, y la mejor barajada da -1,01 |

La nota de la prueba 2 mide cuánto se parecen las secuencias de letras a las del castellano del *Quijote*: cuanto más cerca de 0, más castellano.

## Lo siguiente

1. Que una persona experta en paleografía o en la época revise la lectura.
2. Una segunda transcripción independiente, a ser posible humana.
3. Fotos con el tomo más abierto, para ver los finales de línea del f. 612v.
4. Buscar en archivos si quedó una copia en claro de la carta.

## Límites

- Una sola transcripción, repasada por quien ya conocía la clave.
- **La comprobación no es del todo ciega:** quien copió los signos ya adivinaba el sistema, también en el trozo reservado y en la carta de Gandía.
- La carta de Gandía no tiene copia antigua con que compararla: su apoyo es que la misma clave da en ella castellano seguido y que otras cartas cuentan los mismos hechos.
- La edición de esas otras cartas ya se conocía de otro proyecto, aunque se comparó después de leer.
- La predicción se guardó en el historial antes que el resultado, pero ese historial se hizo en el ordenador del autor y se publicó después.
- La firma y la fecha se ven en la hoja. Que «Vuestra Alteza» sea don Juan de Austria se deduce del tomo y del contenido.

## Dónde leer los resultados

| Archivo | Contenido |
|:---|:---|
| [`lectura_carta_gandia_1575.md`](lectura_carta_gandia_1575.md) | **Lectura** seguida, en castellano de hoy, con dudas y notas |
| [`lectura_carta_gandia_1575.en.md`](lectura_carta_gandia_1575.en.md) | La misma lectura, en inglés |
| [`informe_carta_gandia_1575.md`](informe_carta_gandia_1575.md) | Registro de trabajo: pruebas y decisiones |
| [`resultados/edicion_gandia.txt`](resultados/edicion_gandia.txt) | La edición, línea a línea |
| [`resultados/transcripcion_v2_gandia.txt`](resultados/transcripcion_v2_gandia.txt) | Los signos de la carta de Gandía |
| [`resultados/transcripcion_v1_zuniga9.txt`](resultados/transcripcion_v1_zuniga9.txt) | Los signos de la carta de Zúñiga del 9 de octubre |
| [`resultados/f606_transcripcion_epoca.txt`](resultados/f606_transcripcion_epoca.txt), [`f607`](resultados/f607_transcripcion_epoca.txt) | Transcripción de la copia de la época |
| [`analisis/tabla_gandia_1575.py`](analisis/tabla_gandia_1575.py) | La clave cerrada con que se hicieron las pruebas |
| [`analisis/tabla_gandia_1575_v2.py`](analisis/tabla_gandia_1575_v2.py) | Lo añadido después |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origen de las fotos: URL, fecha, licencia y SHA-256 |

## Cómo reproducirlo

Hace falta Python 3.11; para las figuras, también Pillow y PyMuPDF. Las fotos y el *Quijote* no se incluyen: se descargan siguiendo [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/prueba_reserva.py . comprobar
python3 -I analisis/prueba_gandia.py . comprobar
python3 -I analisis/leer.py . gandia
python3 -I analisis/cotejar.py .
```

La primera orden compara huellas; la segunda y la tercera repiten las pruebas y vuelven a escribir su resultado (la tercera necesita el *Quijote*); la cuarta da la carta sílaba a sílaba con la clave cerrada; la quinta coteja la edición con la clave. La transcripción la hizo un modelo mirando las imágenes, así que no se repite con un script.

## Créditos

- Fotografías: Biblioteca Nacional de España, *Documentos relativos a don Juan de Austria*, Mss/783, imágenes 521 a 525, 530 y 531 ([ficha](https://bnedigital.bne.es/bd/es/card?id=96dbbaf0-f5b9-43f1-aaf8-6f1d35c6fdc2)), CC BY 4.0.
- La copia en claro de los ff. 606-607, de la que sale la clave, es de una mano de la época.
- La pista de que la carta estaba sin descifrar viene de Cyphersolver ([entrada 11982](https://cyphersolver.com/solve/11982.html)).
- Cartas a Felipe II con que se ha comparado: A. Pacini, *Fonti spagnole sulla crisi genovese del 1575-1576*, volúmenes [1](https://zenodo.org/records/14530389) y [2](https://zenodo.org/records/14530764), CC BY 4.0; n.os 222, 229 y 234.
- Texto de comparación de la prueba 2: Cervantes, *Don Quijote*, [Project Gutenberg](https://www.gutenberg.org/ebooks/2000).

Los análisis se escribieron y ejecutaron con ayuda de Claude (Anthropic) como asistente de programación.

## Licencia

- **Código** (`analisis/`): [MIT](LICENSE).
- **Informes, textos, figuras y resultados:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Fotografías:** Biblioteca Nacional de España, CC BY 4.0.
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
