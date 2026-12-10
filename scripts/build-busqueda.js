// Genera busqueda.json (buscador global del portal) a partir de curriculo.json
// y del indice-busqueda.json de cada guía publicada.
// Uso, desde la raíz del repositorio:  node scripts/build-busqueda.js
const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const cur = JSON.parse(fs.readFileSync(path.join(root, 'curriculo.json'), 'utf8'));
const salida = [];

for (const E of cur.etapas) {
  for (const C of E.cursos) {
    for (const M of C.materias) {
      if (M.estado !== 'lista' || !M.url) {
        salida.push({ t: M.nombre + ' · ' + C.nombre, s: 'Guía en preparación', f: 'index.html#' + C.id, k: E.nombre });
        continue;
      }
      salida.push({ t: M.nombre + ' · ' + C.nombre, s: 'Portada de la guía', f: M.url + 'index.html', k: E.nombre + ' ' + M.icono });
      const ruta = path.join(root, M.url, 'indice-busqueda.json');
      if (!fs.existsSync(ruta)) continue;
      for (const e of JSON.parse(fs.readFileSync(ruta, 'utf8'))) {
        salida.push({ t: e.t, s: M.nombre + ' (' + C.nombre + ') · ' + (e.s || ''), f: M.url + e.f, k: e.k ? e.k.slice(0, 320) : undefined, x: e.x ? e.x.slice(0, 180) : undefined });
      }
    }
  }
}
fs.writeFileSync(path.join(root, 'busqueda.json'), JSON.stringify(salida));
console.log('busqueda.json: ' + salida.length + ' entradas');
