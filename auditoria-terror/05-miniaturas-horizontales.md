# Los Ecos de la Frecuencia: miniaturas horizontales (16:9)

Fecha: 13 de diciembre de 2026 · Agente: `director-creativo-terror`
Fuentes: `04-titulos-propuestos.md` (sección 2: títulos recomendados y concepto breve de cada miniatura), `01-auditoria-fase2-publica.md` (H1, H2, H3, "Lo que funciona"), `datos/miniaturas_videos_largos.jpg`, `datos/muestras_shorts.jpg`.

> **Límite de este documento:** no conozco las tramas. Cada miniatura sale solo de lo que ya
> está publicado (título, arte actual) y del concepto fijado en `04`. Todo lo que depende de
> la historia va marcado **[VERIFICAR CON GUION]**: si el dato no está en el relato, ese
> elemento no se usa. Una miniatura debe poder cumplirse en el primer minuto del video.
>
> `03-biblia-de-marca.md` todavía no existe. La sección 1 es la propuesta para fijarla ahí.

---

## 1. Sistema de miniaturas de marca

Lo que ya funciona y se conserva (auditoría, "Lo que funciona"): arte generado, paleta fría azul-verde, niebla, y el verde "frecuencia" de la onda del teléfono. El sistema convierte esa estética, que hoy es casual, en una plantilla que se reconozca en el feed sin leer el nombre del canal.

La idea en una línea: **escenas de noche frías y sin caras, con un solo punto de luz, y el texto siempre encima de una onda verde.**

### 1.1 Retícula 1280×720

Trabaja el archivo a 1280×720 (o a 1920×1080 y luego reduce; todas las cifras de abajo son para 1280×720).

```
x:  0   64        427            853        1104 1216 1280
y:0 +---------------------------------------------------+
    |   ·  (margen 64)                  [precaución   ]  |
 64 |   +-----------------+-----------------+-------+    |   iconos hover
    |   | COLUMNA TEXTO A |                 | COL.  |    |   x 1160-1280
    |   |  x 64-560       |                 | TEXTO |    |   y 0-96
240 |---|------ · (427,240) -------- (853,240) · ---|----|
    |   |  y 72-420       |                 | B     |    |
    |   |                 |  zona del foco  |x 720- |    |
480 |---|------ · (427,480) -------- (853,480) · 1216|----|
    |   |                                         |      |
600 |   +---- franja baja: sin texto ni foco -----+      |
    |                                         +----------+
640 |                                         | DURACIÓN |
    |                                         |1104-1280 |
720 +-----------------------------------------+640-720---+
```

| Zona | Píxeles (x · y) | Regla |
|---|---|---|
| **Margen de seguridad** | 64 px a izquierda y derecha, 64 px arriba, 120 px abajo | Nada importante fuera. El borde inferior lo tapan la barra de progreso roja (vídeos empezados) y el sello de duración. |
| **Líneas de tercios** | verticales x = 427 y 853 · horizontales y = 240 y 480 | El foco va en uno de los cuatro puntos fuertes: (427,240), (853,240), (427,480), (853,480). |
| **Zona del foco** | caja de unos 320×360 px centrada en el punto fuerte elegido; siempre dentro de x 160–1040, y 96–600 | Es la parte más luminosa o más nítida de la imagen. Solo una. |
| **Columna de texto A (izquierda)** | x 64–560 · y 72–420 | Se usa cuando el foco está en el tercio derecho. |
| **Columna de texto B (derecha)** | x 720–1216 · y 96–420 | Se usa cuando el foco está en el tercio izquierdo. Empieza en y 96 para no quedar bajo los iconos de "Ver más tarde / Añadir a la cola" que salen arriba a la derecha al pasar el ratón (zona de precaución x 1160–1280, y 0–96). |
| **Zona prohibida: sello de duración** | x 1104–1280 · y 640–720 (176×80, el sello real mide ~160×60 más su margen) | Ni texto, ni foco, ni la onda de marca. Solo fondo oscuro sin detalle. |
| **Franja baja** | y 600–720, todo el ancho | Sin texto. Puede haber imagen (suelo, agua, mesa), nunca información. |

Texto y foco **siempre en lados opuestos** de la línea x = 640. Esa separación es la que hace que las cinco miniaturas se vean de la misma familia.

### 1.2 Paleta

