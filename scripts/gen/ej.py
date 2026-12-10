"""Ejercicios autocorregidos de Apuntes Escolares.

Cada guía puede tener <paquete>/ejercicios.py con  E = {n_tema: [ejercicio, ...]}.
Los ejercicios se escriben con estas funciones (p = pistas, s = solución paso a paso):

    num(e, r, p, s, tol=0, u='', lab=None)  respuesta numérica (r: número o lista de números;
                                             se aceptan coma decimal y fracciones a/b)
    txt(e, r, p, s)                          respuesta corta escrita (r: texto o lista de variantes;
                                             no distingue mayúsculas ni tildes)
    opc(e, o, r, p, s)                       elegir una opción (o: opciones, r: índice de la buena)
    vf(e, items, p, s)                       verdadero o falso (items: [(frase, True/False), ...])
    orden(e, items, p, s)                    ordenar (items en el orden correcto; se barajan)
    huecos(e, p, s, sel=False, extra=())     rellenar huecos: «El [[agua|el agua]] hierve…»;
                                             sel=True muestra desplegables (Primaria)
    rel(e, pares, p, s)                      relacionar cada elemento con su pareja

e, pistas y pasos admiten HTML y fórmulas \\( \\). La página funciona sin JavaScript
(pistas y solución plegadas) y comun/ejercicios.js añade la corrección automática.
"""
import html, json, random, re

__all__ = ['num', 'txt', 'opc', 'vf', 'orden', 'huecos', 'rel', 'html_ejercicios', 'texto_ej']


def _l(x):
    if x is None:
        return []
    return list(x) if isinstance(x, (list, tuple)) else [x]


def _base(t, e, p, s, **kw):
    d = dict(t=t, e=e, p=_l(p), s=_l(s))
    d.update({k: v for k, v in kw.items() if v is not None})
    return d


def num(e, r, p=None, s=None, tol=0, u='', lab=None, tt=None):
    return _base('num', e, p, s, r=[float(x) for x in _l(r)], tol=tol, u=u, lab=_l(lab) or None, tt=tt)


def txt(e, r, p=None, s=None, tt=None):
    return _base('txt', e, p, s, r=_l(r), tt=tt)


def opc(e, o, r=0, p=None, s=None, tt=None):
    return _base('opc', e, p, s, o=list(o), r=r, tt=tt)


def vf(e, items, p=None, s=None, tt=None):
    return _base('vf', e, p, s, items=[(a, bool(b)) for a, b in items], tt=tt)


def orden(e, items, p=None, s=None, tt=None):
    return _base('orden', e, p, s, items=list(items), tt=tt)


def huecos(e, p=None, s=None, sel=False, extra=(), tt=None):
    return _base('huecos', e, p, s, sel=bool(sel), extra=list(extra), tt=tt)


def rel(e, pares, p=None, s=None, tt=None):
    return _base('rel', e, p, s, pares=[tuple(x) for x in pares], tt=tt)


def esc(s):
    return html.escape(str(s), quote=True)


def _plano(h):
    h = re.sub(r'<svg.*?</svg>', ' ', str(h), flags=re.S)
    h = re.sub(r'<[^>]+>', ' ', h)
    h = re.sub(r'\[\[([^\]|]*)[^\]]*\]\]', r'___', h)
    h = re.sub(r'\\[\(\)\[\]]', ' ', h)
    return re.sub(r'\s+', ' ', html.unescape(h)).strip()


def texto_ej(x):
    """Texto plano del enunciado (para el buscador)."""
    return _plano(x['e'])


def _fmt(v):
    return ('%g' % v).replace('.', ',')


TIPO = {'num': 'Escribe el número', 'txt': 'Escribe la respuesta', 'opc': 'Elige una opción', 'vf': 'Verdadero o falso',
        'orden': 'Ordena', 'huecos': 'Completa los huecos', 'rel': 'Relaciona'}


def _controles(x, rnd):
    t = x['t']
    if t == 'num':
        labs = x.get('lab') or [''] * len(x['r'])
        return ''.join(f'<label class="ej-campo">{(labs[i] + " = ") if labs[i] else ""}<input type="text" inputmode="decimal" autocomplete="off" spellcheck="false" aria-label="{esc(labs[i] or "Respuesta")}" size="8">'
                       f'{(" <span class=ej-u>" + x["u"] + "</span>") if x.get("u") else ""}</label>' for i in range(len(x['r'])))
    if t == 'txt':
        return '<label class="ej-campo"><input type="text" autocomplete="off" aria-label="Respuesta" size="22"></label>'
    if t == 'opc':
        return '<div class="ej-ops">' + ''.join(f'<button type="button" class="ej-op" data-i="{i}">{o}</button>' for i, o in enumerate(x['o'])) + '</div>'
    if t == 'vf':
        return '<ul class="ej-vf">' + ''.join(f'<li data-i="{i}"><span class="ej-fr">{a}</span><span class="ej-vfb"><button type="button" data-v="1">V</button><button type="button" data-v="0">F</button></span></li>'
                                              for i, (a, b) in enumerate(x['items'])) + '</ul>'
    if t == 'orden':
        idx = list(range(len(x['items'])))
        while len(idx) > 1 and idx == sorted(idx):
            rnd.shuffle(idx)
        return '<ol class="ej-ord">' + ''.join(f'<li data-i="{i}"><span class="ej-fr">{x["items"][i]}</span><span class="ej-mv"><button type="button" data-d="-1" aria-label="Subir">▲</button><button type="button" data-d="1" aria-label="Bajar">▼</button></span></li>' for i in idx) + '</ol>'
    if t == 'rel':
        der = list(dict.fromkeys(_plano(b) for a, b in x['pares']))
        rnd.shuffle(der)
        opts = '<option value="">— elige —</option>' + ''.join(f'<option>{esc(_plano(b))}</option>' for b in der)
        return '<ul class="ej-rel">' + ''.join(f'<li data-i="{i}"><span class="ej-fr">{a}</span><select aria-label="Pareja de {esc(_plano(a))}">{opts}</select></li>' for i, (a, b) in enumerate(x['pares'])) + '</ul>'
    return ''


