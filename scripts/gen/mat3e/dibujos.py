from dib import *
from mat4e.dibujos import D as D4


def _t1():
    s = fraccion_barra(30, 40, 200, 34, 4, 3, AC) + T(250, 64, '3/4', AC, 18, 'start', True)
    s += recta(30, 130, 200, 0, 1, .25, marcas=[0, 1], puntos=[(.75, AC, '0,75')])
    s += caja(330, 30, 170, 130, 'Decimales', ['3/4 = 0,75 exacto', '1/3 = 0,333…', 'periódico'], C4, 13)
    return lienzo(520, 185, s, 'Fracciones y decimales')


def _t2():
    s = T(130, 50, '2⁵ = 2·2·2·2·2 = 32', AC, 16, 'middle', True)
    s += T(130, 90, 'aᵐ · aⁿ = aᵐ⁺ⁿ', C4, 15, 'middle', True) + T(130, 120, '√9 = 3 porque 3² = 9', C6, 15, 'middle', True)
    s += caja(270, 30, 230, 130, 'Notación científica', ['300 000 000 m/s', '= 3 · 10⁸ m/s', '0,0007 = 7 · 10⁻⁴'], C3, 13)
    return lienzo(520, 180, s, 'Potencias, raíces y notación científica')


def _t3():
    a, b = 70, 40
    s = R(30, 30, a, a, AC, AC, .25, 0) + R(30 + a, 30, b, a, C6, C6, .25, 0) + R(30, 30 + a, a, b, C6, C6, .25, 0) + R(30 + a, 30 + a, b, b, C4, C4, .25, 0)
    s += T(65, 70, 'a²', AC, 16, 'middle', True) + T(120, 70, 'ab', C6, 14, 'middle', True) + T(65, 125, 'ab', C6, 14, 'middle', True) + T(120, 125, 'b²', C4, 14, 'middle', True)
    s += T(85, 166, '(a + b)² = a² + 2ab + b²', FG, 13, 'middle', True)
    s += caja(220, 30, 280, 120, 'Identidades notables', ['(a + b)² = a² + 2ab + b²', '(a − b)² = a² − 2ab + b²', '(a + b)(a − b) = a² − b²'], C3, 13)
    return lienzo(520, 185, s, 'Cuadrado de una suma')


def _t6():
    s = ''
    for k in range(5):
        s += C(50 + k * 60, 60, 20, AC, AC, .2) + T(50 + k * 60, 66, str(3 + 4 * k), AC, 15, 'middle', True)
        if k:
            s += flecha(50 + (k - 1) * 60 + 22, 34, 50 + k * 60 - 22, 34, C6, 2, '+4', curva=-10, size=12)
    s += T(170, 110, 'aritmética: aₙ = 3 + 4(n − 1)', C6, 13, 'middle', True)
    for k in range(5):
        s += C(50 + k * 60, 150, 20, C4, C4, .2) + T(50 + k * 60, 156, str(2 ** (k + 1)), C4, 15, 'middle', True)
    s += T(170, 196, 'geométrica: cada término × 2', C4, 13, 'middle', True)
    s += caja(350, 60, 150, 90, 'La pista', ['¿se suma?', '¿se multiplica?'], C3, 13)
    return lienzo(520, 210, s, 'Progresiones')


def _t9():
    s = PG([(40, 170), (200, 170), (200, 50)], AC, AC, .1) + R(186, 156, 14, 14, FG, 'none', 1, 0, 1.4)
    s += T(120, 190, 'cateto b', C2, 13, 'middle', True) + T(212, 115, 'cateto a', C4, 13, 'start', True) + T(110, 100, 'hipotenusa c', AC, 13, 'end', True)
    s += T(390, 60, 'c² = a² + b²', AC, 20, 'middle', True) + T(390, 100, '3² + 4² = 9 + 16 = 25 = 5²', FG, 14, 'middle', True)
    s += T(390, 150, 'Tales: rectas paralelas', C3, 13, 'middle', True) + T(390, 170, 'cortan segmentos proporcionales', C3, 13, 'middle', True)
    return lienzo(520, 205, s, 'Teorema de Pitágoras')


def _t10():
    s = PG([(40, 80), (90, 40), (130, 90), (70, 120)], AC, AC, .2) + PG([(200, 80), (250, 40), (290, 90), (230, 120)], AC, AC, .4)
    s += flecha(120, 60, 210, 60, C4, 2.4, 'traslación')
    s += cubo(350, 80, 60, C2) + cilindro(470, 70, 28, 70, C6) + T(380, 180, 'prisma', C2, 12, 'middle', True) + T(470, 180, 'cilindro', C6, 12, 'middle', True) + T(425, 24, 'V = área base × altura', FG, 12, 'middle', True)
    s += T(150, 170, 'giros y simetrías también conservan la forma', MU, 12, 'middle', True)
    return lienzo(520, 195, s, 'Movimientos y cuerpos')


D = {
    1: ('Racionales', _t1(), 'Toda fracción es un punto de la recta y un decimal exacto o periódico.'),
    2: ('Potencias', _t2(), 'La notación científica escribe números enormes o diminutos con potencias de 10.'),
    3: ('Identidades notables', _t3(), 'El cuadrado de lado a + b se parte en cuatro trozos.'),
    4: D4[4],
    5: D4[5],
    6: ('Sucesiones', _t6(), 'Aritmética: se suma siempre lo mismo; geométrica: se multiplica.'),
    7: D4[7],
    8: D4[8],
    9: ('Pitágoras', _t9(), 'En un triángulo rectángulo, el cuadrado de la hipotenusa es la suma de los cuadrados de los catetos.'),
    10: ('Movimientos y volúmenes', _t10(), 'Trasladar, girar o reflejar no cambia la forma ni el tamaño.'),
    11: D4[11],
    12: D4[12],
}
