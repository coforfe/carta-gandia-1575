# Carta del duque de Gandía de 1575: informe

## Idea general

La carta de Gandía (Bosco, 26 de octubre de 1575) está en cifra y no tiene descifrado a la vista. En el mismo tomo hay una carta de Zúñiga del 9 de octubre, también en cifra, con su texto de la época. Se ha sacado
la tabla de una parte de la de Zúñiga, se ha comprobado en otra parte apartada y, con ella, se lee la de Gandía.

## El sistema

| Elemento | Valor | Ejemplo |
|:---:|:---:|:---:|
| Signo base solo | una consonante (algunos, una vocal) | `f` = n, `3` = e, `o` = a |
| Marca detrás de la base | la vocal: palito e, cruz o, cola de b a, cola larga i, punto u | `b-` de, `b+` do, `bb` da, `bs` di, `b.` du |
| Ángulo hacia abajo, encima | mete una r | `p~b` = tra |
| Ángulo hacia arriba, encima | mete una l | `g^b` = pla |
| Punto encima | dobla la letra | `e*b` = lla, `9*-` = sse, `f*b` = ña |
| Rasgo inclinado encima | signo nulo | `2'` |
| Grupos de letras y números | palabra entera | `[112]` = duque, `tis` = Vuestra Alteza |

## Pruebas

### Prueba 1 · ¿Lee la tabla la parte reservada de la carta de Zúñiga? (2026-12-26)

- **Scripts:** `analisis/tabla_gandia_1575.py`, `analisis/prueba_reserva.py`
- **Semilla:** 20300001
- **Orden:** `python3 -I analisis/prueba_reserva.py . comprobar`
- **Resultados:** `resultados/prueba1_reserva_comprobar.json`
- **Predicción sellada:** `resultados/predicciones_1_2.json`, commit `9df16a8`

**Antes de mirar.** Parecido de 0,70 o más, y al menos 0,25 por encima de la mejor de 200 tablas barajadas. Se refutaba por debajo de 0,50.

**Resultado.** Se cumple. La reserva está gastada.

| Texto | Parecido con la tabla | Mejor de 200 barajadas |
|:---|:---:|:---:|
| Usado para sacar la tabla (sus últimas líneas) | 0,91 | 0,31 |
| **Reservado** | **0,87** | **0,31** |

### Prueba 2 · ¿Da la misma tabla castellano en la carta de Gandía? (2026-12-26)

- **Scripts:** `analisis/prueba_gandia.py`
- **Semilla:** 20300002
- **Orden:** `python3 -I analisis/prueba_gandia.py . comprobar`
- **Resultados:** `resultados/prueba2_gandia_comprobar.json`
- **Predicción sellada:** la misma

**Antes de mirar.** Nota de -0,95 o mejor (más cerca de 0 es más castellano), 0,05 por encima de las barajadas, y valor para el 90 % de los signos.

**Resultado.** Se cumple: -0,85, dentro de lo que da la carta de Zúñiga (de -0,89 a -0,85); la mejor barajada, -1,01. La tabla sellada da valor al 97,5 % de los signos.

**Límite de las dos.** Un solo lector, que al copiar los signos ya adivinaba el sistema: la comprobación no es del todo ciega. La prueba 2 dice que sale castellano; que la lectura sea correcta frase a frase se apoya
en el sentido, porque no hay texto de la época con que cotejarla.

## Lectura (2026-12-26)

- En [español](lectura_carta_gandia_1575.md) y en [inglés](lectura_carta_gandia_1575.en.md). Edición línea a línea en `resultados/edicion_gandia.txt`.
- **Tabla de edición:** `analisis/tabla_gandia_1575_v2.py`, la sellada más `7` = o y `lis` = Su Magestad (inferidos del sentido) y nueve palabras que da el texto de la época de la reserva,
  entre ellas `66` = porque (en la sellada, «para que»). Ninguna de esas nueve sale en la carta de Gandía.
- **Los números van por orden alfabético** en las dos series, con y sin raya (comprobado en `analisis/clave_en_readme.py`). Se vio después de la prueba 1.
- **Un cambio en la copia:** 612r.16, `q-` pasa a `9-`: «al servicio». Está en `resultados/transcripcion_v2_gandia.txt`; la v1 no se toca.
- **Cotejo:** `python3 -I analisis/cotejar.py .` compara la edición con la salida de la tabla: 876 letras, 28 líneas, ninguna diferencia fuera de lo marcado como suplido o apartado.
- **Contraste externo:** las cartas de Gandía e Idiáquez a Felipe II del 22, 24 y 30 de octubre (Pacini 2020, n.os 222, 229 y 234) cuentan los mismos hechos: la salida del cardenal, Casale y la petición de órdenes a don Juan.

## Lo que falta por cerrar

- **612r.13** («aquela s i», ¿señoría?), **612v.3** (final del verbo) y **612v.5** (quién escribe «largamente»: un número con raya que empieza por 1; cabría «embaxador», conjetura).
- La carta de Zúñiga del 9 de octubre no se ha editado: su texto ya se conoce por la copia de la época.
- Una revisión por otra persona.
