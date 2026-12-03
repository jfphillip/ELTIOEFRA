---
titulo: Herramientas disponibles y capacidades comprobadas
tipo: hecho
confianza: alta
fuente: pruebas en el entorno "El Tio Efra EDITOR" 2026-11-25 a 2026-11-29
actualizado: 2026-12-03
---
# Herramientas (probadas, no supuestas)

| Herramienta | Estado | Uso real |
|---|---|---|
| HyperFrames CLI 0.9.93 (`/opt/video-tools/hyperframes`) | OK | composición HTML+GSAP, `check`, `snapshot`, `render` |
| `hyperframes measure cuts` | OK (probado 2026-11-29) | cortes duros + plano más largo; lo usa `qa.py --cortes` |
| `hyperframes audio` | OK (probado) | onsets/loudness por momento; útil para verificar que los SFX caen donde deben |
| `hyperframes measure events/look/face` | sin probar | candidatos para /benchmark de videos de referencia |
| Biblioteca SFX de media-use (21 sonidos, Pixabay Content License: uso comercial sin atribución) | OK, usada desde 2026-11-30 | `herramientas/sfx_biblioteca.py`, ganancias calibradas |
| faster-whisper medium (Systran, cache HF local) | OK | transcripción por palabra; a veces devuelve palabras de duración 0 (ver failed-experiments) |
| Parakeet (hyperframes transcribe) | FALLA | el instalador de Node no pasa por el proxy |
| yt-dlp | OK para hosts permitidos | **Instagram y YouTube bloqueados** por la red (403 del proxy, 2026-11-28 / 2026-11-30); TikTok sin probar |
| Remotion CLI | instalado, sin usar | — |
| video-use | instalado | requiere ElevenLabs → **prohibido por el usuario** |
| ElevenLabs | NO USAR | instrucción del usuario 2026-11-26 |
| `herramientas/commons.py` (Wikimedia Commons) | OK desde 2026-12-02 (videos: `filetype:video` funciona pero no hay noticias; ráfagas → 429, esperar ~20 s) | buscar/bajar imágenes con licencia comercial (CC0, PD, CC BY, CC BY-SA) + JSON de autor y licencia |
| Red | Hugging Face + Wikimedia (commons, upload, thumb) permitidos; Hugging Face (huggingface.co, cdn-lfs.hf.co, cas-bridge/cas-server.xethub.hf.co, us.aws.cdn.hf.co) | resto: solo gestores de paquetes |
