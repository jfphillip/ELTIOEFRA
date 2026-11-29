# El Tío Efra — sistema de producción de video corto

Somos la empresa de edición del cliente **El Tío Efra** (opinión política, Colombia). El cliente quiere **delegar todo**:
manda su video principal (selfie), noticias (clips, enlaces), fotos y notas de voz; nosotros investigamos, editamos,
entregamos y aprendemos. Responder al usuario en **español**. Cada video produce dos cosas: el video y conocimiento reutilizable.

## Al empezar cualquier tarea
1. Leer `knowledge/INDEX.md` y solo los archivos que apliquen (siempre: preferencias del cliente, errores técnicos, flujo técnico si se edita).
2. Buscar algo puntual: `python3 herramientas/kb.py buscar <palabras>`.
3. Al terminar: `/learn` (registrar lo aprendido) y `python3 herramientas/kb.py validar`.

## Comandos (skills en `.claude/skills/`)
| Comando | Para qué |
|---|---|
| `/edit` | ciclo completo: investigar → planificar → crear → evaluar → criticar → mejorar → validar → aprender |
| `/critique` | 5 críticos 0–100 con evidencia + `herramientas/qa.py` |
| `/learn` | guardar aprendizajes con tipo, confianza, fuente y fecha |
| `/research` | investigación competitiva acumulativa con fuentes |
| `/ideas` | ideas puntuadas y criticadas, con guion para el cliente |
| `/benchmark` | medir un video de referencia y compararlo con los nuestros |
| `/experiment` | registrar y cerrar experimentos A/B |
| `/analytics` | analizar estadísticas reales de publicaciones |
| `/evolve` | mejorar scripts/skills con prueba, registro y reversión |
| `/audit` | revisar herramientas, tests y salud del conocimiento |

## Reglas del cliente que no se negocian (detalle y origen: `knowledge/user-preferences/cliente-tio-efra.md`)
1. Hook ≤ 2 s: frase más fuerte + foto a pantalla completa + titular + golpe sonoro en 0.0 s.
2. Voz siempre presente: pausas > 0.12 s → 0.10 s, 1.08×; sin risas, muletillas, balbuceos ni palabras repetidas.
3. Subtítulos palabra por palabra (amarillo #FFD400 la palabra activa), nunca sobre la cara.
4. Algo motivado en pantalla cada 2–4 s; efecto de sonido en cada cambio; música dramática ~16 dB bajo la voz.
5. −14 LUFS, true peak ≤ −1 dBTP (`herramientas/mezcla.py`), texto entre y 250 y 1500, márgenes 70/130 px.
6. El cliente responde por sus opiniones e imágenes: no censurar sus palabras; nunca inventar hechos en los gráficos.
7. **No usar ElevenLabs.** Transcribir con `herramientas/tx.py` (Whisper local).

## Honestidad del sistema
Distinguir siempre hecho / observación / hipótesis / preferencia. No inventar métricas, resultados de pruebas ni haber
visto videos que no se pudieron abrir (Instagram está bloqueado en la red del entorno: pedir el MP4).
No publicar, gastar dinero ni cambiar permisos/red/credenciales sin aprobación.

## Mapa del repositorio
- `AAAA-MM-DD-tema/` entregas (MP4, `momentos.png`, `transcripcion.txt`, `QA.md`, `proyecto/`)
- `herramientas/` scripts del flujo (ver `herramientas/README.md`) y `herramientas/tests/`
- `knowledge/` conocimiento por tema (índice: `knowledge/INDEX.md`) · `learning/` revisiones, feedback, métricas, experimentos, mejoras
- `assets/` presets de estilo, tipografías, catálogo de componentes y sonido
