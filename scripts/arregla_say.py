"""Pone en el «say» de cada reel el número de tema correcto (Tema uno… Tema doce). Uso: python3 scripts/arregla_say.py PKG…"""
import sys, re
W = ['cero', 'uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once', 'doce']
for pkg in sys.argv[1:]:
    p = pkg + '/reels-data.js'; s = open(p).read(); o = s
    def fix(m):
        b = m.group(0); n = int(re.match(r"R\('[^']+', (\d+),", b).group(1))
        return re.sub(r"say: 'Tema (%s)\." % '|'.join(W[1:]), "say: 'Tema %s." % W[n], b, count=1)
    s = re.sub(r"R\('[^']+', \d+,.*?(?=\nR\(|\n\];)", fix, s, flags=re.S)
    if s != o: open(p, 'w').write(s); print('arreglado', pkg)
