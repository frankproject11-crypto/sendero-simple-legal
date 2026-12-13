# Traspaso: Los Ecos de la Frecuencia (auditoría y marca) → chat de Remotion

Este archivo resume una sesión de trabajo anterior (diciembre de 2026) para continuar en otra sesión de Claude Code que ya tiene guiones, métricas y el proyecto de Remotion. **Todo lo producido está en GitHub**, repositorio `frankproject11-crypto/sendero-simple-legal`, rama `claude/terror-content-audit-creative-4sg6f2`, carpeta `auditoria-terror/` (y los agentes en `.claude/agents/`).

> Para traer los archivos al otro proyecto: copiar la carpeta `auditoria-terror/` y los dos archivos de `.claude/agents/` desde esa rama.

---

## 1. El canal

- **Marca:** Los Ecos de la Frecuencia (terror: relatos, leyendas, testimonios; México y el mundo).
- YouTube: https://www.youtube.com/@LosEcosDeLaFrecuencia
- Facebook: https://www.facebook.com/share/1946eMiKsM/ (no se pudo leer sin sesión)
- Spotify: https://open.spotify.com/show/3FycnZUfGYk3a6XvP2Edvw

Datos públicos leídos el 4 dic 2026 (sin métricas privadas): **7 suscriptores, 20 videos (5 largos + 15 Shorts)**. Shorts: 722 vistas en total; largos: 9. Último episodio de Spotify: "La mano en la escalera", **95 s** (es el mismo Short). Lista completa en `auditoria-terror/datos/youtube_publico_2026-12-04.csv`.

## 2. Sistema de dos agentes (ya creados)

| Agente | Archivo | Función |
|---|---|---|
| `auditor-terror` | `.claude/agents/auditor-terror.md` | Diagnostica: errores, oportunidades, puntuación 1–10 ponderada, plan priorizado. Etiqueta todo como [DATO] / [HIPÓTESIS] / [REC]. No inventa métricas. Entrega bloques `TRASPASO` al director. |
| `director-creativo-terror` | `.claude/agents/director-creativo-terror.md` | Ejecuta: ganchos de 30 s, guiones, títulos A/B/C, miniaturas, cortes para Shorts/Reels, posts y episodios de Spotify. Conserva la esencia de cada historia; prohíbe clichés de IA. |

Flujo: auditor → TRASPASO → director creativo → publicación → KPI semanales → auditor.

## 3. Hallazgos principales de la auditoría pública

1. **Los 5 videos largos están en vertical (9:16) subidos como video normal** → miniaturas ~70 % negras en escritorio/TV. Es lo más urgente: **re-exportar en 16:9 (1920×1080)**. ← Relevante para Remotion.
2. **Spotify recibe clips de 95 s** → no crea hábito. Spotify debería tener episodios completos (10–25 min) o compilaciones.
3. **"Historia Real" resta credibilidad** (10 de 20 títulos, incluso "Mi esposa era una nahuala…"). Se sustituye por "Relato" y la descripción aclara el origen.
4. **Hipótesis (sin confirmar):** los Shorts con lugar mexicano concreto rinden más (Acaxochitlán 119, mina 105, Metztitlán 93 vs. ~38 los genéricos). Confundido con la antigüedad de los Shorts; hay que probarlo.
5. Repetición de premisas (dos Shorts de guitarra que toca sola; 4 títulos con hora exacta), 4 formatos de sufijo distintos, 4 largos publicados el mismo día, canal sin descripción.

Lo que funciona: estética coherente (niebla, azul-verde, onda verde) y el folclore local como diferenciador.

## 4. Decisiones ya tomadas por el usuario

- **Banner:** el lema es solo **"Relatos de terror y leyendas"** (sin región): el canal cubrirá **todo México y el mundo**.
- **Descripciones** (Spotify y canal de YouTube) propuestas en `04-titulos-propuestos.md`: **se dejan como están**, aunque mencionan Hidalgo y Puebla.
- Títulos: patrón `Gancho (≤60 car.) | Relato de terror` para largos; Shorts solo el gancho (≤50 car.), sin sufijo ni `#Shorts`. Se elimina "Historia Real".

## 5. Títulos recomendados para los 5 largos

| ID | Título propuesto | Texto de miniatura (A / B) |
|---|---|---|
| cCizAX2N8W4 | En el bosque de Mineral del Chico, algo me venía siguiendo | SEGUÍA AHÍ / VENÍA DETRÁS |
| Sc6RaqVSwOY | El peso del aire en la casa de la niebla *(provisional, verificar con guion)* | NO ERA NIEBLA* / ¿QUIÉN ESTÁ DENTRO? |
| OJhRzDZDd1U | Vi sombras de mujeres en mi patio y sabían mi nombre | 3:13 A.M. / ERAN MUCHAS |
| AwSub9txEWU | Perdí seis horas en la presa de Zimapán | ¿DÓNDE ESTUVE? / 6 HORAS |
| vRLEpruKnqw | La llamada que nunca hice *(falta remate según guion)* | NO FUI YO / ¿QUIÉN MARCÓ? |

