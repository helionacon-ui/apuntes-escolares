"""Comprueba que cada saber básico del currículo aparece en al menos un tema de la guía.
Uso: python3 scripts/cobertura.py mat2"""
import importlib, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen'))
mod = sys.argv[1] if len(sys.argv) > 1 else 'mat2'
G = importlib.import_module(f'{mod}.guia').G
cur = importlib.import_module(f'{mod}.curriculo')
mods = [importlib.import_module(f'{mod}.t{i:02d}') for i in range(1, G['n_temas'] + 1)]
temas = [m.T for m in mods]
falta = [c for c in cur.SABERES if not any(c in T['saberes'] for T in temas)]
raros = sorted({c for T in temas for c in T['saberes'] if c not in cur.SABERES})
for m, T in zip(mods, temas):
    assert len(T['ejemplos']) == 3 and len(m.figs()) == 2 and len(T['test']) >= 3 and T['reel'] and T['sim'], f'Tema {T["n"]} incompleto'
print(f'{G["nombre"]}: {len(cur.SABERES) - len(falta)}/{len(cur.SABERES)} saberes cubiertos.' + (f' Faltan: {falta}' if falta else ' ✓') + (f' Códigos desconocidos: {raros}' if raros else ''))
sys.exit(1 if falta or raros else 0)
