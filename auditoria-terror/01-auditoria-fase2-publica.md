# Los Ecos de la Frecuencia — Auditoría Fase 2 (contenido público)

Fecha de lectura: 4 de diciembre de 2026 · Agente: `auditor-terror`
Etiquetas: **[DATO]** comprobado · **[HIPÓTESIS]** inferencia · **[REC]** recomendación

> Alcance honesto: esta fase solo usa lo que se ve sin iniciar sesión. No he escuchado
> ni visto ninguna historia completa (YouTube bloqueó con captcha las páginas de cada
> video y Facebook exige sesión). Por eso **no hay puntuaciones de narrativa todavía**:
> solo de lo observable (título, miniatura, descripción, formato). La auditoría
> narrativa empieza cuando lleguen guiones o audios (ver `02-datos-que-necesito.md`).

---

## 1. Lo que se pudo leer

| Plataforma | Acceso | Qué se obtuvo |
|---|---|---|
| YouTube | Parcial | Cabecera del canal, lista de 5 videos y 15 Shorts con vistas, miniaturas |
| Spotify | Parcial | Nombre, descripción, portada, último episodio (título, descripción, duración, fecha) |
| Facebook | **No** | El enlace compartido devuelve HTTP 400 sin sesión |

Datos en bruto: `datos/youtube_publico_2026-12-04.csv`, `datos/miniaturas_videos_largos.jpg`, `datos/muestras_shorts.jpg`.

## 2. YouTube

### Cifras [DATO]
- **7 suscriptores · 20 videos** (5 largos + 15 Shorts). Sin descripción de canal ni palabras clave.
- Vistas totales públicas: **Shorts 722**, **largos 9**.
- Largos: 4 publicados el mismo día (hace 9 d), 1 hace 4 d. Vistas: 4, 2, 2, 1, 0.
- Shorts, de más a menos vistas:

| Vistas | Short |
|---:|---|
| 119 | En Acaxochitlán el sendero se alargó en la niebla… |
| 105 | Escuché un golpe de pico a medianoche en mi sótano… donde no hay mina |
| 93 | En Metztitlán sentí humo de salvia sin fuego… |
| 73 | La mano que me salvó en la escalera |
| 66 | El torno de talavera giró en Puebla… |
| 56 | Mi guitarra tocó sola a las 1:52… y cantaba mi padre muerto |
| 49 | El intruso del ático |
| 43 | El vuelo que no estaba en el tablero |
| 31 | La huésped de la habitación 214 |
| 24 | Encontré un reloj que marcaba las 11:11… |
| 23 | Mi guitarra tocó sola a las 2:47… era la canción de mi hermano muerto |
| 19 | El faro de Valparaíso |
| 14 | El pasajero del asiento 13 |
| 5 | Mi esposa era una nahuala y cada noche dejaba su piel |
| 2 | Mi mamá murió hace 2 años… pero sigue lavando su taza en mi cocina |

### Hallazgos

**H1 — Los videos largos son verticales. Es el problema técnico más grave.** [DATO]
Las cinco miniaturas de los videos largos muestran una imagen 9:16 con franjas negras
a los lados (ver `datos/miniaturas_videos_largos.jpg`): en escritorio, TV y en el feed
de inicio, ~70 % de la miniatura es negro y la imagen útil queda diminuta.
[HIPÓTESIS] Esto explica buena parte de las 9 vistas: la miniatura casi no se ve en la
página de inicio ni en sugeridos, que es donde se descubre un video largo.
[REC] Exportar los largos en 16:9 (1920×1080) con miniatura horizontal propia. Impacto A · Dificultad B · 1–2 h por video.