| Nombre | HEX | Para qué | Cuándo |
|---|---|---|---|
| Noche | `#0B1418` | Fondo, sombras profundas | Siempre. Es el negro de la marca: azul-verde, nunca negro puro `#000000`. |
| Roca / sombra media | `#1C2E34` | Volúmenes: árboles, roca, muros | Siempre. Separa formas del fondo sin iluminarlas. |
| Niebla densa | `#4E6870` | Niebla en penumbra, cielo nocturno | Siempre. Es el tono de fondo donde se apoya el texto si no hay roca oscura. |
| Niebla con luz | `#A9BEC2` | Niebla tocada por la luz, contraluces | Solo alrededor del foco, para despegarlo del fondo. |
| Verde frecuencia | `#3DFF7A` | La onda de marca y todo lo que sea señal, sonido o aparato (pantalla del teléfono, grabadora, radio) | Solo para la onda y para objetos que emiten sonido o señal en la historia. **Nunca** en cielos, niebla ni texto. Máximo ~5 % de la superficie, salvo en "La llamada". |
| Ámbar de ventana | `#F2A541` | Luz humana: ventana, foco, vela, lámpara | Solo cuando hay refugio humano en la escena. Máximo ~5 % de la superficie. Es lo cálido que hace que el frío se note. |
| Luz fría anómala | `#9ADFFF` | Luz que no debería estar (Zimapán) | Solo si la anomalía es luminosa. Opcional, no en todos los videos. |
| Texto | `#F2EEE6` | Texto en pantalla (blanco roto) | Siempre. Nunca blanco puro: el blanco roto evita que el texto "brille" más que el foco. |
| Contorno y sombra del texto | `#05090B` | Contorno y sombra | Siempre detrás del texto. |

Prohibido: rojo de alarma, amarillo saturado, morado y degradados de colores. El rayo morado de la miniatura actual de Zimapán se sustituye por la luz fría `#9ADFFF`.

### 1.3 Tipografía

- **Familia:** **Oswald** (Google Fonts, licencia OFL, gratis para uso comercial). Es condensada: caben 2 o 3 palabras grandes en una columna de 500 px. Tiene ¿, ¡, tildes y Ñ en mayúscula.
- **Peso:** Bold 700. SemiBold 600 solo si una palabra larga no cabe.
- **Caja:** MAYÚSCULAS, interletraje +2 %, interlineado 0,95.
- **Tamaño:** mínimo **120 px** de cuerpo, recomendado 150–180 px. La regla que manda es la medida, no el número de la fuente: **la altura de una mayúscula (p. ej. la "E") debe medir al menos 85 px** en el lienzo 1280×720. A 168 px de ancho (la miniatura más pequeña del móvil, escala 0,13) eso queda en ~11 px, que es el mínimo que se lee de un vistazo.
- **Líneas:** máximo 2. Máximo 4 palabras en total.
- **Color:** `#F2EEE6`.
- **Contorno:** 3 px `#05090B`, por fuera.
- **Sombra:** `#05090B` al 70 %, desplazamiento 0 / 8 px, desenfoque 24 px.
- **Apoyo de fondo:** si el texto cae sobre niebla, pon detrás un degradado radial `#0B1418` al 60 %, sin bordes visibles. El fondo local debe quedar en `#4E6870` o más oscuro (contraste ≥ 7:1, medible con un cuentagotas y cualquier calculadora de contraste).
- **Alineación:** a la izquierda en la columna A, a la derecha en la columna B (el texto "mira" hacia el foco).

### 1.4 Elemento de marca: la onda

Una **línea de onda verde** que va **siempre justo debajo del texto**, como si el texto fuera lo que se captó en la frecuencia. Texto + onda forman un solo bloque, el "sello de transmisión".

- **Forma:** línea plana → una ráfaga corta de 5 a 7 picos irregulares en el centro (como la onda del teléfono de la miniatura actual) → línea plana. Los picos no son simétricos.
- **Tamaño:** ancho = 70 % de la línea de texto más larga (mínimo 240 px, máximo 420 px); alto total de los picos 36 px; trazo de **8 px** (a 168 px de ancho queda en ~1 px; con menos desaparece).
- **Color:** `#3DFF7A`, con resplandor exterior del mismo color, 12 px, al 50 %.
- **Posición:** 16 px por debajo de la línea base del texto, alineada al mismo lado que el texto (izquierda en columna A, derecha en columna B).
- **Sin texto:** si una miniatura va sin texto, la onda queda sola en la columna de texto, a la altura y = 300.
- **Por qué no compite con el foco:** va siempre en la mitad opuesta al foco, es una línea fina y el verde no se repite en ningún otro elemento de la imagen (salvo en "La llamada", donde la onda del teléfono y la de marca riman a propósito).
- **No** se pone el nombre ni el logo del canal en la miniatura: YouTube ya lo muestra debajo.

### 1.5 Reglas

1. **Un solo foco.** Una forma o una luz. Si al entrecerrar los ojos ves dos puntos de atención, quita uno.
2. **Máximo 4 palabras.** Mejor 2 o 3.
3. **El texto no repite el título.** Añade lo que el título no dice: cuándo, cuántos, la pregunta, la negación del narrador (es la lógica de `04`).
4. **Contraste:** el foco es lo más claro (o lo más nítido) de la imagen; el texto es lo más claro de su columna.
5. **Prueba en gris:** convierte a escala de grises. El foco y el texto deben seguir separándose del fondo. El verde y el ámbar no pueden ser lo único que distingue algo: si el foco desaparece en gris, sube su luminosidad.
6. **Sin cara de susto genérica.** Nada de rostros gritando, ojos en primer plano ni "manos en la cara". Las figuras van de espaldas, a contraluz o lejos. El canal asusta con lugares, no con muecas.
7. **Sin flechas, círculos rojos, emojis ni marcos.**
8. **Sin franjas negras** ni imagen vertical dentro del 16:9 (es el problema H1).
9. **Sin sangre ni violencia gráfica**, y ningún menor como figura reconocible (políticas de YouTube sobre contenido sensible en miniaturas).
10. **Honestidad:** no aparece nada que el video no cumpla. Si un elemento está marcado [VERIFICAR CON GUION] y no se ha confirmado, se quita de la imagen.
11. **Sin texto generado por IA dentro de la imagen.** El texto, la onda y cualquier interfaz (pantalla del teléfono) se añaden después en el editor.

