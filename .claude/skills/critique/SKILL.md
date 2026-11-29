---
name: critique
description: Self-critique a rendered video from five perspectives (creative, retention, audiovisual, strategy, technical) scored 0-100 with observable evidence, using the repo rubric and qa.py. Use after every render, or when the user asks "critica", "evalúa", "qué tan bueno quedó".
---
# /critique
1. Medir: `python3 herramientas/qa.py VIDEO --index ... --voz ... --cortes --out <carpeta>` (si faltan index/voz, sin ellos).
2. Mirar: `qa-sheet.png` + snapshots de cada momento clave (hook 0–2 s, cada foto, cada sello, cierre). Escuchar no es posible: decirlo; usar medidas.
3. Puntuar con `learning/skill-evaluations/rubrica-critica.md`: cada crítico con nota y evidencias (timestamp, número de QA, snapshot). Sin notas altas por defecto.
4. Listar correcciones ordenadas por impacto/esfuerzo; aplicar las verificables antes de entregar.
5. Guardar `learning/skill-evaluations/AAAA-MM-DD-critica-<proyecto>.md` (front matter) y añadirlo a `knowledge/INDEX.md`.
Las notas son estimaciones internas, nunca predicciones de viralidad.