**H2 — Las miniaturas de los Shorts son fotogramas al azar.** [DATO]
En la muestra se ve el subtítulo a media frase ("de ojos amarillos que se elevó sin
ruido", "Y vi que estaba justo en el borde de las escaleras."). [HIPÓTESIS] Fuera del
feed deslizable (pestaña del canal, búsqueda, Facebook) esa imagen no dice qué historia
es. [REC] Elegir un fotograma o portada con el gancho escrito en 3–4 palabras.

**H3 — La etiqueta "Historia Real" es un riesgo de credibilidad.** [DATO]
Aparece en 10 de 20 títulos, incluidos "Mi esposa era una nahuala y cada noche dejaba
su piel" y la descripción de Spotify ("aquí no hay ficción…").
[HIPÓTESIS] Para una audiencia de terror, prometer "real" en historias evidentemente
narradas con imágenes generadas por IA invita a comentarios de "esto es falso" y no
construye confianza. [REC] Definir una línea honesta en la biblia de marca
("testimonios", "relatos de la frecuencia", "basado en la leyenda de…").

**H4 — Lo local mexicano parece funcionar; lo genérico, menos.** [HIPÓTESIS, muestra pequeña]
Los 3 Shorts más vistos nombran un lugar concreto de Hidalgo/Puebla o un oficio local
(Acaxochitlán, mina, Metztitlán; 92–119 vistas). Los títulos genéricos tipo "El X de la Y"
(faro, huésped, pasajero) promedian ~38. **Advertencia:** los Shorts mexicanos son
también los más antiguos (llevan más días acumulando), así que la edad confunde el
resultado. [REC] Probarlo: publicar 4 Shorts de lugar mexicano concreto y 4 genéricos
en semanas comparables y medir vistas a 7 días + % que deslizó para ver.

**H5 — Repetición de premisa.** [DATO] Dos Shorts con la misma idea: guitarra que toca
sola a una hora exacta con un familiar muerto (1:52 padre / 2:47 hermano). Además, "hora
exacta" se usa en 4 títulos (1:52, 2:47, 3:13, 11:11). [REC] Que una fórmula no se
repita en menos de 8 piezas.

**H6 — Cuatro formatos de título distintos.** [DATO] "| Historia Real de Terror",
"| Historia de Terror", "| Historia de Terror #Shorts", "| Historia Real de Terror —
Los Ecos de la Frecuencia". [REC] Un solo patrón; el sufijo gasta caracteres que en
móvil se cortan. "#Shorts" en el título ya no es necesario.

**H7 — Publicación en bloque.** [DATO] 4 de 5 largos el mismo día. [HIPÓTESIS] Dividen
la poca atención inicial entre sí. [REC] Espaciar los largos (1 cada 5–7 días) y usar
Shorts como puente hacia el largo del momento.

**H8 — Canal sin descripción ni palabras clave.** [DATO] [REC] Descripción de 2–3
frases con la promesa de la marca y palabras de búsqueda reales ("historias de terror
de Hidalgo", "leyendas mexicanas", "relatos paranormales").

### Lo que funciona (conservar)
- **Estética visual coherente**: paleta fría, niebla, verde de "frecuencia" en la miniatura del teléfono. Hay una identidad que se puede convertir en marca.
- **Títulos en primera persona con anomalía concreta** ("…donde no hay mina", "un artesano invisible terminó mi pieza"): concepto claro, imagen inmediata.
- **Nicho de folclore regional (Hidalgo, Puebla)**: poco explotado frente a los grandes canales de "historias de terror" genéricas. Es el diferenciador más prometedor.

### Puntuación de lo observable (sin escuchar)

| Pieza | Título | Miniatura | Nota |
|---|---:|---:|---|
| Videos largos (los 5) | 6 | 2 | Miniatura con franjas negras anula el título |
| "En Acaxochitlán el sendero se alargó…" | 8 | 5 | Concepto local y claro; título largo (se corta) |
| "…golpe de pico… donde no hay mina" | 8 | 6 | El remate del título es el gancho |
| "El pasajero del asiento 13" | 4 | — | Genérico, compite con miles de títulos iguales |
| "Mi esposa era una nahuala…" | 7 | 4 | Premisa fuerte; "Historia Real" la debilita |

## 3. Spotify

**Datos** [DATO]
- Nombre: Los Ecos de la Frecuencia. Contenido marcado como explícito.
- Descripción: "Estás a punto de entrar en una frecuencia que no todos pueden escuchar. Aqui encontraras historias que pensaras que tal vez no son reales, susurros que no entenderas, aquí no hay ficción… solo ecos de historias reales…"
- Último episodio: **"La mano en la escalera" · 95 segundos** · 4 dic 2026, 02:00 UTC (20:00 en Ciudad de México). Es la misma historia que el Short "La mano que me salvó en la escalera".

**Hallazgos**
- **S1 — Spotify recibe clips de 95 s.** [DATO] [HIPÓTESIS] Un podcast de terror se escucha en trayectos, en la cama, mientras se trabaja; 95 s no crea hábito ni sesiones largas, y un oyente nuevo que llega no tiene nada que "maratonear". [REC] Spotify = episodio completo (10–25 min) o compilación semanal de 3–4 relatos con hilo conductor.
- **S2 — La descripción tiene faltas de ortografía** (Aqui, encontraras, pensaras, entenderas, "bienvenidos" en minúscula) y **se contradice**: "pensarás que no son reales… aquí no hay ficción". [REC] Reescribir (lo hace el director creativo).
- **S3 — Título de episodio distinto al del Short** ("La mano en la escalera" / "…que me salvó…"). Bien si es intencional; mejor un nombre de historia estable en las 3 plataformas para que la gente la busque.
- No pude leer la lista completa de episodios ni la cantidad (la página es dinámica).

## 4. Facebook
Sin acceso. Ver `02-datos-que-necesito.md`.

## 5. Coherencia de marca entre plataformas (provisional)
- Nombre consistente: ✔.
- Promesa de "historias reales" en YouTube y Spotify: consistente, pero es la promesa equivocada (H3).
- Formato: YouTube trata el contenido como Shorts, Spotify también (clips). Ninguna plataforma tiene todavía la pieza "ancla" larga que convierte curiosos en fieles.

## 6. Primeros 5 problemas y 5 oportunidades (provisional)

**Problemas**
1. Videos largos en vertical → miniaturas negras (H1).
2. Spotify alimentado con clips de 95 s (S1).
3. Promesa "Historia Real" poco creíble (H3).
4. Sin pieza ancla ni serie: nada empuja al "siguiente episodio".
5. Títulos e identidad textual inconsistentes; descripción de canal vacía (H6, H8).

**Oportunidades**
1. Nicho de folclore y lugares reales de Hidalgo/Puebla (H4).
2. Concepto "La Frecuencia" (radio, señales, grabaciones) como marco narrativo propio: cada historia como una "transmisión captada". Diferencia frente a los canales de "historias de terror" genéricos.
3. Reutilizar cada historia: largo 16:9 → 2–3 Shorts/Reels → episodio Spotify → post de debate.
4. Pregunta concreta al final de cada pieza para generar teorías.
5. Shorts con más vistas como puerta a sus versiones largas (vincular el Short al video relacionado).

## 7. Qué falta para cerrar la auditoría
Ver `02-datos-que-necesito.md`. Con eso entrego: puntuación narrativa pieza por pieza,
análisis de retención real, competencia, plan de 30 días, calendario y KPI.
