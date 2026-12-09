# HANDOFF · Apuntes Escolares

## Objetivo
Web gratuita de guías de estudio (1º Primaria → 2º Bachillerato, LOMLOE Región de Murcia) en GitHub Pages.
Fase 0 (hecha): portal + plantilla común + guía piloto de Matemáticas II. Fase 1 (en curso): resto de materias de PAU de 2º Bach.

## Dónde me quedé (9 de diciembre de 2026)
- Fase 0 publicada. El usuario pidió seguir con las guías en este mismo repo: Fase 1 en curso.
- Portal: los cursos se pliegan y despliegan (`<details class="curso">`, estado en localStorage `ae-plegados`).
- Guía Matemáticas Aplicadas a las CC. SS. II publicada (`scripts/gen/mccss2/`): 10 temas, 10 reels, 10 simuladores (5 propios en `sims-guia.js`: gauss3, plineal, beneficio, muestras, intervalo), PAU 2025 ordinaria y extraordinaria (solo las cuestiones legibles), chuleta. `scripts/verifica_mccss2.py`: 59 comprobaciones correctas; cobertura 21/21.
- Guía Física publicada (`scripts/gen/fis2/`): 12 temas, 12 reels, 12 simuladores propios (`sims-guia.js`), PAU 2025 ordinaria y extraordinaria (solo apartados con datos legibles; fuente: web de Luis Roca, UM), chuleta. `scripts/verifica_fis2.py`: 85 comprobaciones correctas; cobertura 17/17; 24 vídeos verificados con oEmbed.
- Guía Química publicada (`scripts/gen/qui2/`): 12 temas, 12 reels, 12 simuladores propios (`sims-guia.js`), chuleta y 12 **problemas tipo PAU de elaboración propia** inspirados en los temas de la PAU 2025 de Murcia (el PDF oficial no tiene texto legible desde el contenedor; `pau.AVISO` lo explica en la página). `scripts/verifica_qui2.py`: 42 comprobaciones correctas; cobertura 17/17; 24 vídeos verificados con oEmbed. `paginas_comunes.py` admite ahora `AVISO` opcional en `pau.py`.
- Guía Lengua Castellana y Literatura II publicada (`scripts/gen/lcl2/`): 12 temas (texto, gramática y las lecturas obligatorias de Murcia: Hernández, Bernarda Alba, Nada, Crónica), 12 reels, 12 simuladores propios (medidor de versos con silabeo propio, analizador sintáctico paso a paso…), dos **exámenes modelo tipo PAU de elaboración propia** (`pau.AVISO`) y chuleta de análisis. Sin citas de Laforet ni García Márquez (con derechos); Hernández y Lorca sí (dominio público). Cobertura 16/16; 24 vídeos verificados con oEmbed.
- Guía Lengua Extranjera II: Inglés publicada (`scripts/gen/ing2/`): 12 temas (reading, paraphrase, vocabulario, tiempos, condicionales, pasiva, estilo indirecto, relativos, modales, use of English, essay, correo formal), 12 reels, 12 simuladores propios (verdadero/falso con cita, detector de copia en paráfrasis, corrector de essay y de correo formal…), un **examen modelo tipo PAU de elaboración propia** con la estructura de Murcia (3 + 3 + 4 puntos) y chuleta. Cobertura 12/12; 24 vídeos verificados con oEmbed.
- Guía Matemáticas II: 12 temas con las 12 partes, 12 reels, 12 simuladores, PAU 2025 ordinaria y extraordinaria resueltas, chuleta, currículo, imprimible.
- Guía Historia de España publicada (`scripts/gen/his2/`): 12 temas (de las raíces a la Transición), 12 reels, 12 simuladores (cronología, frontera medieval, herencia de Carlos I, reformas borbónicas, comentario guiado de la Constitución de 1812, comparador de constituciones, turno de partidos, focos económicos, República, fases de la guerra, franquismo, ordena la Transición), un **examen modelo tipo PAU de elaboración propia** con la estructura de Murcia 2026 (A: preguntas cortas anteriores a 1808; B: fuente; C: tema) y chuleta de fechas. `_fig.py` añade `eje()` para líneas de tiempo y `tabla()` ensancha sola si el texto no cabe. Cobertura 12/12; 24 vídeos verificados con oEmbed (sobre todo La cuna de Halicarnaso).
- Guía Biología publicada (`scripts/gen/bio2/`): 12 temas (agua, glúcidos y lípidos, proteínas y enzimas, ácidos nucleicos, célula, ciclo celular, catabolismo, fotosíntesis, expresión génica, mutaciones y herencia, biotecnología, inmunología), 12 reels, 12 simuladores (ósmosis, enzimas con Michaelis-Menten, cadena complementaria, traductor con el código genético completo, Punnett con herencia ligada al X, PCR, respuesta inmunitaria…), **examen modelo tipo PAU propio** con la estructura de Murcia 2026 (5 preguntas de 2 puntos: 1 y 2 obligatorias y competenciales; 3-5 con opción A/B) y chuleta. Vídeos: 17 verificados con oEmbed; los temas 3, 4, 5, 7, 9, 10 y 12 tienen uno y el tema 11 ninguno (pendiente: buscar más). `genera_guia.py` muestra un aviso si un tema no tiene vídeos; `genera_portal.py` llama «Biología» a la de 2.º de Bachillerato.
- Guía Historia de la Filosofía publicada (`scripts/gen/fil2/`): 12 temas (presocráticos-sofistas-Sócrates, Platón, Aristóteles, Agustín, Tomás, Descartes, Hume, Ilustración-Rousseau-Kant, Marx, Nietzsche, Ortega y Arendt, feminismo Wollstonecraft-Beauvoir), 12 reels, 12 simuladores (caverna, término medio, cinco vías, duda metódica, imperativo categórico, plusvalía…), **dos exámenes modelo propios** con la estructura de Murcia 2026 (se elige un texto: análisis, relación, disertación, desarrollo; reparto 2+2+3+3 orientativo) con textos en versión propia de autores de dominio público, y chuleta de autores. Ortega, Arendt y Beauvoir tienen derechos: no se citan extensamente. 19 vídeos verificados (sobre todo Titi CLB). Pendiente: cotejar con la antología oficial UMU (PDF no legible desde el contenedor).
- Portal con las 111 materias-curso; disponibles Matemáticas II, MACCSS II, Física, Química, Lengua II, Inglés II, Historia de España, Biología e Historia de la Filosofía; el resto «En preparación».

