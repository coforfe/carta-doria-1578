# Felipe II a Juan Andrea Doria, 12 de enero de 1578: «para que sean castigados los culpados»

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).**

> **Estado:**
> - **La carta se lee entera.** De 333 palabras en cifra, 332 salen seguras de los signos. La otra, *vos*, la confirma el borrador en claro.
> - **El borrador existe** ([1411,237](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3583817), lo señaló Dan Bourdeau el 1-1-2027) **y dice lo mismo**: lo comparamos después de publicar la lectura.
> - **La clave no es nuestra.** Es la tabla de la embajada de Génova de 1577, que reconstruyó **Brice Dudout** en Cyphersolver. La hemos aplicado sin cambiar ningún valor.
> - Aviso en Cyphersolver: [5930](https://github.com/dbourdeau/cyphersolver/issues/5930).
> - No hemos encontrado ninguna lectura anterior, pero **hay un libro sin consultar que podría traerla** ([límites](#límites)).
> - **Falta** que la revise una persona experta.

**Ir a:** [Qué dice](#qué-dice-en-español-y-en-inglés) · [Contexto y personajes](#contexto-histórico-y-personajes) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Recuento y pruebas](#recuento-y-pruebas) · [Límites](#límites) · [Reproducirlo](#cómo-reproducirlo)

## Resumen

*1 de enero de 2027.*

Felipe II contesta a **Juan Andrea Doria**, el genovés que manda galeras a su sueldo. Cuatro renglones van en castellano corriente y todo lo demás en cifra. Trata de cinco cosas:

- **Génova tiene un nuevo dux.** El Rey ya lo sabía y le ha escrito para darle el parabién.
- **Hay que castigar a los de la conjuración**, por la tranquilidad de la república y por su libertad. Pide a Doria que ayude.
- **Nada de embajadores de otros príncipes en Génova.** Que lo estorbe «por todas las vías posibles».
- **Algo pasó en Portoferraio** entre la infantería española y la gente del lugar. El Rey lo está mirando: «cierto es de consideración».
- **Galeras y dinero.** Las de Doria, que pasen el invierno en Savona y estén listas para salir temprano. En una galera que ha llegado a Cataluña va dinero para su hermano, don Juan de Austria, y algo a cuenta de lo que debe a Doria.

La carta está en el Archivo General de Simancas, EST,LEG,1411,238, y se ve en [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3583832). Son dos páginas. El catálogo la llama «minuta», pero está firmada «Yo el Rey» y dice «Duplicada»: es un segundo ejemplar de la carta.

«Cifra», «clave» y «descifrar» se refieren aquí solo a este texto del siglo XVI.

## Qué dice, en español y en inglés

En **negrita**, lo cifrado. Ortografía y puntuación regularizadas. El texto tal como sale de la tabla, renglón por renglón, está en [`resultados/renglones.txt`](resultados/renglones.txt).

| Español | Inglés |
|:---|:---|
| Don Felipe, por la gracia de Dios Rey de España, de las Dos Sicilias, de Jerusalén, etc. Ilustre fiel y amado nuestro: todas las cartas que me habéis escrito estos días, hasta la última de 9 del pasado, he recibido, y os agradezco mucho el cuidado que tenéis de avisarme de lo que entendéis convenir a mi servicio. | Don Philip, by the grace of God King of Spain, of the Two Sicilies, of Jerusalem, etc. Illustrious, faithful and beloved: I have received all the letters that you have written to me these days, up to the last, of the 9th of last month, and I thank you much for the care you take to inform me of what you understand to suit my service. |
| **He visto lo que me escribís sobre lo de la persona que los de esa república han elegido por nuevo dux, y he holgado que me hayáis advertido de lo que entendéis de él; y yo, luego que se entendió su elección, le mandé escribir, como se acostumbra, dándole el parabién de ella.** | **I have seen what you write to me about the person whom those of that republic have elected as the new Doge, and I am glad that you have told me what you understand of him; and as soon as his election was known, I had a letter written to him, as is the custom, congratulating him on it.** |
| **En lo que toca a las cosas de la conjuración, yo escribo de continuo a mis embajadores que vayan haciendo todos los oficios que convinieren con los de esa república para que sean castigados los culpados, pues es lo que principalmente importa para la quietud de ella y conservación de su libertad; y así os ruego que a este fin hagáis también vos por vuestra parte las diligencias que os parecieren a propósito.** | **As for the matter of the conspiracy, I write continually to my ambassadors to go on taking every suitable step with those of that republic so that the guilty may be punished, since that is what chiefly matters for its quiet and for the preservation of its freedom; and so I ask you to do for this end, on your part as well, whatever seems to you to the purpose.** |
| **Paréceme muy bien lo que escribís, que en esa república no haya embajadores de otros príncipes; y así os encargo que [vos] por vuestra parte, si se tratare de ello, lo estorbéis por todas las vías posibles, que yo también escribo a mis embajadores que estén advertidos de ello para hacer lo mismo.** | **What you write seems very good to me, that there should be no ambassadors of other princes in that republic; and so I charge [you], on your part, should it be discussed, to hinder it by every possible means, for I am also writing to my ambassadors to be on their guard about it and do the same.** |
| **La información de lo que pasó en Portoferraio entre la infantería española y los de la tierra se ha recibido, y quedo mirando lo que será bien hacer en aquello, que cierto es de consideración; y vos habéis hecho muy bien de avisarme de lo que sobre ello os dijo Andrea Lercaro.** | **The report of what happened at Portoferraio between the Spanish infantry and the people of the place has been received, and I am considering what it will be well to do about it, for it is certainly a serious matter; and you have done very well to inform me of what Andrea Lercaro told you about it.** |
| **Muy bien será que vuestras galeras invernen en Savona; y la que vino con el almirante llegó ya a Cataluña, y en ella he mandado que se envíe cantidad de dinero para provisión de mi hermano, y que a vos también se os provea y envíe en ella misma a cuenta de lo que se os debe.** | **It will be very well for your galleys to winter at Savona; and the one that came with the admiral has already reached Catalonia, and I have ordered that a sum of money be sent in her to supply my brother, and that you too be provided for, and sent something in the same galley, on account of what is owed to you.** |
| **Yo os encargo mucho que hagáis que vuestras galeras, y las demás de particulares que andan a mi sueldo, se pongan a punto y lo estén para salir con ellas temprano adonde conviniere; que esta misma orden he enviado a Nápoles y a Sicilia, para que se haga lo mismo de las de aquellos reinos.** | **I charge you earnestly to see that your galleys, and the others belonging to private owners that are in my pay, are made ready, and stay so, to sail with them early to wherever may be needed; for I have sent this same order to Naples and to Sicily, so that the same may be done with those of those kingdoms.** |
| De Madrid, a 12 de enero 1578. Yo el Rey. | From Madrid, 12 January 1578. I the King. |

Notas:

- **«[vos]» (renglón 1.20).** El primer trazo parece la letra *v*, pero podría ser un 20, que daría «pos». El sentido pide «vos». Es la única palabra que damos por dudosa.
- **Siete signos llevan un 2 pequeño encima.** Así anulaba el secretario lo escrito de más, y no se leen: 65, 56, 11, *o*, *p*, *e* y *lo*.
- **«Quescrivís»** va escrito en una pieza (renglón 1.18): que escrivís.

## Contexto histórico y personajes

**El nuevo dux.** Giovanni Battista Gentile Pignolo fue elegido [el 19 de octubre de 1577](https://en.wikipedia.org/wiki/Giovanni_Battista_Gentile_Pignolo), tres meses antes. La carta no lo nombra; la fecha no deja otro (inferido).

**La conjuración.** En diciembre de 1576 se descubrió en Génova la de [Bartolomeo Coronata](https://www.treccani.it/enciclopedia/bartolomeo-coronata_(Dizionario-Biografico)/). Los presos tenían amistades poderosas, y una sentencia de julio de 1577 los dejaba en libertad vigilada. Así se entiende que el Rey insista en el castigo. Que se refiera a esta es una inferencia nuestra. Doria le había escrito de ella en septiembre de 1577, en [tres cartas de la misma cifra](https://github.com/dbourdeau/cyphersolver/tree/main/targets/genova1580/idiaquez1577/doria1577).

**Portoferraio**, en la isla de Elba, era de los Médici. No hemos encontrado ninguna noticia publicada de lo que pasó allí: **NO VERIFICADO**.

**Quién es quién**

- *Escribe:* **Felipe II**.
- *Recibe:* **[Juan Andrea Doria](https://historia-hispanica.rah.es/biografias/14028-juan-andrea-doria)**, que alquilaba sus galeras al Rey.
- *Se menciona a:* **«mi hermano»**, [don Juan de Austria](https://es.wikipedia.org/wiki/Juan_de_Austria), entonces en los Países Bajos (inferido); **Andrea Lercaro**, que informó a Doria de lo de Portoferraio; y **«el almirante»**, que no sabemos quién es.

## La clave y el sistema de cifrado

Cada signo es una sílaba. El **número** da la consonante; la **marca** que lleva detrás, la vocal; y el **rasgo** de encima, la consonante que cierra la sílaba.

Ejemplo: `25i_` `24o` = *vis-to*. 25 es *v*, el lazo es *i*, la raya de encima es *s*; 24 es *t*, el gancho es *o*.

| Número | 2 | 6 | 7 | .7 | 8 | 11 | 12 | 13, 14 | 15 | 16 | 17 | 20 | 21 | 22 | 23 | 24 | 25 | 27 | 28 | 29 |
|:---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Vale | f | d | c | ch | b | g | h | j, y | l | m | n | p | qu | r | s | t | v | x | y | z |

| Número | 30 | 31 | 32 | 35 | 36 | 10 | 4 | 18 |
|:---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Vale | br | cr | dr | pr | tr | a | e | o |

| Detrás | cruz `+` | punto `.` | lazo `i` | gancho `o` | palito `u` |
|:---|:-:|:-:|:-:|:-:|:-:|
| Vale | a | e | i | o | u |

| Encima o debajo | `^` | raya `_` | tilde `v` | ´ `'` | ` `` ` `` ` | dos puntos `:` | raya debajo `=` | un 2 pequeño `²` |
|:---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Vale | n | s | r | l | m | letra doble; con n, ñ | la r pasa a l | signo anulado |

- **Letras sueltas.** También valen por sí mismas, con las mismas marcas: `di` `17.` `22o` = *di-ne-ro*. En los cuatro últimos renglones son la mitad de los signos.
- **Palabras en código:** `Zom` para, `Zum` para que, `Lo` cosa, `de` como, `1` con una cruz encima, particular.
- **De dónde sale cada valor.** Casi todos son de Brice Dudout, que los sacó de cartas de 1577 con su descifrado de la época. Las letras sueltas, el acento de la *m*, la letra doble, la raya de debajo y las palabras `Zum`, `Lo` y `de` las añadimos en [1581](https://github.com/coforfe/carta-sfondrato-1581). El 14 y «particular» están en la carpeta [`doria1577`](https://github.com/dbourdeau/cyphersolver/tree/main/targets/genova1580/idiaquez1577/doria1577). Lo único visto aquí es la letra *x* suelta, que vale *x* (embaxadores, dixo).
- Es la misma cifra que [Cp.30](https://github.com/dbourdeau/cyphersolver/tree/main/targets/genova1580), la de la [carta de Farnesio de 1580](https://github.com/coforfe/carta-farnesio-1580), según el repaso de Cyphersolver.

La tabla que usa el programa está en [`analisis/tabla_genova_1577.py`](analisis/tabla_genova_1577.py).

## Recuento y pruebas

| | Número |
|:---|:---:|
| Signos | 660 |
| Signos anulados por el secretario | 7 |
| Palabras en cifra | 333 |
| Palabras seguras | 332 (99,7 %) |
| Palabras dudosas | 1 |
| Palabras sin leer | 0 |
| Letras iguales a las del borrador en claro | 1.399 de 1.404 |

- **Comprobado: no es casualidad.** Medimos cuánto se parece la lectura al castellano, con las secuencias de cuatro letras del *Quijote*. La tabla da −2,01. La mejor de 1.000 tablas con los mismos valores barajados da −3,46 (semilla 20280101). Medida hecha después de leer.
- **Comprobado: la tabla es anterior a esta lectura.** Se hizo con otras cartas y no se ha ajustado a esta.
- **Comprobado con la historia publicada:** el dux nuevo y la conjuración encajan con la fecha. Lo buscamos después de leer.

## Límites

- **Puede estar ya impresa.** Rafael Vargas-Hidalgo publicó en 2002 la correspondencia de Felipe II con los Doria ([*Guerra y diplomacia en el Mediterráneo*](https://books.google.com/books/about/Correspondencia_in%C3%A9dita_de_Felipe_II_co.html?id=fCpL0AEACAAJ), Polifemo). No lo hemos consultado: **NO VERIFICADO**. Quien tenga el libro puede comprobar la lectura con él.
- **Comprobado: el borrador en claro dice lo mismo.** La primera versión de esta página decía que no lo habíamos encontrado. Está en el número anterior del legajo, [EST,LEG,1411,237](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3583817), con la nota «cifra toda» al margen. Lo copiamos después de cerrar la lectura ([copia](transcripcion/minuta_1411_237.txt), [comparación](resultados/comparacion_minuta.json)): solo cambian la ortografía y un «se» («si [se] tratare dello»). Donde dudábamos, pone «y assi os encargo que **vos** por vuestra parte». Así que esta carta no estaba perdida: su texto se conservaba en claro al lado.
- **Una sola copia.** Los signos los ha copiado un modelo de IA (Claude), que conocía la tabla, con un repaso de veinte sitios. No hay una segunda copia independiente.
- **Ninguna persona experta** ha revisado la lectura.

## Cómo reproducirlo

1. Cómo se copian los signos: [`analisis/protocolo_transcripcion.md`](analisis/protocolo_transcripcion.md). La copia: [`transcripcion/carta_v1.txt`](transcripcion/carta_v1.txt).
2. Lectura y recuento: `python3 -I analisis/leer_carta.py .`
3. Control: `python3 -I analisis/control_barajado.py . RUTA_QUIJOTE.txt`. El texto es el [número 2000 del Proyecto Gutenberg](https://www.gutenberg.org/ebooks/2000).

## Créditos

- Documento: España. Ministerio de Cultura. Archivo General de Simancas, EST,LEG,1411,238, [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3583832). Aquí no se reproduce ninguna imagen.
- Clave: **Brice Dudout**, con valores de la carpeta `doria1577` y de coforfe, en [Cyphersolver](https://github.com/dbourdeau/cyphersolver). También localizó la carta (ficha [842](https://cyphersolver.com/solve/842.html)).
- Texto, CC BY 4.0; programas, MIT.
