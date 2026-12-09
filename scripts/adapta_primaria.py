"""Copia una guía de Primaria a otro curso del mismo ciclo: python3 ../adapta_primaria.py ORIGEN DESTINO 6 5 (ejecutar desde scripts/gen)."""
import sys, glob, shutil, re
src, dst, a, b = sys.argv[1:5]   # e.g. mat6p mat5p 6 5
shutil.rmtree(dst, ignore_errors=True); shutil.copytree(src, dst, ignore=shutil.ignore_patterns('__pycache__'))
for f in glob.glob(dst + '/*.py') + glob.glob(dst + '/*.js'):
    s = open(f).read(); o = s
    s = s.replace(f"clave='primaria{a}-", f"clave='primaria{b}-").replace(f"curso='{a}º Primaria'", f"curso='{b}º Primaria'").replace(f"dir='primaria/{a}/", f"dir='primaria/{b}/")
    s = s.replace(f"{a}.º de Primaria", f"{b}.º de Primaria").replace(f"{a}.º Primaria", f"{b}.º Primaria")
    s = re.sub(r"(['\"])([a-z]+)%sp-t(\d+)" % a, lambda m: m.group(1) + m.group(2) + b + 'p-t' + m.group(3), s)
    if s != o: open(f, 'w').write(s)
print('ok', dst)
