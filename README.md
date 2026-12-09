# Apuntes Escolares

Guías de estudio gratuitas de 1º de Primaria a 2º de Bachillerato, basadas en el currículo LOMLOE de la Región de Murcia.
Material personal, no oficial y sin ánimo de lucro. Sin cuentas, sin cookies y sin analítica.

Web: https://helionacon-ui.github.io/apuntes-escolares/

## Estructura

| Ruta | Qué es |
|---|---|
| `index.html` | Portal: etapa → curso → materia, «continuar», favoritas, filtros, buscador global y mapa «Del cole a la uni» |
| `curriculo.json` | Etapas × cursos × materias (color e icono fijos por materia) y saberes de cada guía publicada. Lo genera `scripts/gen/genera_portal.py` |
| `busqueda.json` | Índice del buscador global. Lo genera `node scripts/build-busqueda.js` |
| `comun/` | Código compartido: `guia.css` (tipografía por edad, colores por materia), `asig-nav.js` (barra superior, buscador «/»), `guia.js` (test, progreso, vídeos), `reels.js` (motor de reels en canvas con voz del navegador), `sims.js` (simuladores), `piel.*` (estilos Clásico, Minimalista, Cuaderno, Póster, Trimestres), `sugerencias.js` |
| `primaria/1…6/`, `eso/1…4/`, `bachillerato/1…2/<materia>/` | Guías |
| `scripts/gen/` | Generador en Python: cada guía es una carpeta (`mat2/`, `mccss2/`…) con `guia.py`, un módulo por tema (`t01.py`…), `curriculo.py`, `pau.py` y `paginas.py` |
| `worker/` | Cloudflare Worker que convierte cada sugerencia anónima en una *issue* (pendiente de desplegar) |

## Comandos (desde la raíz)

```sh
python3 scripts/gen/genera_guia.py mat2   # genera bachillerato/2/matematicas/
python3 scripts/gen/genera_portal.py      # curriculo.json
node scripts/build-busqueda.js            # busqueda.json
python3 scripts/cobertura.py mat2         # cada saber del currículo está en algún tema
python3 scripts/verifica_mat2.py          # comprueba con SymPy todos los resultados numéricos
python3 scripts/verifica_mccss2.py        # ídem para Matemáticas Aplicadas a las CC. SS. II
python3 scripts/verifica_fis2.py          # ídem para Física
python3 scripts/verifica_qui2.py          # ídem para Química
node scripts/check-links.js [--sin-red]   # enlaces internos y externos (también cada lunes en GitHub Actions)
```

## Publicación

Rama `main` (fuente) y rama `gh-pages` (lo que sirve GitHub Pages, copia de `main`).
