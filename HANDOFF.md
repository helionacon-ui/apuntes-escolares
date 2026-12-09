# HANDOFF · Apuntes Escolares

## Objetivo
Web gratuita de guías de estudio (1º Primaria → 2º Bachillerato, LOMLOE Región de Murcia) en GitHub Pages.
Fase 0: portal + plantilla común + guía piloto de Matemáticas II (2º Bach) y enseñarla antes de seguir.

## Dónde me quedé (9 de diciembre de 2026)
- Fase 0 terminada y publicada en `main` y `gh-pages`. Pendiente de revisión del usuario antes de la Fase 1.
- Guía Matemáticas II: 12 temas con las 12 partes, 12 reels, 12 simuladores, PAU 2025 ordinaria y extraordinaria resueltas, chuleta, currículo, imprimible.
- Portal con las 111 materias-curso; solo Matemáticas II está «Disponible», el resto «En preparación».

## Archivos en uso
- Contenido: `scripts/gen/mat2/*.py` (un módulo por tema, `pau.py`, `curriculo.py`, `paginas.py`).
- Plantilla: `scripts/gen/genera_guia.py`, `comun/*`.
- Portal: `index.html`, `scripts/gen/genera_portal.py` → `curriculo.json`, `scripts/build-busqueda.js` → `busqueda.json`.
- Verificación: `scripts/verifica_mat2.py` (59 comprobaciones SymPy, todas correctas), `scripts/cobertura.py` (30/30 saberes).

## Qué cambió
- Código base copiado de la guía «Control por computador» (reels, piel, barra, sugerencias), sin enlaces de donativos y con voz solo del navegador.
- Nuevas escenas de reel: `matmul`, `sarrus`, `gauss`; reels sueltos dentro de cada tema (`bootSueltos`).

## Qué falló y por qué
- Desde el contenedor no se puede abrir borm.es, um.es ni youtube.com (proxy). Los saberes de Matemáticas II están resumidos a partir del Real Decreto 243/2022 y hay que **cotejarlos con el Anexo del Decreto 251/2022 (BORM)**; los códigos A1…F3 son numeración propia.
- Las listas de materias por curso en `genera_portal.py` son orientativas: revisar con cada decreto al preparar cada guía.
- PAU 2025 extraordinaria, 2A b): expresión ambigua en el PDF, no incluida.
- Los vídeos se verificaron con oEmbed (25/25 existen); MathJax y fuentes no se pudieron ver en las capturas locales (CDN bloqueada), sí en la web publicada.
- El Worker de sugerencias no está desplegado: necesita `wrangler deploy` en Cloudflare con el secreto `GITHUB_TOKEN` (permiso de *issues* en este repo). Hasta entonces, «Enviar» falla y queda «Guardar solo aquí».

## Siguiente paso
Fase 1 (tras el visto bueno): resto de materias de PAU de 2º Bach (Lengua II, Inglés II, Historia de España, Física, Química, Biología, MACCSS II, Dibujo Técnico II…), cada una como `scripts/gen/<clave>/`, añadida a `GUIAS` en `genera_portal.py`. Después 1º Bach → ESO 4º→1º → Primaria 6º→1º (instrumentales primero).
