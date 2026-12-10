from dib import *
from fq3e.dibujos import D as D3
from fq4e.dibujos import D as D4


def _t3():
    s = vaso(30, 50, 70, 90, .8, C2) + ''.join(C(46 + k * 10, 110 + (k % 2) * 8, 2.5, FG, FG) for k in range(5)) + T(65, 170, 'disolución', C2, 13, 'middle', True)
    s += vaso(140, 50, 70, 90, .8, C2) + ''.join(C(150 + k * 12, 132, 5, C4, C4, .7) for k in range(5)) + T(175, 170, 'heterogénea', C4, 13, 'middle', True)
    s += caja(250, 20, 250, 140, 'Separar', ['filtrar: agua y arena', 'evaporar: salinas de', 'San Pedro del Pinatar', 'decantar: agua y aceite'], C3, 12)
    return lienzo(520, 190, s, 'Mezclas y cómo separarlas')


def _t9():
    s = sol(40, 60, 20) + L(70, 60, 220, 60, AM, 2.4, flecha=True) + T(145, 50, 'en línea recta', AM, 12, 'middle', True)
    s += L(250, 140, 330, 60, AM, 2.4) + L(330, 60, 410, 140, AM, 2.4, flecha=True) + L(240, 140, 420, 140, FG, 3) + L(330, 60, 330, 140, MU, 1.2, '4 4')
    s += T(330, 170, 'reflexión: ángulo igual', FG, 12, 'middle', True)
    s += T(120, 120, '300 000 km/s', C4, 14, 'middle', True) + T(120, 142, '8 minutos del Sol a la Tierra', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'La luz')


def _t10():
    s = guitarra(60, 150, .8) + ondas_sonido(100, 90, 4, C3) + T(110, 180, 'la cuerda vibra', MU, 12, 'middle', True)
    s += onda(200, 60, 200, 14, 6, C3, 2) + T(300, 96, 'agudo: más frecuencia', C3, 12, 'middle', True)
    s += onda(200, 130, 200, 22, 2, C4, 2.4) + T(300, 172, 'grave y fuerte: más amplitud', C4, 12, 'middle', True)
    s += T(460, 80, '340 m/s', FG, 14, 'middle', True) + T(460, 102, 'en el aire', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'El sonido')


D = {
    1: D3[1],
    2: D3[2],
    3: ('Mezclas', _t3(), 'En una mezcla cada sustancia conserva sus propiedades y se puede separar.'),
    4: D4[1],
    5: D4[5],
    6: D4[8],
    7: D3[9],
    8: D4[12],
    9: ('La luz', _t9(), 'La luz viaja en línea recta y rebota con el mismo ángulo.'),
    10: ('El sonido', _t10(), 'El sonido es una vibración que necesita un medio para viajar.'),
    11: D3[10],
    12: D4[7],
}
