---
titulo: Flujo técnico de edición y parámetros verificados
tipo: protocolo
confianza: alta
fuente: proyectos 2026-11-23 a 2026-11-28 (todos renderizados y medidos con herramientas/qa.py)
actualizado: 2026-12-05
---
# Flujo técnico (lo que funciona hoy)

1. **Ingesta**: copiar material a `scratchpad/vN/`; `ffprobe`; hoja de contacto (`fps=1/3,tile`). Las fotos del cliente van a `public/assets/img/`.
1b. **Sin imágenes del cliente**: `herramientas/commons.py buscar "<tema>"` → `bajar "File:..." img.jpg` (licencia y autor en `img.jpg.json`); juntar créditos en `creditos.txt`.
1c. **Hook**: si el video abre con relleno ("Escuchen colombianos…"), empezar en la frase fuerte; con palabras gigantes en el hook, ocultar subtítulos ahí (`no_caps`).
2. **Varios clips del mismo tema** → un solo video: `plan.json` con fuentes a, b… (cutplan las une; se puede reordenar frases entre clips).
2b. **Audio limpio**: `herramientas/voz.py a.mp4 a` (voz del cliente) y `voz.py b.mp4 b --radio` (clips de noticia) → `X_clean.wav` + `X_clean_db.npy` + umbral sugerido.
   EQ vigente (2026-12-02): SIN realce de presencia, high-shelf −4 dB desde 6 kHz, +1.5 dB a 220 Hz, de-esser 0.4. La EQ anterior (+3 dB a 3.2 kHz) daba +4.6 dB de agudos: el cliente dijo "mucho brillo".
3. **Transcribir**: `herramientas/tx.py Systran/faster-whisper-medium audio16k.wav words.json` (offline: `HF_HUB_OFFLINE=1`).
4. **Plan de cortes** `plan.json` → `herramientas/cutplan.py DIR`: corta por energía (umbral = ~p10+8 dB del clip; voz
   móvil −36 dBFS, radio −34), pausas > 0.12 s → 0.10 s, velocidad 1.08×. Videos horizontales van como tarjeta sobre su propio fondo desenfocado.
5. **Re-transcribir el corte** (si Whisper se salta la primera frase, transcribir los primeros ~7 s aparte y unir) y comprobar que no se perdió ninguna palabra.
6. **Composición**: script del proyecto sobre `herramientas/hf_base.py` (subtítulos, anclas, cutaways, flash, cámara, cues; ver `2026-11-30-soldado-colombia-en-alerta/proyecto/build.py`). `build3.py` queda como ejemplo de la estructura A. Antes: (HyperFrames + GSAP, estilo `style3.css`) anclada a palabras; genera `cues.json`.
7. **Comprobar**: `hyperframes check` (0 errores) y `hyperframes snapshot --at ...` en cada momento clave; MIRAR caras tapadas, recortes de foto, palabras pegadas.
8. **Render**: `hyperframes render . --workers 4` (52 s de 1080×1920 ≈ 2–3 min en este contenedor).
9. **Audio final**: música `herramientas/audio_synth.py DIR cues.json`; efectos `herramientas/sfx_biblioteca.py DIR cues.json` (biblioteca Pixabay calibrada; el sfx sintetizado de audio_synth es la alternativa); mezcla `herramientas/mezcla.py render music sfx out [--calma T0,T1]` (−14 LUFS, TP ≤ −1; `--calma` baja la música en momentos de respeto).
   Verificar efectos: nivel de cada efecto (−8 dB) vs la voz en ese instante, ANTES de mezclar: impactos ≈ 0 dB, ligeros −6…−10 dB.
10. **QA**: `herramientas/qa.py final.mp4 --index public/index.html --voz cut.mp4 --cortes` → sin FAIL.
11. **Entrega**: carpeta fechada, commit + push, enviar MP4. Luego `/learn`.

## Parámetros verificados
| Parámetro | Valor | Evidencia |
|---|---|---|
| Subtítulos | 84 px Inter Display Black, borde 3 px, palabra activa #FFD400 escala 1.08, margen `.22em`, top 1240–1390 | con `.13em` las palabras se pegaban (snapshot 2026-11-27) |
| Grupo de subtítulos | máx 3 palabras / 16 caracteres, corte en puntuación o pausa > 0.45 s | 0 solapes en QA |
| Música bajo la voz | ~16 dB por debajo (−1 dB + sidechain ratio 4) | −23 dB sonaba inexistente (medido 2026-11-27) |
| Velocidad | 1.08× | sin quejas de voz rara |
| Efectos vs voz | impactos ≈ 0 dB, ligeros −6…−10 dB | biblioteca sin calibrar: impactos +6 dB, buzz −17 dB (2026-11-30) |
| Encuadre por sección | corte seco 1.0 ↔ 1.1 al empezar cada sección | plano más largo 14.3 → 7.4 s |
| Mezcla | loudnorm TP −2 + alimiter 0.79 | antes TP −0.4 dBTP (FAIL de regla); ahora −2.0 (2026-11-29) |
