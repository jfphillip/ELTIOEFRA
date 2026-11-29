---
name: edit
description: Edit a video for the client El Tío Efra end to end (main selfie + news clips + photos + voice notes) following the full cycle RESEARCH → PLAN → CREATE → EVALUATE → CRITIQUE → IMPROVE → VALIDATE → LEARN. Use when the user sends client material or says "edita", "editar este video", "el cliente mandó".
---
# /edit — ciclo completo de edición

## 1. Recuperar (antes de tocar nada)
- Leer `knowledge/user-preferences/cliente-tio-efra.md`, `knowledge/failed-experiments/errores-tecnicos.md`, `knowledge/editing/flujo-tecnico.md`.
- `python3 herramientas/kb.py buscar <tema del video>` para algo específico. Mirar `learning/experiments/experimentos.md`: si hay un experimento pendiente aplicable, aplicarlo y decirlo.

## 2. Analizar el material
- Transcribir todo (selfie, clips, **notas de voz del cliente = instrucciones**). Hoja de contacto de cada video.
- Determinar: objetivo (opinión, convocatoria, respaldo, presentar a un tercero), la frase más fuerte (hook), qué noticia "sacar" en titular.
- Si falta material (enlace bloqueado, foto sin contexto), pedirlo **una vez** y preparar mientras tanto todo lo demás.

## 3. Planificar (en `plan.json` + notas)
- Estructura de `knowledge/storytelling/estructuras.md` o una nueva justificada. Hook ≤ 2 s.
- Marcar repeticiones a cortar (regla 2b), muletillas, risas. Cada gráfico/foto con su palabra ancla y su porqué.

## 4. Crear
- Seguir `knowledge/editing/flujo-tecnico.md` (cutplan → re-transcribir → build3 → check → snapshot → render → audio_synth → `herramientas/mezcla.py`).
- Re-transcribir el corte: no se perdió ninguna palabra. Huecos raros → transcribir el tramo aislado.

## 5. Evaluar y criticar
- `python3 herramientas/qa.py final.mp4 --index public/index.html --voz cut.mp4 --cortes`: cero FAIL; cada WARN explicado o corregido.
- Ejecutar `/critique` (rúbrica). Corregir lo verificable que baje alguna nota de 65 (máx. 2 iteraciones de render salvo que el usuario pida más).

## 6. Entregar y aprender
- Carpeta `AAAA-MM-DD-tema/` (MP4, `momentos.png`, `transcripcion.txt`, `QA.md`, `proyecto/`), commit + push, enviar MP4.
- Ejecutar `/learn` con lo nuevo. Responder en español: qué se hizo, decisiones, riesgos, lo que falta.
