---
titulo: Revisión — Mensaje para el Tigre (niño ganadero)
tipo: registro
confianza: alta
fuente: entrega 2026-12-06 + QA
actualizado: 2026-12-06
---
# Mensaje para el Tigre (2026-12-06)
**Encargo (nota de voz del cliente):** "es el sobrino de James… me pidieron el favor… para que le llegue al Tigre" → video viral con dos clips del niño para el presidente Abelardo.
**Material:** clip 1 (9 s, niño con ruana en una feria gritando "¡Ve!"; guardado 1024×576 con rotación −90); clip 2 (74 s, niño pequeño en plano abierto junto a premios "Campeón Supremo Cárnico", un adulto le pregunta fuera de cámara).
**Errores evitados:** (1) Whisper con `initial_prompt` "inventó" "El Tigre, firme por la patria" en el clip 1 (el niño solo dice "¡Ve! ¡Venga!") → nunca usar prompts con frases esperadas; (2) Whisper no entiende voz infantil ("ganarero", "holapac") → subtítulos escritos a mano con tiempos verificados; (3) `cutplan.py` ignoraba la rotación → corregido.
**Decisiones:** velocidad 1.0 (no acelerar voz de niño); solo frases claras del niño; "Estamos en La Victoria…" omitida (repite el nombre de la finca); tono positivo, sin ataques (sale un menor); zoom de cámara hacia el niño (sale pequeño en el plano abierto); bandera translúcida y zoom al niño en su frase clave; música en modo mayor (nuevo en audio_synth); cierre con foto CC0 de Abelardo + llamada a compartir/etiquetar.
**Dudas a confirmar:** nombre de la finca ("La Victoria de Brangus"? Whisper oye "Brancus"); "chiquitico" (Whisper: "gini tico"); consentimiento de los padres para publicar al niño.
**QA:** 19.3 s, −13.7 LUFS, TP −2.1, 12/12 OK.