### 1.6 Lista de verificación antes de subir

- [ ] Archivo 1280×720 (o 1920×1080), JPG o PNG, dentro del límite de peso que indique Studio.
- [ ] **Vista a 168 px de ancho:** reduce la imagen a 168×95 y mírala a un brazo de distancia. ¿Se lee el texto? ¿Se entiende cuál es el foco en menos de 1 segundo?
- [ ] **Escala de grises:** foco y texto siguen destacando.
- [ ] **Zonas:** nada en x 1104–1280 / y 640–720; el texto no está debajo de los iconos de arriba a la derecha (x 1160–1280, y 0–96); nada importante por debajo de y 600.
- [ ] **Junto a la competencia:** pega tu miniatura en una cuadrícula con 3 miniaturas de canales grandes de "historias de terror" que salgan al buscar el mismo tema. ¿La tuya se distingue? (Lo normal es que ellos usen rojos y caras; la tuya debe destacar por ser la única fría y silenciosa, pero no debe parecer un hueco negro.)
- [ ] **Modo oscuro** (fondo de YouTube `#0F0F0F`): la imagen no se funde con el fondo. Al menos un borde (normalmente el de la niebla) debe tener tonos medios, no `#0B1418` de borde a borde.
- [ ] **Modo claro** (fondo blanco): el texto no se pierde y la miniatura no parece "apagada"; si lo parece, sube la niebla con luz alrededor del foco.
- [ ] **Coherencia con el título:** título + miniatura se leen como una sola frase y no dicen lo mismo dos veces.
- [ ] **Promesa cumplible:** todo lo que se ve ocurre en el primer minuto o es el lugar donde ocurre.
- [ ] **Serie:** junto a las otras miniaturas del canal, ¿se nota que son de la misma familia (paleta, bloque texto + onda en el lado opuesto al foco)?

### 1.7 Estilo base para los prompts

Todos los prompts de la sección 2 comparten este bloque de estilo. Pégalo al final de cada uno:

```
dark cinematic digital painting, photorealistic textures, night scene, cold teal and blue-green palette, deep blue-black shadows (#0B1418), volumetric fog, low-key lighting, single strong light source, muted desaturated colors, subtle film grain, quiet and ominous mood, no people facing the camera, wide 16:9 composition
```

Negative prompt base (añade a cada uno los específicos):

```
text, letters, words, numbers, captions, subtitles, watermark, logo, signature, frame, border, black bars, vertical format, split screen, collage, blood, gore, screaming face, close-up face, jump scare face, glowing red eyes, red color, purple, magenta, oversaturated, neon colors, cartoon, anime, 3d render look, plastic skin, extra limbs, deformed hands, blurry focal subject, lens flare overload, HDR halos
```

Uso según herramienta: en Midjourney añade `--ar 16:9 --style raw --no text, letters, watermark`; en Flux, SDXL o Ideogram pide 1344×768 o 1920×1080 y pon el negative prompt en su campo. En las que no tienen campo negativo (DALL·E, Gemini/Imagen), añade al final: `No text or lettering anywhere in the image.`

**Antes de reaprovechar arte:** la imagen de `datos/` es una captura pequeña. Hacen falta **los archivos originales a resolución completa** de cada miniatura vertical [VERIFICAR: dónde están]. Con un original de 1080×1920, la imagen escalada a 720 px de alto mide 405 px de ancho: el resto del lienzo (875 px, el 68 %) tendría que inventarlo la herramienta de relleno. Por eso en casi todos los casos recomiendo regenerar con el prompt y usar el arte vertical como referencia de estilo (Midjourney `--sref`, "image prompt" o "style reference" en otras herramientas), no como base.

---

## 2. Los cinco videos largos

Coordenadas sobre 1280×720. "Foco" = caja aproximada del elemento principal.

---

### 2.1 `cCizAX2N8W4` · Mineral del Chico

**Título recomendado:** `En el bosque de Mineral del Chico, algo me venía siguiendo | Relato de terror`

**Concepto:** un sendero entre oyameles con niebla, y al fondo una figura alta quieta entre dos troncos que no se ha ido. **Emoción:** sentirse observado; la incomodidad de ver algo que no debería estar ahí y no saber si se acerca.

