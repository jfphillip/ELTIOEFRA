---
titulo: Historial de mejoras del sistema
tipo: registro
confianza: alta
fuente: commits del repositorio
actualizado: 2026-11-29
---
# Mejoras (más reciente arriba). Estado: confirmada = probada con evidencia; experimental = sin probar en producción.
| Fecha | Cambio | Motivo | Prueba | Estado | Revertir |
|---|---|---|---|---|---|
| 2026-11-29 | `herramientas/mezcla.py` (TP −2, limiter 0.79, re-mezcla si TP > −1) | QA: 4 entregas con TP −0.4/−0.5 | remezcla Lafaurie: −14.1 LUFS, −2.0 dBTP | confirmada | volver al ffmpeg anterior (en flujo-tecnico.md) |
| 2026-11-29 | `herramientas/qa.py` | no había control objetivo | 5 entregas medidas; tests | confirmada | borrar archivo |
| 2026-11-29 | `herramientas/kb.py` + `knowledge/INDEX.md` | recuperar conocimiento sin leer todo | `kb.py validar` 0 errores; tests | confirmada | borrar |
| 2026-11-29 | Skills `/research /ideas /edit /critique /learn /benchmark /experiment /analytics /evolve /audit` | directiva maestra | archivos válidos; descubrimiento en sesión nueva sin comprobar | experimental | borrar `.claude/skills/*` |
| 2026-11-28 | `build3.py` repara palabras de duración 0 | subtítulo fantasma | snapshot + 0 solapes | confirmada | git revert |
| 2026-11-27 | `cutplan.py`, `build3.py`, `style3.css`, `audio_synth.py`, CLAUDE.md | estandarizar el flujo | 3 entregas | confirmada | git revert |
