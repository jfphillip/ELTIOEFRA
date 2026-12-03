---
titulo: Experimentos abiertos y cerrados
tipo: registro
confianza: media
fuente: decisiones de edición 2026-11-23 a 2026-11-29
actualizado: 2026-12-03
---
# Experimentos
Formato: hipótesis → variante A/B → métrica → resultado. Sin estadísticas reales, ningún experimento puede cerrarse como "rinde más".

| ID | Hipótesis | Variante | Métrica | Estado |
|---|---|---|---|---|
| E1 | Hook flash-forward (frase del cliente) retiene más que titular de noticia | Lafaurie (flash-forward) vs Bodegas (titular) vs Colombia en alerta (frase de apertura natural + titular, sin repetir) | retención a 3 s | abierto: faltan métricas (3 variantes publicadas) |
| E2 | Cortar pausas a 0.10 s + 1.08× no se siente artificial | Bodegas v2, Lafaurie | queja del cliente | sin queja hasta ahora |
| E3 | Ningún plano > 8 s mejora el ritmo | Colombia en alerta: cambio de encuadre por sección + 2.ª foto | plano más largo ≤ 8 s (qa.py) | técnica lograda (7.4 s); efecto en retención sin medir |
| E5 | Marcar videos de un mismo tema como serie ("PARTE 2", mismo hook visual) aumenta retención/seguimiento | Parte 2 Procuraduría, Parte 3 8.000 millones | vistas y seguidores vs parte 1 | abierto: faltan métricas |
| E4 | SFX de la biblioteca de media-use suenan más profesionales que los sintetizados | Colombia en alerta usa biblioteca (calibrada); sintetizados como control | opinión del usuario | aplicado; falta la opinión del usuario |