**Composición**
- Cámara a la altura de los ojos, como si el espectador fuera el narrador mirando hacia atrás.
- **Foco:** la silueta en el punto fuerte superior derecho, caja x 800–920, y 200–520 (unos 320 px de alto, estrecha). Detrás de ella, un parche de niebla con luz (`#A9BEC2`) para que se recorte **oscura sobre claro**: así funciona en gris y a 168 px aunque la figura sea "apenas más oscura que el bosque" (como pide `04`).
- **Línea que guía:** el sendero entra por abajo al centro (x 520–760, y 720) y sube en curva hasta los pies de la silueta.
- **Texto:** columna A, x 64–520, y 96–300, alineado a la izquierda, 2 líneas cortas. Onda debajo, y ≈ 330.
- Troncos oscuros en primer plano a la izquierda (x 0–200) para enmarcar el texto. Esquina inferior derecha: suelo de bosque en sombra.

**Texto en pantalla**
- **A:** `SEGUÍA AHÍ` (de `04`). Una línea si cabe a 160 px de cuerpo; si no, `SEGUÍA / AHÍ`.
- **Alternativa B:** `VENÍA DETRÁS` (sale de la premisa del título: "me venía siguiendo").
- Nota: `04` ya reserva este video para la prueba de título "con lugar / sin lugar" con la misma miniatura. La prueba de texto de miniatura va **después**, no a la vez.

**Colores dominantes:** Noche `#0B1418`, Roca `#1C2E34`, Niebla densa `#4E6870`, Niebla con luz `#A9BEC2` solo detrás de la figura. Sin ámbar (no hay refugio humano) y sin verde salvo la onda.

**Reaprovechar el arte vertical:** **regenerar.** La miniatura vertical actual es un interior oscuro con figuras, no un bosque, así que no sirve como base. Si el clímax pasa dentro de una cabaña, se puede valorar esa escena en vez del sendero (nota de `04`) **[VERIFICAR CON GUION]**; en ese caso se escribe otro prompt con la misma retícula.

**Prompt**
```
A narrow dirt trail winding uphill through a dense sacred fir (oyamel) forest in the mountains of Hidalgo, Mexico, at night, seen from eye level as if someone turned around to look back. Low fog hangs between the trunks. On the right third of the frame, far up the trail, a tall dark humanoid silhouette stands perfectly still between two tree trunks, featureless, no face visible, its outline crisp against a patch of pale moonlit fog behind it; everything else is slightly out of focus. Dark tree trunks frame the left side, leaving the upper-left area as calm, dark, empty negative space. Trail curves from the bottom center toward the figure. The bottom-right corner is dark forest floor with no detail. [ESTILO BASE]
```
Negative específico: `multiple figures, glowing eyes, monster, horns, claws, daylight, autumn colors, flashlight beam, person in foreground` + [NEGATIVE BASE]

---

### 2.2 `Sc6RaqVSwOY` · El peso del aire

**Título recomendado:** `En esa casa el aire pesaba, y no era por la niebla | Relato de terror` **[VERIFICAR CON GUION]**. Mientras no se verifique: `El peso del aire en la casa de la niebla | Relato de terror`.

**Concepto:** una casa de madera en la ladera, tragada por la niebla, con una sola ventana encendida y alguien sentado dentro a contraluz. **Emoción:** encierro y opresión lenta; la casa es el único refugio y es justo donde está lo que pesa.

**Composición**
- **Foco:** la ventana encendida, en el punto fuerte superior izquierdo, caja x 340–480, y 220–360. Dentro, una figura sentada, solo contorno oscuro contra el ámbar.
- **Casa:** tercio izquierdo, x 60–540, y 140–620, ligeramente en contrapicado para que parezca que pesa.
- **Niebla:** entra desde la derecha en capas horizontales, densa abajo y en penumbra (`#4E6870`) arriba.
- **Texto:** columna B, x 760–1200, y 110–300, alineado a la derecha. Detrás, el degradado radial oscuro (la niebla clara mataría el texto en la prueba de gris). Onda debajo, alineada a la derecha, y ≈ 330.
- Esquina inferior derecha: niebla baja oscura sin detalle.

**Texto en pantalla**
- **A:** `NO ERA NIEBLA` **[VERIFICAR CON GUION]** (de `04`). Si no se confirma, **sin texto** y solo la onda en la columna B.
- **Alternativa B:** `¿QUIÉN ESTÁ DENTRO?` La figura de la ventana ya está en el arte publicado y la pregunta no afirma nada. Si el guion dice quién es (p. ej. alguien de la familia), se puede concretar **[VERIFICAR CON GUION]**.
- Si el título que se publica es el provisional ("…en la casa de la niebla"), no uses `NO ERA NIEBLA` (contradiría el título sin que el video lo haya confirmado): usa la B.

**Colores dominantes:** Niebla densa `#4E6870` y Niebla con luz `#A9BEC2` (la niebla manda en esta pieza), Roca `#1C2E34` en la madera, un solo punto Ámbar `#F2A541` en la ventana.

**Reaprovechar el arte vertical:** el arte actual (casa de madera en ladera, ventana encendida con figura) coincide con el concepto. Dos caminos:
1. **Extender el lienzo con relleno generativo (outpainting):** coloca el original escalado a 720 px de alto con la ventana en x ≈ 400 y deja que la herramienta rellene la niebla a la derecha. Funciona bien porque lo que hay que inventar es casi solo niebla, que es fácil de rellenar sin costuras.
2. Regenerar con el prompt usando el vertical como referencia de estilo.

