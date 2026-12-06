---
titulo: Errores técnicos encontrados y su arreglo
tipo: registro
confianza: alta
fuente: incidentes reales en proyectos 2026-11-23 a 2026-11-29
actualizado: 2026-12-06
---
# Errores que ya nos pasaron (no repetir)

| Fecha | Síntoma | Causa | Arreglo / prevención |
|---|---|---|---|
| 2026-11-23 | "Domingo" del video original visible bajo el encabezado | degradado no opaco + zoom lento | banda 100 % opaca hasta 72 % de altura |
| 2026-11-26 | Palabras de subtítulo pegadas ("HALLANCÓMO") | espacios entre `inline-block` colapsados | margen por palabra `.22em` |
| 2026-11-26 | Rótulo de error de safe zone en TikTok/Reels | textos a < 250 px del borde superior | zonas seguras (ver platform-strategies) |
| 2026-11-26 | Descarga de modelo Whisper bloqueada | Xet de HF usa hosts extra | `HF_HUB_DISABLE_XET=1` + hosts HF en la red |
| 2026-11-27 | 1.4 s de "silencio" que no se cortó | era una risa ("jajaja") con energía alta | transcribir el tramo aislado ante cualquier hueco raro |
| 2026-11-27 | Recorte de foto mostrando la silla, no a las personas | `object-position` centrado en collage | elegir el `object-position` mirando el snapshot |
| 2026-11-28 | Subtítulo "PORQUE" fantasma hasta el final | Whisper devolvió palabra de duración 0 → clip con `data-duration=0` | `build3.py` repara palabras de duración 0; `qa.py` lo detecta |
| 2026-11-28 | Instagram no descarga | red del entorno | pedir el MP4 al usuario |
| 2026-12-06 | Whisper con `initial_prompt` inventó una frase política en boca de un niño ("El Tigre, firme por la patria") | el prompt sesga la transcripción hacia las palabras sugeridas | NUNCA usar initial_prompt con frases esperadas; verificar tramos dudosos sin prompt |
| 2026-12-06 | Voz infantil mal transcrita ("ganarero", "holapac") | Whisper medium no está entrenado para niños pequeños | subtítulos a mano con tiempos de los tramos verificados, mapeados por pieces.json |
| 2026-12-06 | Clip vertical tratado como horizontal | el archivo guarda 1024×576 + rotación −90 | `cutplan.is_portrait` lee la rotación |
| 2026-12-06 | audio_synth falló con video de 19 s | fundido más largo que el último segmento | env() recorta al largo disponible; test |
| 2026-12-05 | Grabación en carro: el corte no encontraba pausas | piso de ruido −29 dB (voz solo ~10 dB encima) | `voz.py` detecta p10 > −42 dB y guarda una envolvente de detección (banda de voz + doble afftdn) con su umbral |
| 2026-12-05 | Whisper se come "berraco" al unir frases ("verá que") y alucina "¡Gracias por ver el vídeo!" en silencios | límites del modelo en palabras coloquiales y silencio | transcribir el tramo aislado; insertar la palabra a mano en words.json con tiempos por energía |
| 2026-12-05 | El remate del hook (tachado) se veía 2 frames | el corte de sección llegaba justo después de la palabra | mantener el hook ≥ 0.7 s después de su última animación |
| 2026-12-05 | Cambio de encuadre 1.16→1.08 no cuenta como corte (QA: plano 8.9 s) | diferencia de escala muy pequeña | saltos de encuadre ≥ 0.1 de escala, con flash |
| 2026-12-05 | Wikimedia 429 en descargas seguidas (esperas de minutos) | ráfagas de peticiones | `commons.py` espacia peticiones ≥ 4 s |
| 2026-12-02 | Billetes animados quietos tapando la pregunta y la cara + tarjeta amarilla vacía | elementos que "aterrizan" en pantalla + clase `.q` anidada dos veces | objetos decorativos atraviesan el cuadro y salen; no anidar la misma clase de tarjeta |
| 2026-12-02 | Voz "con mucho brillo" en todas las entregas hasta v1 de Sexo, poder y contratos | EQ +3 dB a 3.2 kHz y −3 dB a 250 Hz: +4.6 dB de agudos sobre la voz original (medido) | `herramientas/voz.py` con EQ cálida; medir bandas 4–8 / 8–16 kHz contra la voz cruda |
| 2026-12-02 | Mantuve una repetición "retórica" y al cliente le molestó | la regla 2b tenía una excepción que el cliente no comparte | sin excepciones: cortar la repetición; si el final queda cojo, que lo cierre el gráfico/sello |
| 2026-12-02 | Whisper omitió la primera frase del corte | Whisper a veces se salta el inicio de un archivo | transcribir los primeros ~7 s por separado y unir |
| 2026-12-02 | Wikimedia 429 al bajar originales; luego 403 del proxy en miniaturas | Wikimedia exige miniaturas en anchos estándar (thumb.wikimedia.org) y un User-Agent descriptivo | `commons.py` usa miniaturas 1280 px, UA propio y reintentos; hosts commons/upload/thumb.wikimedia.org permitidos |
| 2026-12-02 | Subtítulos repiten las palabras gigantes del hook | dos textos iguales en pantalla | `Video.write(no_caps=[(t0,t1)])` |
| 2026-11-30 | Filas de lista asomando por el borde izquierdo antes de entrar (también en Lafaurie ✔→✖) | entraban desde x −900 px, insuficiente para filas de ~950 px | entrar desde x −1300 px |
| 2026-11-30 | Subtítulos tapados por una tarjeta a pantalla completa | z-index de la tarjeta (15) > subtítulos (10) | tarjetas de pantalla completa con z-index ≤ 9 |
| 2026-11-30 | "Los efectos casi no se oyen" (medición falsa) | restar voz a la mezcla final no sirve: loudnorm cambia la ganancia en el tiempo | medir cada efecto contra la voz ANTES de mezclar (ver flujo-tecnico) |
| 2026-11-30 | YouTube no descarga | red del entorno (403) igual que Instagram | pedir el MP4; editar mientras tanto con el selfie |
| 2026-11-30 | `cutplan.py` fallaba sin clip de noticia | asumía siempre a + b | ahora acepta cualquier número de fuentes |
| 2026-11-29 | True peak −0.4 dBTP en 4 entregas (regla ≤ −1) | limitador por muestra + AAC crea picos entre muestras | `herramientas/mezcla.py` (TP −2, limiter 0.79), medido −2.0 dBTP |
