"""Renumera los temas de una guía copiada: python3 scripts/renumera_temas.py PKG "1:2,2:3,4:6" (ejecutar desde scripts/gen).
Los temas que no aparecen se borran (fichero y reel). Cambia n=, el id del reel (-tK- → -tN-), el número y el «TEMA K» del reel."""
import sys, os, re
pkg, m = sys.argv[1], dict(tuple(map(int, x.split(':'))) for x in sys.argv[2].split(','))
for k in range(1, 13):
    f = '%s/t%02d.py' % (pkg, k)
    if os.path.exists(f) and k not in m: os.remove(f)
tmp = {}
for k, n in m.items():
    s = open('%s/t%02d.py' % (pkg, k)).read()
    s = re.sub(r"\bn=%d," % k, "n=%d," % n, s, count=1)
    s = re.sub(r"reel='([a-z0-9]+)-t%d-" % k, lambda x: "reel='%s-t%d-" % (x.group(1), n), s)
    tmp[n] = s
    os.remove('%s/t%02d.py' % (pkg, k))
for n, s in tmp.items(): open('%s/t%02d.py' % (pkg, n), 'w').write(s)
r = open(pkg + '/reels-data.js').read()
i = r.index('\nR('); j = r.rindex('\n];')
head, body, tail = r[:i + 1], r[i + 1:j], r[j:]
blocks = re.split(r'\n(?=R\()', body)
out = []
for b in blocks:
    k = int(re.match(r"R\('[^']+', (\d+),", b).group(1))
    if k not in m: continue
    n = m[k]
    b = re.sub(r"^R\('([a-z0-9]+)-t%d-" % k, lambda x: "R('%s-t%d-" % (x.group(1), n), b)
    b = re.sub(r"^(R\('[^']+', )%d," % k, lambda x: x.group(1) + str(n) + ',', b)
    b = b.replace("kick: 'TEMA %d'" % k, "kick: 'TEMA %d'" % n)
    out.append((n, b.rstrip().rstrip(',')))
out.sort()
open(pkg + '/reels-data.js', 'w').write(head + ',\n'.join(b for _, b in out) + tail)
print('ok', sorted(m.values()))
