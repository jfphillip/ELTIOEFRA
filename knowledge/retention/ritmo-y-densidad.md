---
titulo: Ritmo y densidad visual medidos en nuestras entregas
tipo: observacion
confianza: media
fuente: herramientas/qa.py --cortes sobre las 5 entregas (2026-11-29); sin métricas de plataforma todavía
actualizado: 2026-12-05
---
# Ritmo medido (cortes duros detectados por `hyperframes measure cuts`)

| Entrega | Duración | Cortes | Cortes/10 s | Plano más largo | Pausas de voz > 0.35 s |
|---|---|---|---|---|---|
| Yina Garrido v1 | 37.1 s | 0 | 0 | 37.1 s (solo gráficos encima) | no medido |
| Bodegas v1 | 49.2 s | 6 | 1.22 | 23.0 s | sí (sin cortar) |
| Bodegas v2 | 35.9 s | 13 | 3.62 | 9.9 s | 0 |
| Lafaurie v1 | 52.6 s | 16 | 3.04 | 14.3 s (tarjeta de radio) | 0 |
| Lafaurie v2 | 51.6 s | 15 | 2.90 | 14.3 s (tarjeta de radio) | 0 |
| Colombia en alerta v1 | 38.8 s | 12 | 3.08 | 7.4 s | 0 |
| Sexo, poder y contratos v1 | 21.9 s | 9 | 4.09 | 3.8 s | 0 |
| Sexo, poder y contratos v2 | 18.8 s | 9 | 4.76 | 3.8 s | 0 |
| Parte 2 Procuraduría v1 | 34.6 s | 17 | 4.91 | 6.7 s | 0 |
| Parte 3 8.000 millones v1 | 39.9 s | 12 | 3.01 | 6.1 s | 0 |
| Galán pena o gloria v1 | 31.2 s | 11 | 3.51 | 5.4 s | 0 |
| Justicia jueces por mérito v1 | 44.6 s | 16 | 3.59 | 5.2 s | 0 |

**Observación:** las notas del cliente pidieron más ritmo justo después de las entregas de 0–1.2 cortes/10 s; desde
~3 cortes/10 s solo hubo ajustes finos. Correlación, no causalidad: no hay métricas de retención.

**Resultado E3 (2026-11-30):** cambiar el encuadre (1.0 ↔ 1.1, corte seco) al inicio de cada sección + una segunda foto bajó el plano más largo a 7.4 s sin agregar material. Técnica confirmada como herramienta; su efecto en retención sigue sin medir.

**Hipótesis original:** el tramo de 14 s de la tarjeta de radio es el punto más débil del video Lafaurie: un único
plano con solo sellos encima. Probar romperlo con fotos/cutaways cada 3–4 s.

**Advertencia:** "plano más largo" mide cortes duros, no cambios de gráficos; un plano largo con gráficos activos no es
necesariamente aburrido. Juzgar con snapshots.