**Recomiendo el 1 (outpainting)**, y el 2 solo si se nota la costura o la casa queda pequeña.

**Prompt** (para regenerar, o como texto guía del outpainting)
```
An old two-story wooden house with a porch, built on a steep forested mountainside in Hidalgo, Mexico, at night, swallowed by heavy layered fog. The house occupies the left third of the frame, seen from a slightly low angle so it feels heavy and oppressive. Only one window is lit with warm amber light; inside, a single seated human silhouette is visible in backlight, no face, no detail. Thick fog rolls in from the right side in horizontal layers, darker blue-grey at the top right, leaving the upper-right area as soft, dim, empty negative space. Pine silhouettes faintly visible in the fog. The bottom-right corner is dark low fog with no detail. [ESTILO BASE]
```
Negative específico: `multiple lit windows, figure at the door, ghost transparent figure, chimney fire, bright moon, stars, people outside` + [NEGATIVE BASE]

---

### 2.3 `OJhRzDZDd1U` · Sombras de mujeres (3:13)

**Título recomendado:** `Vi sombras de mujeres en mi patio y sabían mi nombre | Relato de terror`

**Concepto:** una fila de figuras femeninas oscuras baja por la ladera en diagonal hacia una casita con la ventana encendida. **Emoción:** amenaza que avanza despacio; vienen todas y vienen hacia ti.

**Composición**
- **Diagonal:** la fila de figuras empieza arriba a la izquierda (x ≈ 100, y ≈ 80) y baja hasta la casita, de más pequeñas a más grandes. Entre 6 y 9 figuras, separadas de forma irregular.
- **Foco:** la casita, en el punto fuerte inferior derecho, caja x 740–960, y 390–580, con la ventana ámbar en (853,480).
  Ajuste respecto a `04`: allí dice "abajo a la derecha". Se mantiene, pero **en el punto de tercios, no en la esquina**, porque la esquina es la zona del sello de duración (x 1104–1280, y 640–720). Lo que queda a la derecha y debajo de la casita es pasto oscuro.
- **Patio:** el título dice "en mi patio". Si el patio tiene barda, cerca de piedra o tendedero, ponlo delante de la casita y haz que las dos últimas figuras ya estén dentro **[VERIFICAR CON GUION: cómo es el patio y si llegan a entrar]**. Sin verificar, las figuras se quedan en la ladera, fuera del patio.
- **Texto:** columna B, en el cielo vacío, x 820–1200, y 110–260, alineado a la derecha. Onda debajo, y ≈ 290. El texto queda encima de la casita, en el mismo lado: es la única excepción a "texto y foco en lados opuestos", y funciona porque la diagonal de figuras llena el lado izquierdo; mantén al menos 120 px de cielo vacío entre la onda y el tejado.

**Texto en pantalla**
- **A:** `3:13 A.M.` (de `04`; la hora sale del título y pasa a la imagen). Grande: 180 px de cuerpo.
- **Alternativa B:** `ERAN MUCHAS` (lo que la imagen enseña y el título no dice).

**Colores dominantes:** Noche `#0B1418` y Niebla densa `#4E6870` en el cielo y la ladera, figuras en Noche puro contra niebla más clara, un punto Ámbar `#F2A541` en la ventana. Luna opcional, pequeña, sin competir con la ventana.

**Reaprovechar el arte vertical:** el arte actual ya tiene la fila de figuras bajando la ladera y la casita con la ventana encendida, pero en vertical la diagonal es casi recta de arriba abajo y en 16:9 tiene que ir de izquierda a derecha. Recortar no sirve (o pierdes las figuras o pierdes la casa), y extender el lienzo deja la fila amontonada en el centro. **Recomiendo regenerar** con el prompt y el vertical como referencia de estilo, para conservar el aspecto de las figuras (alargadas, sin cara, envueltas).

**Prompt**
```
A misty mountainside at night in rural Hidalgo, Mexico, with scattered pine trees. A long line of seven tall, dark, veiled female silhouettes, featureless, wearing long dresses and shawls (rebozos), walks slowly in single file down the hillside along a diagonal from the upper left to the lower right, smaller in the distance and larger as they get closer. At the end of the diagonal, in the lower-right third but not touching the corner, a small adobe house with a tiled roof and one window glowing warm amber. The upper-right sky is empty, dark blue-grey fog, clean negative space. Figures are solid black shapes against lighter fog, no faces, no glowing eyes. The bottom-right corner is dark grass with no detail. [ESTILO BASE]
```
Negative específico: `faces, visible eyes, skeletons, La Catrina, Day of the Dead makeup, white dresses, transparent ghosts, floating figures, crowd, house in the corner, stars, big bright moon` + [NEGATIVE BASE]

---

### 2.4 `AwSub9txEWU` · Zimapán

**Título recomendado:** `Perdí seis horas en la presa de Zimapán | Relato de terror`

**Concepto:** el cañón de la presa de noche; una lancha pequeña con una persona de espaldas, y arriba a la derecha una luz en el cielo que no se explica. **Emoción:** desorientación y vacío; la escala del lugar hace que la persona parezca a merced de algo.

