# Procedencia de los datos

Todas las descargas son del 2026-12-26, con permiso de la persona usuaria para estos siete archivos y ninguno más. Los originales de `raw/` no se tocan.

## Biblioteca Nacional de España, Mss/783, imágenes 521 a 525, 530 y 531

- **Obra:** «Documentos relativos a don Juan de Austria». El visor tiene 639 imágenes.
- **Ficha:** https://bnedigital.bne.es/bd/es/card?id=96dbbaf0-f5b9-43f1-aaf8-6f1d35c6fdc2
- **Derechos** (leídos en el visor): «Obra en dominio público. CC BY 4.0 o equivalente. Atribución a la Biblioteca Nacional de España».
- **Cómo:** botón «Descargar» del visor, «PDF de esta página», de una en una. El servidor llama igual a todos; aquí solo se ha cambiado el nombre
  (`analisis/recoger.py`, que comprueba que no haya repetidos).

| Archivo | Imagen | Folios (izq. / dcha.) | Contenido | Bytes | Dimensiones (px) | Hora | SHA-256 |
|:---|:---:|:---:|:---|:---:|:---:|:---:|:---|
| `raw/bne_mss783_img521.pdf` | 521 | 602v (en blanco) / 603r | Zúñiga, 9 de octubre, en cifra | 2.900.465 | 3260 × 2511 | 09:32 | `13cfffb1b14a5c56485ca7736991fc016f32915548a30128d131ee16ef31758c` |
| `raw/bne_mss783_img522.pdf` | 522 | 603v / 604r | Zúñiga, 9 de octubre, en cifra | 3.216.721 | 3233 × 2514 | 09:33 | `663c501a8fccfedbc0b9ac5007e574872b74665f6f1f8f8b516152e83afb4335` |
| `raw/bne_mss783_img523.pdf` | 523 | 604v / 605r | Zúñiga, 9 de octubre: final en cifra y firma | 2.915.950 | 3244 × 2518 | 09:34 | `e729f9b4f0febd12ab9321e72880990d75c06f72eae198f5cf774bb9c0964cb1` |
| `raw/bne_mss783_img524.pdf` | 524 | 605v (dirección) / 606r | Texto de la época de la del 9 | 3.201.525 | 3295 × 2516 | 09:36 | `42454836e082260c0cf3f66049cda7857d0e19b5169c34cc096f59a9ddf3dcb7` |
| `raw/bne_mss783_img525.pdf` | 525 | 606v / 607r | Texto de la época de la del 9 | 3.464.384 | 3336 × 2561 | 09:36 | `9d6bfa681871909444715afd66ec58b41f40bbbfda640878d3a3f0b7c1ff64e9` |
| `raw/bne_mss783_img530.pdf` | 530 | 611v (dirección de otra carta) / 612r | Gandía, 26 de octubre, en cifra | 2.764.409 | 3160 × 2512 | 09:30 | `605b8f67f52c6afcab004e336b1f328731686f1c7e4bb7b84d75c5dde3f1de82` |
| `raw/bne_mss783_img531.pdf` | 531 | 612v / 614r (en blanco) | Gandía, 26 de octubre: final en cifra, fecha y posdata | 2.664.393 | 3147 × 2531 | 09:31 | `5656b716874b8107fd03cb0efc8ff4d6b4346c9b2de92b1f5e9bd2365582d622` |

**Comprobado:** cada PDF tiene una página; la fotografía se ha extraído sin cambios en `derivados/imgN.jpeg`; no hay repetidos; el contenido de cada página se ha mirado.
**Inferido:** los folios de la izquierda, por la foliación de los rectos.

## Texto castellano de referencia

- `datos/referencia/pg2000_es_quijote.txt`: Cervantes, *Don Quijote*, Project Gutenberg (https://www.gutenberg.org/cache/epub/2000/pg2000.txt). Copiado del proyecto de Londres de 1687 el 2026-12-26, sin descarga nueva. Solo se usa para medir si un texto suena a castellano. SHA-256: `8a3738c61aa507f2319fad526a886c2de74c17c7ba1d64726c53d3591fa62321`.
- A. Pacini, *Fonti spagnole sulla crisi genovese del 1575-1576* (2020), CC BY 4.0: se consulta en el proyecto de París de 1575, donde está su procedencia.
