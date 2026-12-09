// Comprueba los enlaces de la web.
//  · Internos: que cada href/src relativo de los .html apunte a un archivo que existe.
//  · Externos: que respondan (decretos, PAU, vídeos de YouTube). Las guías se leen de curriculo.json.
// Uso:  node scripts/check-links.js [--sin-red]
// Sale con código 1 si algo falla; el flujo semanal de GitHub Actions lo usa para avisar.
const fs = require('fs');
const path = require('path');

const root = path.resolve(__dirname, '..');
const sinRed = process.argv.includes('--sin-red');
const html = [];
(function anda(d) {
  for (const f of fs.readdirSync(d)) {
    if (/^(\.git|node_modules|worker|scripts)$/.test(f)) continue;
    const p = path.join(d, f);
    if (fs.statSync(p).isDirectory()) anda(p); else if (f.endsWith('.html')) html.push(p);
  }
})(root);

let fallos = 0;
const externos = new Set();
for (const p of html) {
  const t = fs.readFileSync(p, 'utf8');
  for (const m of t.matchAll(/(?:href|src)="([^"]+)"/g)) {
    let u = m[1];
    if (/^(mailto:|javascript:|data:|#)/.test(u) || u.includes("' +")) continue;
    if (/^https?:/.test(u)) { if (!/fonts\.g|cdn\.jsdelivr|i\.ytimg/.test(u)) externos.add(u); continue; }
    u = u.split('#')[0].split('?')[0]; if (!u) continue;
    const dest = path.resolve(path.dirname(p), u);
    const ok = fs.existsSync(dest) && (fs.statSync(dest).isFile() || fs.existsSync(path.join(dest, 'index.html')));
    if (!ok) { fallos++; console.log('FALLO interno  ' + path.relative(root, p) + ' → ' + m[1]); }
  }
  for (const m of t.matchAll(/data-v="([\w-]{11})"/g)) externos.add('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v=' + m[1]);
}
const cur = JSON.parse(fs.readFileSync(path.join(root, 'curriculo.json'), 'utf8'));
for (const E of cur.etapas) {
  externos.add(E.decreto_url);
  for (const C of E.cursos) for (const M of C.materias) if (M.url && !fs.existsSync(path.join(root, M.url, 'index.html'))) { fallos++; console.log('FALLO guía  ' + M.url); }
}
console.log(html.length + ' páginas revisadas; enlaces internos con fallo: ' + fallos);

(async () => {
  if (sinRed) process.exit(fallos ? 1 : 0);
  let malos = 0;
  for (const u of externos) {
    try {
      const r = await fetch(u, { redirect: 'follow', headers: { 'user-agent': 'Mozilla/5.0 (comprobador de enlaces)' } });
      if (!r.ok) { malos++; console.log('FALLO ' + r.status + '  ' + u); }
    } catch (e) { malos++; console.log('FALLO red  ' + u + '  (' + e.message + ')'); }
  }
  console.log(externos.size + ' enlaces externos comprobados, ' + malos + ' con fallo.');
  process.exit(fallos || malos ? 1 : 0);
})();
