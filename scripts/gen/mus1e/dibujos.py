from dib import *
from mus4e.dibujos import D as D4


def _t2():
    s = pentagrama(30, 40, 460, 12)
    s += P('M50 94q-14 -30 4 -54q12 -10 4 20q-8 30 -2 60q4 10 -6 10', AC, 2.6) + T(52, 150, 'clave de sol', AC, 11, 'middle', True)
    notas = ['do', 're', 'mi', 'fa', 'sol', 'la', 'si', 'do']
    for k, n in enumerate(notas):
        y = 100 - k * 6
        x = 110 + k * 46
        s += E(x, y, 8, 6, C4, C4, .9, 1, -20)
        if k == 0:
            s += L(x - 14, 100, x + 14, 100, FG, 1.6)
        s += T(x, 150, n, C4, 13, 'middle', True)
    s += T(330, 180, 'cuanto más arriba, más agudo', MU, 12, 'middle', True)
    return lienzo(520, 195, s, 'Notas en el pentagrama')


def _t7():
    s = caja(20, 20, 230, 120, 'Edad Media', ['canto gregoriano', '(una voz, sin', 'instrumentos)', 'trovadores'], C3, 12)
    s += caja(270, 20, 230, 120, 'Renacimiento', ['polifonía: varias', 'voces a la vez', 'Tomás Luis de Victoria'], C4, 12)
    s += L(80, 170, 200, 170, C3, 3) + L(320, 162, 460, 162, C4, 3) + L(320, 172, 460, 172, C6, 3) + L(320, 182, 460, 182, AC, 3)
    return lienzo(520, 195, s, 'Monodia y polifonía')


def _t8():
    s = caja(20, 20, 230, 120, 'Barroco', ['1600-1750', 'contrastes y adornos', 'bajo continuo', 'Bach, Vivaldi'], C4, 12)
    s += onda(280, 70, 220, 14, 8, C3, 2) + L(280, 120, 500, 120, FG, 4) + T(390, 104, 'melodía adornada', C3, 12, 'middle', True) + T(390, 146, 'bajo continuo', FG, 12, 'middle', True)
    s += T(260, 180, 'Las cuatro estaciones (Vivaldi)', MU, 13, 'middle', True)
    return lienzo(520, 195, s, 'El Barroco')


def _t9():
    s = ''
    filas = [('cuerda', C6, 8), ('viento madera', AM, 5), ('viento metal', C4, 4), ('percusión', C3, 2)]
    for k, (t, c, n) in enumerate(filas):
        r = 60 + k * 30
        s += P(f'M{140 - r} 170A{r} {r * .6} 0 0 1 {140 + r} 170', c, 10, op=.25)
    s += T(140, 186, 'director', FG, 12, 'middle', True) + C(140, 168, 6, FG, FG)
    s += lineas(140, 26, ['percusión · metal · madera · cuerda'], MU, 11)
    s += caja(320, 30, 180, 130, 'Clasicismo', ['1750-1820', 'equilibrio, claridad', 'Haydn, Mozart,', 'Beethoven'], C3, 12)
    return lienzo(520, 200, s, 'La orquesta clásica')


def _t10():
    s = L(20, 90, 500, 90, FG, 3)
    for x, f, t, c in ((70, 's. XIX', 'Romanticismo', C5), (200, 's. XIX', 'Nacionalismos', C4), (330, 's. XX', 'Impresionismo', C2), (450, 's. XX', 'Vanguardias', C3)):
        s += C(x, 90, 7, c, c) + T(x, 70, f, c, 13, 'middle', True) + T(x, 116, t, MU, 12, 'middle', True)
    s += T(260, 160, 'emoción, folclore nacional, colores sonoros y experimentación', FG, 12, 'middle', True)
    return lienzo(520, 180, s, 'Del Romanticismo al siglo XX')


D = {
    1: D4[5],
    2: ('Notas', _t2(), 'La escala de do sube por líneas y espacios.'),
    3: D4[1],
    4: D4[2],
    5: D4[4],
    6: D4[3],
    7: ('Edad Media y Renacimiento', _t7(), 'De una sola voz a varias voces entrelazadas.'),
    8: ('Barroco', _t8(), 'Una melodía adornada sobre un bajo continuo.'),
    9: ('Clasicismo', _t9(), 'La orquesta se ordena en familias alrededor del director.'),
    10: ('Siglos XIX y XX', _t10(), 'Cada corriente busca algo nuevo.'),
    11: D4[10],
    12: D4[6],
}
