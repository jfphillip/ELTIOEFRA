# Herramientas

| Script | Hace | Uso |
|---|---|---|
| `tx.py` | transcripción por palabra (faster-whisper) | `HF_HUB_OFFLINE=1 python3 -I tx.py Systran/faster-whisper-medium audio16k.wav words.json` |
| `cutplan.py` | corte por energía sin pausas, 1.08×, tarjeta para clips horizontales → `cut.mp4`, `sections.json` | `cutplan.py DIR` (DIR con a.mp4, b.mp4, `*_clean.wav`, `*_clean_db.npy`, `plan.json`) |
| `build3.py` + `style3.css` | página HyperFrames anclada a palabras + `cues.json` (estructura A: opinión + noticia) | `build3.py DIR` |
| `audio_synth.py` | música dramática y SFX sintetizados en los cues | `audio_synth.py DIR cues.json` |
| `mezcla.py` | mezcla final −14 LUFS, true peak ≤ −1 dBTP garantizado | `mezcla.py render.mp4 music.wav sfx.wav final.mp4` |
| `qa.py` | control de calidad objetivo (loudness, TP, negros, congelados, pausas, subtítulos, cortes) → `QA.md` | `qa.py final.mp4 --index public/index.html --voz cut.mp4 --cortes` |
| `kb.py` | buscar / listar / validar la base de conocimiento | `kb.py buscar hook` · `kb.py validar` |

Tests: `python3 -m unittest discover herramientas/tests` (usan medios sintéticos generados con ffmpeg).