**Composición**
- Paredes de roca a ambos lados, en sombra (`#1C2E34`), formando un embudo hacia la luz.
- **Foco:** la luz, en el punto fuerte superior derecho, caja x 760–1000, y 80–320, con su reflejo bajando por el agua en diagonal hacia la lancha. La luz es la parte más clara de toda la imagen. Debe quedar fuera de la zona de iconos (x > 1160, y < 96).
- **Escala:** la lancha en el punto fuerte inferior izquierdo, caja x 300–460, y 470–560 (pequeña). Persona sentada de espaldas, mirando hacia la luz.
- **Texto:** columna A, centro izquierdo, sobre la roca oscura, x 64–520, y 170–380, en 2 líneas: `¿DÓNDE / ESTUVE?`. Onda debajo, y ≈ 410, con al menos 50 px libres hasta la lancha.
- Esquina inferior derecha: agua negra sin reflejos.

**Texto en pantalla**
- **A:** `¿DÓNDE ESTUVE?` (de `04`).
- **Alternativa B:** `6 HORAS` (la que `04` asigna a la prueba de título B, para que la miniatura no repita la pregunta del título). Si se hace la prueba 1 de `04`, la miniatura es la misma y solo cambia este texto según el título.

**Colores dominantes:** Noche `#0B1418`, Roca `#1C2E34`, Luz fría anómala `#9ADFFF` en la luz y su reflejo. Sin ámbar. El morado del rayo actual desaparece.

**La figura dentro de la luz:** la miniatura actual tiene una figura humana dentro del rayo. Solo se queda si en la historia hay algo dentro de esa luz **[VERIFICAR CON GUION]**. El prompt de abajo va **sin figura**; si se confirma, añade: `a faint tall humanoid shape barely visible inside the light`.
**La forma de la luz:** el arte actual la pinta como un rayo. Si en el relato es otra cosa (un resplandor fijo, un haz vertical, luces en el agua), la forma tiene que coincidir **[VERIFICAR CON GUION]**. El prompt la deja como un resplandor fijo, que es lo que menos promete.

**Reaprovechar el arte vertical:** la escena (cañón, agua, lancha con persona, luz arriba) coincide, pero en vertical la luz está en el centro encima de la lancha y en 16:9 deben quedar en diagonal. **Recomiendo regenerar** con el vertical como referencia de estilo. Alternativa más rápida: extender el lienzo hacia la izquierda y derecha (roca, fácil de rellenar), mover la lancha al tercio izquierdo con una capa recortada y quitar la figura del rayo con relleno generativo si no se confirma.

**Prompt**
```
A deep narrow canyon of the Zimapán dam reservoir in Hidalgo, Mexico, at night, with towering dark rock walls on both sides and calm black water below. In the lower-left third, a small wooden rowboat with one person sitting with their back to the camera, looking up. In the upper-right third of the sky, a strange cold pale-blue light hovers silently above the canyon rim, unexplained, softly glowing, casting a long diagonal reflection across the water toward the boat. The rock wall on the left side is dark and smooth, leaving calm negative space in the center-left. Thin mist over the water. The bottom-right corner is black water with no reflections. [ESTILO BASE]
```
Negative específico: `lightning bolt, purple lightning, UFO saucer, alien, figure inside the light, beam abducting, dam wall, concrete, daylight, sunset, multiple boats, oars in focus` + [NEGATIVE BASE]

---

### 2.5 `vRLEpruKnqw` · La llamada

**Título recomendado:** `La llamada que nunca hice | Relato de terror`, y cuando se verifique, `La llamada que nunca hice… y [remate de 4–6 palabras] | Relato de terror` **[VERIFICAR CON GUION]**.

**Concepto:** un teléfono boca arriba en una mesa de madera, en la oscuridad; la pantalla es la única luz y muestra un registro de llamadas con una línea "Saliente" y la onda verde. **Emoción:** la sospecha íntima de que algo usó tus cosas, o tu voz, sin ti.

**Composición**
- Plano cercano, cámara a 30–40° sobre la mesa.
- **Foco:** la pantalla, en el tercio izquierdo, con el centro en (427,420); teléfono inclinado, caja x 170–650, y 250–620 (la esquina del teléfono puede rozar y 620; la pantalla no baja de y 580).
- **Texto:** columna B, x 720–1200, y 170–420, alineado a la derecha, 2 líneas: `NO FUI / YO` o una línea si cabe. Onda debajo, y ≈ 440. Aquí la onda de marca "responde" a la onda de la pantalla: es la única miniatura donde el verde se usa en grande, y tiene sentido porque es la historia más cercana al concepto de la marca (`04`).
- Esquina inferior derecha: madera en sombra casi negra.

**Pantalla del teléfono (se compone después, no se genera):** genera la pantalla como un brillo verde liso y pon encima en el editor:
- una lista de registro de llamadas genérica, sin marca de sistema operativo ni logos;
- una línea resaltada con la flecha de llamada saliente y la palabra `Saliente` **[VERIFICAR CON GUION: la llamada aparece como saliente]**;
- el nombre o número llamado (p. ej. un nombre propio o `Casa`) solo si está en el relato **[VERIFICAR CON GUION]**; si no, un número con los dígitos tapados por el brillo;
- la onda verde `#3DFF7A` en la parte de abajo de la pantalla.
A 168 px nada de esto se lee: lo que se ve es "pantalla verde con una línea". Que sea verosímil de cerca y no estorbe de lejos.