Detalle completo (A/B/C, 15 Shorts, descripciones, pruebas A/B): `auditoria-terror/04-titulos-propuestos.md`. Lo marcado **[VERIFICAR CON GUION]** debe revisarse ahora que el otro chat sí tiene los guiones.

## 6. Identidad visual (para usar en Remotion)

**Paleta**
| Nombre | HEX | Uso |
|---|---|---|
| Noche | `#0B1418` | Fondo (nunca negro puro) |
| Roca | `#1C2E34` | Volúmenes, montes |
| Niebla densa | `#4E6870` | Niebla, cielo |
| Niebla con luz | `#A9BEC2` | Contraluces, subtítulos secundarios |
| Verde frecuencia | `#3DFF7A` | Solo la onda y aparatos que emiten señal (≤5 % de superficie) |
| Ámbar de ventana | `#F2A541` | Solo luz humana / refugio (≤5 %) |
| Luz fría anómala | `#9ADFFF` | Opcional, anomalías luminosas |
| Texto | `#F2EEE6` | Texto (blanco roto) |
| Contorno/sombra | `#05090B` | Contorno 3 px y sombra del texto |

Prohibido: rojo de alarma, amarillo saturado, morado, degradados de colores.

**Tipografía:** Oswald Bold 700 (Google Fonts, OFL; en Remotion: `@remotion/google-fonts/Oswald`), MAYÚSCULAS, interlineado 0,95, máximo 4 palabras en miniaturas.

**Elemento de marca: la onda.** Línea verde `#3DFF7A` plana → ráfaga de 5–7 picos irregulares en el centro → plana, con resplandor del mismo color. Va siempre debajo del texto ("sello de transmisión"). En portada, banner y avatar, la **cresta de la sierra es la onda**, con una sola ventana ámbar en la ladera.

**Retícula de miniatura 1280×720:** márgenes 64 px (120 abajo); texto en el lado opuesto al foco (columna A x 64–560 / columna B x 720–1216); nada en x 1104–1280, y 640–720 (duración de YouTube); nada de texto por debajo de y 600.

Ideas para Remotion derivadas de esto (no hechas todavía):
- Intro/ident de marca ≤5 s **después** del gancho: la onda que se convierte en la cresta de la sierra y se enciende la ventana.
- Plantilla de video 16:9 que reaproveche el arte vertical (fondo ampliado y difuminado + arte nítido a un lado + texto/onda al otro), igual que los bocetos de miniatura.
- Subtítulos en Oswald con los colores de la paleta; onda verde reactiva al audio como sello.
- Cortes 9:16 para Shorts/Reels desde el mismo proyecto.

## 7. Archivos producidos (en `auditoria-terror/`)

| Archivo | Qué es |
|---|---|
| `README.md` | Índice del sistema |
| `01-auditoria-fase2-publica.md` | Auditoría con datos públicos (H1–H8, S1–S3) |
| `02-datos-que-necesito.md` | Lista de métricas y materiales para la auditoría completa |
| `04-titulos-propuestos.md` | Títulos, descripciones, pruebas A/B |
| `05-miniaturas-horizontales.md` | Sistema de miniaturas, prompts de imagen (inglés), portada, banner, avatar |
| `miniaturas/boceto_*.jpg` | 5 bocetos 1280×720 (arte provisional) + `antes_despues_movil.png` + `generar_bocetos.py` |
| `marca/portada_spotify_3000.jpg` | Portada del podcast, **final** |
| `marca/banner_youtube_2560x1440.jpg` | Banner del canal, **final** (lema sin región) |
| `marca/avatar_800.png` / `avatar_2000.jpg` | Avatar circular, **final** |
| `marca/generar_portadas.py` | Script (Pillow) que genera portada, banner y avatar |
| `datos/` | CSV de YouTube, capturas de miniaturas |

No existe aún `03-biblia-de-marca.md`; la sección 1 de `05-miniaturas-horizontales.md` es la base para crearla.

## 8. Pendiente (para continuar en el otro chat)

1. Con los guiones y métricas que ya tiene el otro chat: **auditoría narrativa y de retención** (puntuaciones por pieza, primeros 30 s), cerrar los títulos marcados [VERIFICAR CON GUION].
2. **Re-exportar los 5 largos en 16:9** (Remotion) y generar miniaturas finales con la plantilla.
3. Spotify: pasar de clips de 95 s a episodios completos o compilaciones.
4. Análisis de competencia, plan de 30 días, calendario editorial, estrategia de monetización y KPI semanales.
5. Crear `03-biblia-de-marca.md`.

## 9. Reglas de trabajo acordadas

- No inventar datos; distinguir [DATO] / [HIPÓTESIS] / [REC].
- No confundir reproducciones con audiencia fiel.
- Nada de clickbait engañoso ni de etiquetar como "real" lo que no es verificable.
- Con cuentas del usuario: solo leer métricas; no publicar ni cambiar nada sin permiso.
