---
name: experiment
description: Design and track an editing experiment (A/B variant of hook, pacing, music, graphics) with hypothesis, metric and result in learning/experiments. Use when trying something new in an edit, or the user says "probemos", "experimento", "variante".
---
# /experiment
1. Escribir la hipótesis falsable y la métrica (de QA, del usuario o de la plataforma). Una variable por experimento.
2. Registrar fila en `learning/experiments/experimentos.md` (ID, hipótesis, variantes, métrica, estado=abierto).
3. Producir la variante (si es A/B real, dos renders con la misma base; nombrar `-A`/`-B`).
4. Cerrar solo con evidencia: métricas reales (`/analytics`) o nota explícita del usuario. Resultado → `/learn` (successful- o failed-experiments). Sin datos, queda abierto.