**Texto en pantalla**
- **A:** `NO FUI YO` (de `04`).
- **Alternativa B:** `¿QUIÉN MARCÓ?` (no afirma nada que no esté en el título).

**Colores dominantes:** Noche `#0B1418` casi en todo el cuadro, Verde frecuencia `#3DFF7A` en la pantalla y su reflejo en la madera, Roca `#1C2E34` en la veta de la mesa. Sin ámbar.

**Reaprovechar el arte vertical:** el arte actual tiene el teléfono en el centro del cuadro. **Recomiendo recortar:** saca del original vertical una franja 16:9 alrededor del teléfono (de un original 1080×1920, una franja de 1080×608), escálala a 1280×720 (×1,19, sin pérdida visible) y extiende el lienzo unos píxeles si el teléfono no queda en el tercio izquierdo. El resultado es el plano "más cerca" que pide `04`. Si el teléfono no cabe entero en la franja o queda centrado sin espacio a la derecha para el texto, regenera con el prompt.

**Prompt**
```
Close-up of a smartphone lying face up on an old weathered wooden table in a completely dark room at night, camera angled about 35 degrees above the table. The phone sits in the left third of the frame, slightly rotated. Its screen is the only light source, glowing a soft green, blank with no interface, casting a faint green reflection on the wood grain. The rest of the room is almost black, with the right half of the frame being dark empty wooden table fading into shadow, clean negative space. Shallow depth of field, the screen edges sharp. The bottom-right corner is black wood with no detail. [ESTILO BASE]
```
Negative específico: `readable screen text, app icons, brand logo, apple logo, hand holding phone, cracked screen, second phone, candles, lamp, cluttered table` + [NEGATIVE BASE]

---

## 3. Spotify

### 3.1 Portada del podcast (3000×3000)

En Spotify la portada se ve muchas veces a ~60 px, al lado del nombre del programa. A ese tamaño solo sobreviven una forma y un color: el nombre del podcast ya aparece escrito al lado, así que la portada no depende de que se lea.

**Concepto:** una sierra con niebla de noche cuya **cresta es la onda verde**: la línea de los montes sube y baja como la ráfaga de picos de la onda de marca. Debajo, en la ladera, una sola ventana ámbar. Es el sistema de las miniaturas reducido a su símbolo: lugar de Hidalgo + frecuencia + alguien que vive ahí.

- **Fondo:** degradado vertical de Noche `#0B1418` (arriba) a Niebla densa `#4E6870` (en el horizonte, donde la niebla se aclara).
- **Onda-cresta:** de borde a borde a la altura y ≈ 1750, trazo de 70 px en `#3DFF7A` con resplandor. A 60 px queda en ~1,4 px más el resplandor: se ve como una línea verde viva. La ráfaga de picos va en el centro (x 1000–2000, picos de hasta 500 px de alto).
- **Ventana:** un punto `#F2A541` de ~120×90 px en x ≈ 2050, y ≈ 2150, con un leve halo. A 60 px es un punto cálido, el único.
- **Texto:** arriba, dentro del margen del 10 % (300 px por lado): `LOS ECOS` en Oswald 700 a ~520 px de cuerpo y debajo `DE LA FRECUENCIA` a ~250 px, ambos `#F2EEE6` centrados, y ≈ 420–1150. A 60 px el texto no se lee y no hace falta; a tamaño de ficha (300 px o más) sí.
- **Nada más:** ni figuras, ni micrófonos, ni auriculares.
- **Prueba:** reduce a 60×60 y a 300×300. A 60 debe leerse "oscuro + línea verde + punto naranja". Compárala en gris con 5 portadas de podcasts de terror en español.

**Prompt para el fondo** (la onda y el texto se dibujan después, en vectorial):
```
Square composition, a layered mountain range of the Sierra of Hidalgo, Mexico, at night, seen from a distance, with dense fog filling the valleys. The ridgeline in the center is jagged and irregular. On the lower slope, a single tiny house window glowing warm amber, far away. The upper half of the image is an empty, very dark blue-black night sky, clean negative space. [ESTILO BASE sin "wide 16:9 composition"]
```
Negative: [NEGATIVE BASE] + `moon, stars, multiple lights, city lights, people`

### 3.2 Portada genérica de episodio (3000×3000)

**[VERIFICAR]** si tu cuenta de Spotify for Creators permite imagen propia por episodio; si no, este diseño sirve igual para la miniatura del episodio en Facebook o en un video de solo audio.