## Archivos en uso
- Contenido: `scripts/gen/<guía>/` (`mat2`, `mccss2`, `fis2`, `qui2`): `guia.py`, `tNN.py`, `pau.py`, `curriculo.py`, `paginas.py` (llama a `scripts/gen/paginas_comunes.py`), y opcionalmente `reels-data.js` y `sims-guia.js` (se copian a la carpeta publicada).
- Simuladores comunes en `comun/sims.js`; los propios de una guía se registran en `window.AE_SIMS` usando `window.AE_SIMS_H`.
- Plantilla: `scripts/gen/genera_guia.py`, `comun/*`.
- Portal: `index.html`, `scripts/gen/genera_portal.py` → `curriculo.json`, `scripts/build-busqueda.js` → `busqueda.json`.
- Verificación: `scripts/verifica_mat2.py` (59 comprobaciones SymPy, todas correctas), `scripts/cobertura.py` (30/30 saberes).

## Qué cambió
- Código base copiado de la guía «Control por computador» (reels, piel, barra, sugerencias), sin enlaces de donativos y con voz solo del navegador.
- Nuevas escenas de reel: `matmul`, `sarrus`, `gauss`; reels sueltos dentro de cada tema (`bootSueltos`).

## Qué falló y por qué
- Desde el contenedor no se puede abrir borm.es, um.es ni youtube.com (proxy). Los saberes de Matemáticas II están resumidos a partir del Real Decreto 243/2022 y hay que **cotejarlos con el Anexo del Decreto 251/2022 (BORM)**; los códigos A1…F3 son numeración propia.
- Las listas de materias por curso en `genera_portal.py` son orientativas: revisar con cada decreto al preparar cada guía.
- MACCSS II: saberes también resumidos del RD 243/2022 (cotejar con BORM). PAU extraordinaria 2025: 1.1, 2.1 y primitivas de 3.x ilegibles en el PDF de ebaumatematicas, no incluidas; de la ordinaria 3.2 solo el área.
- Ya hay exámenes PAU 2026 de Murcia; las guías publicadas usan 2025. Posible actualización cuando se terminen las materias pendientes.
- Mat II PAU 2025 extraordinaria, 2A b): expresión ambigua en el PDF, no incluida.
- Los vídeos se verificaron con oEmbed (25/25 existen); MathJax y fuentes no se pudieron ver en las capturas locales (CDN bloqueada), sí en la web publicada.
- El Worker de sugerencias no está desplegado: necesita `wrangler deploy` en Cloudflare con el secreto `GITHUB_TOKEN` (permiso de *issues* en este repo). Hasta entonces, «Enviar» falla y queda «Guardar solo aquí».

## Siguiente paso
Seguir la Fase 1 en este orden (el usuario pidió seguir hasta terminar todas, sin parar entre guías): Dibujo Técnico II, Empresa, Geografía, Historia del Arte, Latín II, Griego II, cada una como `scripts/gen/<clave>/`, añadida a `GUIAS` en `genera_portal.py`. Después 1º Bach → ESO 4º→1º → Primaria 6º→1º (instrumentales primero).
