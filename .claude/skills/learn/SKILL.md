---
name: learn
description: Record what a project taught into the persistent knowledge base (knowledge/ and learning/), with type, confidence, source and date, and keep the index valid. Use after every delivery, after any client/user note, or when the user says "aprende", "guarda esto", "memoriza".
---
# /learn
1. Clasificar cada aprendizaje: **hecho** (medido/probado), **observacion** (visto en nuestros proyectos), **hipotesis** (sin evidencia), **preferencia** (lo dijo el cliente/usuario).
2. Destino:
   - nota del cliente/usuario → fila en `learning/feedback/registro-feedback.md`; si es una regla → `knowledge/user-preferences/cliente-tio-efra.md` (tabla de reglas con origen).
   - bug/fallo → `knowledge/failed-experiments/errores-tecnicos.md` (síntoma, causa, prevención).
   - parámetro probado → `knowledge/editing/flujo-tecnico.md`.
   - métrica de QA → `knowledge/retention/ritmo-y-densidad.md` (fila nueva).
   - proyecto → `learning/project-reviews/AAAA-MM-DD-tema.md`.
3. Actualizar el campo `actualizado` y, si cambia, `confianza`. Si una regla nueva contradice una vieja, reemplazar la vieja (no dejar ambas).
4. Archivo nuevo → enlazarlo en `knowledge/INDEX.md`. Ejecutar `python3 herramientas/kb.py validar` (0 errores).
5. Un solo éxito no se convierte en regla universal: queda como observación hasta repetirse.
