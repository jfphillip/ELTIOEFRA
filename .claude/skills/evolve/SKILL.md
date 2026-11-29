---
name: evolve
description: Safely improve the repo's own skills, scripts, templates and workflow when evidence shows a need - with justification, tests, comparison to previous behavior, reversibility and a log entry. Use when a recurring problem appears, after a critique finds a systematic flaw, or when the user says "mejora el sistema", "evoluciona".
---
# /evolve
1. Necesidad con evidencia (QA, crítica, nota del cliente, bug repetido). Sin evidencia → anotar como hipótesis, no cambiar.
2. Cambio mínimo que lo resuelve; preservar lo que funciona. No tocar credenciales, permisos, red ni CLAUDE.md fundamental sin pedirlo.
3. Probar: `python3 -m unittest discover herramientas/tests` + la prueba específica (antes vs después con números).
4. Registrar en `learning/improvement-log/registro-mejoras.md` (fecha, cambio, motivo, prueba, estado confirmada/experimental, cómo revertir). Commit propio.
5. Si cambia un parámetro del flujo, actualizar `knowledge/editing/flujo-tecnico.md`.
