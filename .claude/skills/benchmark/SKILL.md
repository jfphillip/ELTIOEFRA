---
name: benchmark
description: Measure a reference video (competitor or viral example) or our own delivery with objective tools (hyperframes measure, qa.py) and compare it with our recent deliveries. Use when the user sends a reference video or asks "compara", "cómo estamos frente a", "analiza este video de referencia".
---
# /benchmark
1. Obtener el archivo (si es enlace bloqueado, pedir el MP4). Solo para análisis; no reutilizar su contenido sin permiso.
2. Medir: `hyperframes measure cuts VIDEO --json` (cortes, plano más largo), `hyperframes measure events VIDEO --map` (apariciones, flashes), `hyperframes audio VIDEO --json` (loudness, silencios), `python3 herramientas/qa.py VIDEO --cortes --out <dir>`.
3. Transcribir (`herramientas/tx.py`): palabras/minuto, segundo en que llega la promesa, frase gancho.
4. Comparar en una tabla con las filas de `knowledge/retention/ritmo-y-densidad.md`: cortes/10 s, plano más largo, palabras/min, tiempo a la promesa, duración, densidad de texto.
5. Extraer principios replicables (no copiar guion, voz, música ni identidad visual). Guardar en `knowledge/competitor-analysis/AAAA-MM-DD-fuente.md` + INDEX.
