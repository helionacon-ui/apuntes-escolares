"""Ayudante: escribe un tema completo (figs + T) a partir de datos sencillos."""


def q(s):
    return repr(s)


def opts(ok, okw, *bad):
    return [(ok, True, okw)] + [(b, False, w) for b, w in bad]


def tema(path, figs_code, n, id_, titulo, bloque, saberes, objetivo, flash, cero, fondo, reel, sim, ejemplos, test, trucos, errores, mas, imports='from svgs import *\nfrom ._fig import tabla, flujo\n'):
    out = imports + '\n\n' + figs_code.strip('\n') + '\n\n\n'
    out += 'T = dict(\n'
    out += f'    n={n}, id={q(id_)}, titulo={q(titulo)}, bloque={q(bloque)}, saberes={saberes!r},\n'
    out += f'    objetivo={q(objetivo)},\n'
    out += '    flash=[\n' + ''.join(f'        {q(x)},\n' for x in flash) + '    ],\n'
    out += '    cero=[\n' + ''.join(f'        {q(x)},\n' for x in cero) + '    ],\n'
    out += '    fondo=[\n' + ''.join(f'        ({q(a)}, {q(b)}),\n' for a, b in fondo) + '    ],\n'
    out += f'    reel={q(reel)}, sim={sim!r},\n'
    out += '    ejemplos=[\n' + ''.join(f'        dict(t={q(t)}, enun={q(e)},\n             sol={q(s)}),\n' for t, e, s in ejemplos) + '    ],\n'
    out += '    test=[\n'
    for qq, ops in test:
        out += f'        dict(q={q(qq)}, o=[\n' + ',\n'.join(f'            ({q(a)}, {b}, {q(c)})' for a, b, c in ops) + ']),\n'
    out += '    ],\n'
    out += f'    trucos={trucos!r},\n    errores={errores!r},\n    videos=[],\n    mas={q(mas)},\n)\n'
    open(path, 'w').write(out)


def sol(paso, res):
    return f'<p>{paso}</p><p class="sol-ok">{res}</p>'
