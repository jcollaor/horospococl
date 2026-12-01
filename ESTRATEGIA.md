# Estrategia @horospococl

Registro que lee y actualiza cada revisión semanal (domingo). Cada revisión parte sin memoria: aquí queda todo lo importante.

## Cómo se sacan las métricas (leer primero)

- El plan gratis de Make permite **solo 2 escenarios activos** (horóscopo 7042839 + Reels/memes 7199948). No se puede activar un tercero ni crear "tools".
- Por eso las métricas van dentro del escenario 7199948 como **3.ª ruta del router** ("Sábado (o 29-nov): métricas"). Corre a las 19:00 de cada **sábado** (y una vez el 29-11-2026). Hace: GetUserData (seguidores) → GetUserMedia (25 últimos posts) → GetMediaInsights (reach, views, likes, comments, saved, shares, follows, total_interactions) → TextAggregator → guarda en el data store 211917 con key `metricas-YYYY-MM-DD`: `img1` = seguidores, `img2` = n.º de posts, `caption` = líneas `id|timestamp|tipo|métrica|valor|caption(25)`. Todos los módulos tienen manejador Ignore para no afectar la publicación.
- **Ojo:** el escenario lee primero el registro del día (GetRecord). Para asegurar que el flujo siga los días sin post, cada sábado sin publicación necesita un registro "placeholder" `tipo: metricas` (ya creados: 29-nov; 19-dic, 2-ene y 9-ene ahora tienen picante; el 26-dic tiene c04). **Al extender el calendario, crear el placeholder de cada sábado libre.** Si después se pone un post ese sábado, se reemplaza el registro y las métricas igual corren.
- Escenario on-demand "Métricas @horospococl" (7231757) quedó creado pero **inactivo** por el límite del plan. Si Jorge sube de plan, activarlo y usarlo con scenarios_run.

## Seguidores (evolución)

| Fecha | Seguidores | Posts | Nota |
|---|---|---|---|
| 2026-11-29 | 3 | 16 | Primera medición (ruta de métricas OK). Últimos 7 días (22–29 nov, 9 posts, solo carruseles de horóscopo): alcance sumado 17, vistas 52, 7 interacciones, 0 guardados/compartidos/follows. Alcance de 1–4 por post = casi sin descubrimiento. Mejor: Luna llena 26-nov (2 likes + 1 comentario); más vistas: Cuarto creciente 17-nov (22). |

## Metas mensuales

- **Diciembre 2026:** se fija en la revisión de estrategia del 6-dic, con la primera semana de datos reales (aún no hay línea base).

## Estado del contenido

- 2026-11-29: calendario programado hasta el 14-01-2027 (29 piezas: Reels top3, signo, compatibilidades, "tu semana en una palabra", memes de 12 signos, cábala de Año Nuevo). Primer Reel: 30-nov 19:00. Días libres: 24, 28, 29, 31-dic y enero salvo 3, 7, 10, 14.
- Hasta el 29-nov solo se han publicado los carruseles del horóscopo diario (no hay Reels/memes aún), así que no hay comparación de formatos todavía.

## Ideas en prueba y resultados

| Desde | Idea | Estado | Resultado |
|---|---|---|---|
| 2026-11-26 | Serie "¿Amor o desastre?" (compatibilidades c01–c08) | en calendario | — |
| 2026-11-26 | "Tu semana en una palabra" todos los domingos | en calendario | — |
| 2026-11-26 | Memes de 12 signos (carrusel 4 láminas) | en calendario | — |
| 2026-11-29 | Captions con máx. 5 hashtags (3 del tema + #horoscopo #horoscopochile). Instagram limita a 5 desde dic-2025 | implementado en content.py y en los 29 registros del data store | — |
| 2026-11-30 | Collab "El menú del zodiaco": muestra x01 ("Lo que pides en la picada") el sáb 5-dic, reemplaza el placeholder (métricas siguen corriendo). Versión con local real: `menu_post` en content.py, DM en COLLAB.md | esperando que Jorge consiga local | — |
| 2026-11-30 | Serie "Horóscopo picante 🌶️" los sábados (m22 adelantado al mié 2-dic a pedido de Jorge; r03 Sagitario movido al 12-dic). Siguen p02 (19-dic), p03 (2-ene), p04 (9-ene) en los sábados que eran placeholder. Jorge quería girar toda la cuenta a erótico; se acordó solo una serie pícara no explícita. Comparar alcance/compartidos vs. el resto antes de darle más espacio | en calendario | — |
| 2026-12-01 | Formato "¡Pausa el video!" ⏸️ (z01, 29-dic): 12 cartas de 0,5 s × 2 vueltas, busca repeticiones (vistas por cuenta alcanzada) y comentarios. Si funciona, versión de amor en enero (kind `pausa` en render.py) | en calendario | — |
| 2026-11-27 | Historias "El Juicio del Zodiaco" (encuesta) | propuesta a Jorge, sin respuesta | — |

## Lo que se dejó de hacer

- 2026-11-29: hashtags genéricos #signoszodiacales #astrologia #zodiaco #chile (por el límite de 5).

## Problemas abiertos

- Horóscopo diario (7042839, no se toca): todas las ejecuciones desde el 26-nov terminan con estado WARNING; hay 10 ejecuciones incompletas en la cola (errores del 21/22-nov: Timeout y "Application request limit reached"). El feed tiene **posts duplicados** del horóscopo (p. ej. "Luna gibosa creciente" ×4, "Luna llena" ×2, "Luna gibosa menguante" ×2) por ejecuciones manuales repetidas. Avisado a Jorge el 29-nov.
- Conexión Facebook 12344772 vence el **14-01-2027**: recordar a Jorge renovarla antes del 7-01-2027.

## Bitácora de revisiones

- 2026-11-29 (noche): ruta de métricas verificada; línea base 3 seguidores. Meta de diciembre se fija el 6-dic.
- 2026-11-29: se crea este archivo. Métricas integradas en 7199948 (sábados). Captions recortados a 5 hashtags. Sin piezas nuevas: los próximos 14 días ya tenían 6 piezas por semana.
