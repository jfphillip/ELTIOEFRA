# Herramientas

| Script | Hace | Uso |
|---|---|---|
| `voz.py` | limpia la voz (EQ cálida vigente) → `X_clean.wav` + envolvente `X_clean_db.npy` + umbral sugerido | `voz.py a.mp4 a` · `voz.py b.mp4 b --radio` |
| `tx.py` | transcripción por palabra (faster-whisper) | `HF_HUB_OFFLINE=1 python3 -I tx.py Systran/faster-whisper-medium audio16k.wav words.json` |
| `cutplan.py` | corte por energía sin pausas, 1.08×, tarjeta para clips horizontales → `cut.mp4`, `sections.json` | `cutplan.py DIR` (por cada fuente X del plan: `X.mp4`, `X_clean.wav`, `X_clean_db.npy`; + `plan.json`) |
| `build3.py` + `style3.css` | página HyperFrames anclada a palabras + `cues.json` (estructura A: opinión + noticia) | `build3.py DIR` |
| `hf_base.py` | bloques comunes para la página de cada video (subtítulos, anclas, cutaways, flash, cámara, cues) | `from hf_base import Video` en el `build.py` del proyecto |
| `sfx_biblioteca.py` | efectos de la biblioteca Pixabay calibrados sobre los cues | `sfx_biblioteca.py DIR cues.json` |
| `audio_synth.py` | música dramática y SFX sintetizados en los cues | `audio_synth.py DIR cues.json` |
| `mezcla.py` | mezcla final −14 LUFS, true peak ≤ −1 dBTP garantizado; `--calma T0,T1` baja la música | `mezcla.py render.mp4 music.wav sfx.wav final.mp4` |
| `qa.py` | control de calidad objetivo (loudness, TP, negros, congelados, pausas, subtítulos, cortes) → `QA.md` | `qa.py final.mp4 --index public/index.html --voz cut.mp4 --cortes` |
| `commons.py` | imágenes de Wikimedia Commons con licencia comercial + autor/licencia en JSON | `commons.py buscar "Casa de Nariño"` · `commons.py bajar "File:X.jpg" out.jpg` |
| `kb.py` | buscar / listar / validar la base de conocimiento | `kb.py buscar hook` · `kb.py validar` |

Tests: `python3 -m unittest discover herramientas/tests` (usan medios sintéticos generados con ffmpeg).