def _huecos_html(x, rnd):
    resp = re.findall(r'\[\[(.*?)\]\]', x['e'])
    banco = sorted({r.split('|')[0] for r in resp} | set(x.get('extra') or []), key=lambda s: s.lower())
    rnd.shuffle(banco)
    k = [0]

    def rep(m):
        k[0] += 1
        if x.get('sel'):
            return '<select class="ej-h" aria-label="Hueco ' + str(k[0]) + '"><option value="">…</option>' + ''.join(f'<option>{esc(b)}</option>' for b in banco) + '</select>'
        w = max(4, min(18, max(len(a) for a in m.group(1).split('|')) + 1))
        return f'<input type="text" class="ej-h" autocomplete="off" spellcheck="false" size="{w}" aria-label="Hueco {k[0]}">'
    return re.sub(r'\[\[(.*?)\]\]', rep, x['e'])


def _clave(x):
    t = x['t']
    if t == 'num':
        return {'r': x['r'], 'tol': x.get('tol') or 0}
    if t == 'txt':
        return {'r': x['r']}
    if t == 'opc':
        return {'r': x['r']}
    if t == 'vf':
        return {'r': [1 if b else 0 for a, b in x['items']]}
    if t == 'orden':
        return {'n': len(x['items'])}
    if t == 'huecos':
        return {'r': [a.split('|') for a in re.findall(r'\[\[(.*?)\]\]', x['e'])]}
    if t == 'rel':
        return {'r': [_plano(b) for a, b in x['pares']]}
    return {}


def _respuesta(x):
    """Respuesta correcta en texto, para la solución sin JavaScript."""
    t = x['t']
    if t == 'num':
        labs = x.get('lab') or [''] * len(x['r'])
        return ', '.join((f'{labs[i]} = ' if labs[i] else '') + _fmt(v) + (' ' + x['u'] if x.get('u') else '') for i, v in enumerate(x['r']))
    if t == 'txt':
        return x['r'][0]
    if t == 'opc':
        return x['o'][x['r']]
    if t == 'vf':
        return ' · '.join(('V' if b else 'F') for a, b in x['items'])
    if t == 'orden':
        return ' → '.join(x['items'])
    if t == 'huecos':
        return ', '.join(a.split('|')[0] for a in re.findall(r'\[\[(.*?)\]\]', x['e']))
    if t == 'rel':
        return '; '.join(f'{a} → {b}' for a, b in x['pares'])
    return ''


def html_ejercicios(lista, n):
    """HTML de la sección «Ejercicios» de un tema."""
    if not lista:
        return ''
    P = ['<h2 id="ejer">Ejercicios autocorregidos</h2>',
         '<p class="muted ej-intro">Escribe o elige tu respuesta y pulsa <b>Comprobar</b>. Si te atascas, pide una <b>pista</b>; '
         'la <b>solución paso a paso</b> está al final de cada ejercicio. Tus aciertos se guardan solo en este navegador.</p>',
         f'<div class="ejs" data-tema="{n}"><p class="ej-marcador" aria-live="polite"></p>']
    for i, x in enumerate(lista):
        rnd = random.Random(f'{n}-{i}-{x["e"]}')
        cuerpo = _huecos_html(x, rnd) if x['t'] == 'huecos' else x['e']
        ctrl = '' if x['t'] == 'huecos' else _controles(x, rnd)
        P.append(f'<div class="ej" id="ex{n}-{i + 1}" data-t="{x["t"]}" data-k="{esc(json.dumps(_clave(x), ensure_ascii=False))}">'
                 f'<p class="ej-n"><span class="ej-num">{i + 1}</span><span class="ej-tipo">{TIPO[x["t"]]}</span><span class="ej-est" aria-hidden="true"></span></p>'
                 f'<div class="ej-e">{cuerpo}</div>{ctrl}'
                 '<div class="ej-bt"><button type="button" class="btn pri ej-ok">Comprobar</button>'
                 + (f'<button type="button" class="btn ej-pista">💡 Pista <small>(0/{len(x["p"])})</small></button>' if x['p'] else '')
                 + '<button type="button" class="btn ej-otra" hidden>↺ Otra vez</button></div><p class="ej-fb" aria-live="polite"></p>')
        if x['p']:
            P.append('<details class="ej-pd"><summary>💡 Pistas</summary><ol class="ej-ps">' + ''.join(f'<li>{h}</li>' for h in x['p']) + '</ol></details>')
        pasos = ''.join(f'<li>{h}</li>' for h in x['s'])
        P.append(f'<details class="ej-sol"><summary>✓ Ver la solución paso a paso</summary><div class="inner"><ol class="ej-pasos">{pasos}</ol>'
                 f'<p class="sol-ok"><b>Respuesta:</b> {_respuesta(x)}</p></div></details></div>')
    P.append('</div>')
    return '\n'.join(P)