**Plantilla:**
- **Imagen:** el arte del episodio en cuadrado. Lo más fácil es recortar el arte vertical original (de 1080×1920 sale un cuadrado de 1080×1080; escálalo a 3000 con un escalador por IA) o el centro de la miniatura 16:9 nueva. El foco del arte, en el centro o en el tercio superior.
- **Sello de marca arriba a la izquierda:** la onda verde (trazo 40 px, 700 px de ancho) en x 300–1000, y ≈ 360. Siempre en el mismo sitio: es lo que identifica la serie en la lista de episodios.
- **Una sola palabra abajo:** el **lugar** del relato (`ZIMAPÁN`, `MINERAL DEL CHICO`) o, si no hay lugar, el nombre corto de la historia (`LA LLAMADA`). Oswald 700, `#F2EEE6`, altura de mayúscula ≥ 420 px (a 60 px queda en ~8 px: legible para una palabra corta), x 300–2700, y 2250–2700, sobre un degradado de Noche al 70 % desde abajo. Si el nombre es largo, 2 líneas.
- **Sin hora, sin "historia real", sin número de episodio en grande** (si quieres el número, pequeño, al lado de la onda).
- La palabra del lugar ayuda a la hipótesis H4 (lo local funciona): el lugar se ve antes que el título.

---

## 4. Banner del canal de YouTube (2560×1440)

**Zona segura (la única que se ve en todos los dispositivos):** 1546×423 centrada, es decir x 507–2053, y 508–931. En TV se ve todo; en móvil, solo esa franja.

**Concepto:** la misma sierra con niebla de la portada de Spotify, en panorámica, con la **cresta convertida en onda verde** de punta a punta. La ráfaga de picos queda dentro de la zona segura y una ventana ámbar en la ladera, también dentro. Fuera de la zona segura solo hay cielo y niebla, así que no se pierde nada al recortar.

- **Dentro de la zona segura, a la izquierda (x 560–1400):** `LOS ECOS DE LA FRECUENCIA` en Oswald 700, ~110 px de cuerpo, `#F2EEE6`; debajo, a ~44 px y en `#A9BEC2`: `Relatos de terror y leyendas` (sin región: el canal cubre México y el mundo).
- **Dentro de la zona segura, a la derecha (x 1500–2000):** la ráfaga de picos de la onda y la ventana ámbar (x ≈ 1850, y ≈ 840).
- **Frecuencia de publicación:** una línea pequeña bajo el lema solo si hay un calendario que se cumpla (`Nuevo relato cada [día]` **[AJUSTAR al calendario real]**). Si no se cumple, no se pone.
- **Esquina inferior derecha del banner:** YouTube coloca ahí los enlaces en algunas vistas; déjala vacía.
- Sin figuras ni caras: el banner presenta el lugar y la señal, no una historia.

---

## 5. Para la biblia de marca

Cuando exista `03-biblia-de-marca.md`, copiar ahí: la retícula (1.1), la paleta (1.2), Oswald 700 con altura de mayúscula ≥ 85 px (1.3), el bloque texto + onda (1.4), las reglas (1.5), la lista de verificación (1.6) y el estilo base de los prompts (1.7). Y anotar, por video, qué texto de miniatura se publicó y el resultado de cada prueba A/B, para no repetir la misma fórmula visual (por ejemplo, "ventana ámbar en la ladera" ya está en El peso del aire y en 3:13; el próximo relato con casa debería usar otra escena).

---

## Bocetos

En `miniaturas/` hay un boceto 1280×720 de cada video, maquetado con este sistema (Oswald Bold, paleta, onda verde, retícula). Se hicieron con el **arte vertical actual** ampliado y difuminado a los lados, así que sirven para validar composición, texto y legibilidad, **no como miniatura final**: para publicar, regenera o extiende el arte en 16:9 con los prompts de arriba y aplica la misma plantilla.

- `antes_despues_movil.png`: miniatura actual frente a la propuesta, a 168 px de ancho (tamaño real en el feed del móvil).
- `generar_bocetos.py`: el script con el que se maquetaron (Pillow).
- Mineral del Chico usa provisionalmente el arte del interior oscuro; el concepto pide una silueta en el sendero.

## Portada de Spotify y banner (listos para subir)

En `marca/`, generados con `marca/generar_portadas.py` (Pillow + Oswald 700), siguiendo las secciones 3.1 y 4:

- `portada_spotify_3000.jpg`: portada del podcast, 3000×3000. Pruebas de tamaño: `prueba_portada_60.png` y `prueba_portada_300.png`.
- `banner_youtube_2560x1440.jpg`: banner del canal. `banner_zona_segura_movil.png` muestra lo que se ve en el móvil y `banner_guia_zona_segura.png` marca la zona segura en rojo (solo es una guía: no se sube).

Son ilustraciones vectoriales hechas por código, no arte generado: la sierra, la cresta en onda verde y la ventana ámbar. Si más adelante quieres una sierra más fotográfica, usa el prompt de la sección 3.1 como fondo y conserva encima la onda, la ventana y el texto.

## Avatar circular

`marca/avatar_800.png` (para subir) y `marca/avatar_2000.jpg` (alta resolución). Sin texto: la cresta en onda verde y la ventana ámbar, centradas para que el recorte circular no corte nada. `marca/prueba_avatar_circular.png` lo muestra en círculo a 98, 48, 36 y 24 px, sobre fondo claro y oscuro. Sirve para YouTube, Facebook y como foto de perfil en cualquier otra red.
