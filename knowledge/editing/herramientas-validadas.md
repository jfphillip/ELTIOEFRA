---
titulo: Herramientas disponibles y capacidades comprobadas
tipo: hecho
confianza: alta
fuente: pruebas en el entorno "El Tio Efra EDITOR" 2026-11-25 a 2026-11-29
actualizado: 2026-11-29
---
# Herramientas (probadas, no supuestas)

| Herramienta | Estado | Uso real |
|---|---|---|
| HyperFrames CLI 0.9.93 (`/opt/video-tools/hyperframes`) | OK | composición HTML+GSAP, `check`, `snapshot`, `render` |
| `hyperframes measure cuts` | OK (probado 2026-11-29) | cortes duros + plano más largo; lo usa `qa.py --cortes` |
| `hyperframes audio` | OK (probado) | onsets/loudness por momento; útil para verificar que los SFX caen donde deben |
| `hyperframes measure events/look/face` | sin probar | candidatos para /benchmark de videos de referencia |
| Biblioteca SFX de media-use (21 sonidos, licencia en `skills/media-use/audio/assets/sfx/CREDITS.md`) | disponible, **no usada aún** | alternativa a los SFX sintetizados |
| faster-whisper medium (Systran, cache HF local) | OK | transcripción por palabra; a veces devuelve palabras de duración 0 (ver failed-experiments) |
| Parakeet (hyperframes transcribe) | FALLA | el instalador de Node no pasa por el proxy |
| yt-dlp | OK para hosts permitidos | **Instagram bloqueado** por la red (403 del proxy, 2026-11-28); TikTok sin probar |
| Remotion CLI | instalado, sin usar | — |
| video-use | instalado | requiere ElevenLabs → **prohibido por el usuario** |
| ElevenLabs | NO USAR | instrucción del usuario 2026-11-26 |
| Red | Hugging Face permitido (huggingface.co, cdn-lfs.hf.co, cas-bridge/cas-server.xethub.hf.co, us.aws.cdn.hf.co) | resto: solo gestores de paquetes |
