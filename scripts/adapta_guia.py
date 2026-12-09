"""Copia una guía de ESO a otro curso: python3 scripts/adapta_guia.py ORIGEN DESTINO 4 3 materia (ejecutar desde scripts/gen)."""
import sys, glob, os, shutil, re
src, dst, n4, n3, mat = sys.argv[1:6]   # e.g. ing4e ing3e 4 3 ingles
shutil.rmtree(dst, ignore_errors=True); shutil.copytree(src, dst, ignore=shutil.ignore_patterns('__pycache__'))
for f in glob.glob(dst + '/*.py') + glob.glob(dst + '/*.js'):
    s = open(f).read(); o = s
    s = s.replace(f"clave='eso{n4}-", f"clave='eso{n3}-").replace(f"curso='{n4}º ESO'", f"curso='{n3}º ESO'").replace(f"dir='eso/{n4}/", f"dir='eso/{n3}/")
    s = s.replace(f"({n4}.º ESO)", f"({n3}.º ESO)").replace(f"{n4}.º de ESO", f"{n3}.º de ESO").replace(f"{n4}.º ESO", f"{n3}.º ESO")
    s = re.sub(r"(['\"])([a-z]+)%s-t(\d+)" % n4, lambda m: m.group(1) + m.group(2) + n3 + '-t' + m.group(3), s)
    if s != o: open(f, 'w').write(s)
print('ok', dst)
