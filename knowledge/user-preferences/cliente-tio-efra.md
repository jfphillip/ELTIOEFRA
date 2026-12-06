---
titulo: Preferencias y reglas del cliente El Tío Efra
tipo: preferencia
confianza: alta
fuente: notas del cliente y del usuario (editor) 2026-11-23 a 2026-11-28, ver learning/feedback/registro-feedback.md
actualizado: 2026-12-06
---
# Cliente: El Tío Efra

**Perfil.** Creador de opinión política en Colombia (oposición al petrismo, apoyo a Abelardo de la Espriella).
Graba selfies verticales de 20–45 s con el móvil (casa o carro, luz variable). Quiere **delegar todo**: manda su video
principal + noticias (clips de radio/TV, enlaces de Instagram), fotos y a veces una nota de voz con la idea. Objetivo
declarado: **recuperar seguidores** ("me estoy quedando sin seguidores", 2026-11-23).

**Responsabilidad del contenido.** El cliente asume sus opiniones, ataques, críticas e imágenes (usuario, 2026-11-27).
No censuramos sus palabras en subtítulos. Sí: no inventamos hechos en los gráficos; los gráficos citan lo que él o la
noticia dicen.

## Reglas confirmadas (cada una salió de una nota real)
| # | Regla | Origen |
|---|---|---|
| 1 | Hook ≤ 2 s: la frase más fuerte (flash-forward) + foto a pantalla completa + titular desde el fotograma 0 | usuario 2026-11-27 "el hook tiene que ser mucho más rápido" |
| 2 | Voz siempre presente, sin pausas; quitar risas, balbuceos, muletillas | usuario 2026-11-26 y 2026-11-27 |
| 3 | Sin palabras/frases repetidas (cortar la segunda) | usuario 2026-11-28 ("los colombianos" ×2) |
| 4 | Subtítulos palabra por palabra | cliente 2026-11-26 "ponerle subtítulos" |
| 5 | Más interactivo: transiciones y efectos que generen retención | cliente 2026-11-26 |
| 6 | Efecto de sonido en cada cambio de imagen/título/efecto | usuario 2026-11-26 |
| 7 | Música de drama | usuario 2026-11-26 |
| 8 | Imágenes más profesionales, voz más nítida | cliente 2026-11-23 |
| 10 | Voz natural, **sin brillo**: no realzar agudos (EQ en `herramientas/voz.py`) | cliente 2026-12-02 "su voz suena con mucho brillo" |
| 11 | Ni siquiera repeticiones retóricas: "la Casa de Nariño" dos veces también molestó | cliente 2026-12-02 |
| 9 | Si manda una noticia, "sacar la noticia": titular tipo noticiero con lo esencial | cliente 2026-11-26 y 2026-11-28 |

## Imágenes cuando el cliente no manda
- El usuario autoriza usar stock o imágenes relacionadas (2026-12-02). Usar solo licencias de uso comercial (Wikimedia Commons vía `herramientas/commons.py`); **no Google Imágenes** (derechos de autor). Créditos CC BY/BY-SA en `creditos.txt` para la descripción.
- No usar imágenes de documentos/personas ajenas al caso presentadas como si fueran del caso.
- No usar fotos de niños reales identificables para ilustrar un argumento político (paisaje en su lugar).
- Si una foto no muestra exactamente lo que dice el rótulo (p. ej. reunión donde solo sale una persona), rotular con fecha y fuente ("Casa de Nariño, nov. 2023 · Foto: Presidencia").
- Videos de la noticia: Commons no los tiene y medios/YouTube están bloqueados → pedir el MP4 si el cliente lo tiene; si no, fotos + gráficos animados (contadores, lluvia de billetes).

## Autonomía (2026-12-05)
- El cliente quiere que el equipo sea **autónomo**: investigar, poner fotos/videos y decidir la edición sin pedir permiso. Los videos entregados "le han gustado".
- Implica: no esperar material; buscar imágenes con licencia, reordenar frases para un hook más fuerte, unir varios clips del mismo tema en un solo video.

## Videos con menores (2026-12-06)
- Tono positivo, sin ataques ni burlas; no acelerar la voz del niño; no añadir datos personales (finca/ubicación) más allá de lo que dice el propio video; recordar al usuario confirmar el consentimiento de los padres.
- Nunca atribuir al niño frases que no dijo (verificar cada frase sin prompts).

## Aprobado explícitamente
- Sexo, poder y contratos v1: "le gustó el video" (cliente 2026-12-02), con dos correcciones (repetición y brillo de voz) → v2.
- Lafaurie–Cepeda v1: "de resto el video está bien editado" (usuario 2026-11-28). Es la referencia de estilo vigente.

## Pendiente de confirmar
- Si el flash-forward (la misma frase en el hook y al final) le molesta: se ofreció cambiarlo el 2026-11-28, sin respuesta.
- Duración ideal: entregas de 37–52 s sin queja; no hay métricas.
