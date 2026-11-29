# Recursos reutilizables

| Carpeta | Contenido |
|---|---|
| `reusable-templates/` | la plantilla vigente es código: `herramientas/build3.py` (estructura A, opinión + noticia) + `herramientas/style3.css` |
| `motion-graphics/` | catálogo de componentes de build3 (abajo) |
| `transitions/` | flash amarillo 2 frames, whip-zoom de foto (scale 1.35→1, rot −2°→0, 0.28 s), punch-in de cámara (1.12–1.26, 0.22 s) |
| `visual-effects/` | Ken Burns 1.05→1.2, sacudida (x ±12 px, 6 rebotes de 35 ms) en golpes |
| `sound-design/` | `herramientas/audio_synth.py` (música re menor + whoosh/hit/pop/swipe/thump/riser/buzz sintetizados). Alternativa sin probar: 21 SFX de `/opt/video-tools/hyperframes/skills/media-use/audio/assets/sfx/` |
| `typography/` | Inter / Inter Display (SIL Open Font License), las de los subtítulos y titulares |
| `style-presets/` | `tio-efra.md`: paleta y medidas |

## Componentes en build3.py (ids)
hook (titular + kicker + subtítulo) · bar (etiqueta fija) · cut* (foto a pantalla completa con Ken Burns) · lab* (rótulo rojo) ·
vs (versus de dos palabras) · nlab (LA REVELACIÓN) · stamp (sello con sacudida) · chip · val (lista ✔→✖) · q (cita amarilla) ·
party (kicker + palabra gigante) · coh2 (palabra final gigante) · end (cierre COMENTA/SÍGUEME) · prog (barra tricolor) · cap* (subtítulos).
