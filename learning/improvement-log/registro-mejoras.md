---
titulo: Historial de mejoras del sistema
tipo: registro
confianza: alta
fuente: commits del repositorio
actualizado: 2026-12-06
---
# Mejoras (más reciente arriba). Estado: confirmada = probada con evidencia; experimental = sin probar en producción.
| Fecha | Cambio | Motivo | Prueba | Estado | Revertir |
|---|---|---|---|---|---|
| 2026-12-06 | `audio_synth.py`: modo mayor (`cues["modo"]="mayor"`) + fundidos recortados para videos cortos | mensaje positivo con un niño; crash en 19 s | test Musica OK; mezcla −13.7 LUFS | confirmada | quitar la clave "modo" |
| 2026-12-06 | `cutplan.is_portrait` con rotación | clip de móvil 1024×576 rotado | a.mp4 detectado vertical | confirmada | git revert |
| 2026-12-05 | `voz.py`: envolvente de detección automática para grabaciones ruidosas | carro con piso −29 dB: 0 pausas detectadas | umbrales sugeridos −67/−60 (a mano: −64/−60); grabación silenciosa sin cambios (−36) | confirmada | borrar el bloque `if p[0] > -42` |
| 2026-12-05 | `commons.py`: mínimo 4 s entre peticiones | 429 y esperas de minutos en descargas seguidas | descargas posteriores sin bloqueos | confirmada | MIN_GAP = 0 |
| 2026-12-02 | `voz.py` (limpieza de voz con EQ cálida, estándar para todos los proyectos) | cliente: "mucho brillo"; la cadena se copiaba a mano | agudos 4–8 kHz: −18.8 → −22.6 dB en la mezcla final; graves +1.4 dB; mismo resultado que la cadena probada | confirmada | usar la cadena anterior (documentada en voz.py) |
| 2026-12-02 | `commons.py` (Wikimedia Commons con licencia y autor) | el cliente no mandó imágenes; el usuario autorizó stock | 5 imágenes bajadas y usadas; licencias filtradas | confirmada | no usarlo |
| 2026-12-02 | `hf_base.Video.write(no_caps=...)` | subtítulos duplicaban las palabras gigantes del hook | snapshot + tests 8/8 | confirmada | omitir el parámetro |
| 2026-11-30 | `hf_base.py` (bloques comunes de la página) | build3.py estaba atado al video Lafaurie | video Colombia en alerta construido con él: check 0 errores, QA 12/12 | confirmada | usar build3.py |
| 2026-11-30 | `sfx_biblioteca.py` (E4) con ganancias calibradas | probar SFX de biblioteca | efectos vs voz medidos: impactos 0.3/1.4 dB, ligeros −7.5…−9.2 dB; test | confirmada (gusto del usuario pendiente) | usar sfx de audio_synth.py |
| 2026-11-30 | `mezcla.py --calma` | momento de respeto sin música encima | mezcla −14.3 LUFS / −2.0 dBTP | confirmada | omitir el flag |
| 2026-11-30 | `cutplan.py` multi-fuente | fallaba sin clip b | corte de 1 fuente OK; misma lógica de corte | confirmada | git revert |
| 2026-11-29 | Skills automáticas: sección "Automático" en CLAUDE.md + hook SessionStart `herramientas/auditoria_inicio.py` (`.claude/settings.json`) | el usuario no quiere escribir comandos | auditoría ejecutada a mano: 22 s, reporte correcto; skills detectadas en la sesión | confirmada (hook en sesión nueva: por confirmar) | borrar `.claude/settings.json` y la sección |
| 2026-11-29 | `herramientas/mezcla.py` (TP −2, limiter 0.79, re-mezcla si TP > −1) | QA: 4 entregas con TP −0.4/−0.5 | remezcla Lafaurie: −14.1 LUFS, −2.0 dBTP | confirmada | volver al ffmpeg anterior (en flujo-tecnico.md) |
| 2026-11-29 | `herramientas/qa.py` | no había control objetivo | 5 entregas medidas; tests | confirmada | borrar archivo |
| 2026-11-29 | `herramientas/kb.py` + `knowledge/INDEX.md` | recuperar conocimiento sin leer todo | `kb.py validar` 0 errores; tests | confirmada | borrar |
| 2026-11-29 | Skills `/research /ideas /edit /critique /learn /benchmark /experiment /analytics /evolve /audit` | directiva maestra | archivos válidos; detectadas automáticamente al iniciar la sesión del 2026-11-29 | confirmada | borrar `.claude/skills/*` |
| 2026-11-28 | `build3.py` repara palabras de duración 0 | subtítulo fantasma | snapshot + 0 solapes | confirmada | git revert |
| 2026-11-27 | `cutplan.py`, `build3.py`, `style3.css`, `audio_synth.py`, CLAUDE.md | estandarizar el flujo | 3 entregas | confirmada | git revert |
