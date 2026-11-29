---
titulo: Errores técnicos encontrados y su arreglo
tipo: registro
confianza: alta
fuente: incidentes reales en proyectos 2026-11-23 a 2026-11-29
actualizado: 2026-11-29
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
| 2026-11-29 | True peak −0.4 dBTP en 4 entregas (regla ≤ −1) | limitador por muestra + AAC crea picos entre muestras | `herramientas/mezcla.py` (TP −2, limiter 0.79), medido −2.0 dBTP |
