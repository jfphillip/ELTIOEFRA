---
name: audit
description: Audit the repository and environment - tools installed and working, skills, knowledge base health, stale knowledge, unused capabilities, broken scripts - and fix what is safe. Use at the start of a new session after long gaps, when something fails unexpectedly, or when the user says "audita", "revisa el sistema".
---
# /audit
1. Herramientas: `hyperframes --version`, `yt-dlp --version`, `ffmpeg -version`, `python3 -c "import faster_whisper"`, caché de Whisper en `~/.cache/huggingface/hub`. Comparar con `knowledge/editing/herramientas-validadas.md`.
2. Tests: `python3 -m unittest discover herramientas/tests`.
3. Conocimiento: `python3 herramientas/kb.py validar`; listar archivos con `actualizado` > 30 días y `confianza: baja` que ya tengan evidencia para subir o bajar.
4. Proyectos abiertos (`learning/project-reviews/` con "abierto") y experimentos sin cerrar.
5. Capacidades sin usar (p. ej. SFX de media-use, `hyperframes measure events/look`, Remotion) → proponer un experimento.
6. Reportar: OK / roto / desactualizado / oportunidades; arreglar lo seguro y registrar en el historial de mejoras.
