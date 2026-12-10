import math
from dib import *


def _t1():
    s = L(40, 150, 240, 150, FG, 2.4) + C(80, 150, 4, FG, FG) + C(200, 150, 4, FG, FG) + T(80, 172, 'A', FG, 14) + T(200, 172, 'B', FG, 14)
    for cx, sg in [(80, 1), (200, -1)]:
        for yy in (-1, 1):
            a0 = math.atan2(yy * 53, sg * 60)
            p1 = (cx + 80 * math.cos(a0 - .25), 150 + 80 * math.sin(a0 - .25))
            p2 = (cx + 80 * math.cos(a0 + .25), 150 + 80 * math.sin(a0 + .25))
            s += P(f'M{p1[0]:.1f} {p1[1]:.1f}A80 80 0 0 1 {p2[0]:.1f} {p2[1]:.1f}', C2, 1.8)
    s += C(140, 97, 4, C5, C5) + C(140, 203, 4, C5, C5)
    s += L(140, 30, 140, 212, AC, 2.6) + T(146, 50, 'mediatriz', AC, 13, 'start', True)
    s += caja(290, 30, 210, 150, 'Trazados', ['paralelas y perpendiculares', 'mediatriz de un segmento', 'bisectriz de un ángulo', 'Thales: dividir en partes'], C3, 12)
    return lienzo(520, 225, s, 'Mediatriz con compás')


def _t2():
    s = PG([(40, 170), (110, 170), (40, 110)], AC, AC, .15, 2.4) + PG([(40, 170), (180, 170), (40, 50)], C4, 'none', 1, 2.4)
    s += T(75, 190, 'a', AC, 13) + T(140, 190, '2a', C4, 13)
    s += caja(230, 30, 270, 150, 'Escalas', ['E = dibujo / realidad', '1:100 → 1 cm son 1 m', '2:1 → ampliación', 'semejantes: mismos ángulos'], C3, 12)
    return lienzo(520, 210, s, 'Semejanza')


def _t3():
    s = PG([(40, 170), (160, 170), (70, 60)], C2, C2, .15, 2.4) + T(100, 195, 'triángulo', C2, 12, 'middle', True)
    s += poligono(250, 115, 60, 5, C4) + T(250, 195, 'pentágono', C4, 12, 'middle', True)
    s += poligono(400, 115, 60, 6, C6) + C(400, 115, 60, MU, 'none', 1, 1.2, '4 4') + T(400, 195, 'hexágono: lado = radio', C6, 12, 'middle', True)
    return lienzo(520, 210, s, 'Polígonos')


def _t4():
    s = PG([(60, 150), (120, 150), (60, 80)], AC, AC, .2, 2.4) + L(150, 40, 150, 190, MU, 1.6, '6 4') + PG([(240, 150), (180, 150), (240, 80)], C4, C4, .2, 2.4)
    s += T(150, 205, 'simetría axial', MU, 12, 'middle', True)
    s += caja(290, 30, 210, 150, 'Transformaciones', ['traslación: mover', 'giro: centro + ángulo', 'simetría: espejo', 'homotecia: ampliar'], C3, 12)
    return lienzo(520, 215, s, 'Transformaciones')


def _t5():
    s = C(110, 110, 60, AC, 'none', 1, 2.4) + C(110, 110, 3, FG, FG) + L(110, 110, 110, 50, MU, 1.4, '4 4')
    s += L(20, 50, 220, 50, C4, 2.6) + C(110, 50, 5, C5, C5) + T(118, 42, 'T', C5, 14, 'start', True)
    s += T(110, 200, 'radio ⊥ tangente', MU, 12, 'middle', True)
    s += caja(270, 30, 230, 150, 'Tangencias', ['punto de tangencia T', 'enlace: unir líneas', 'sin esquinas', 'centros alineados con T'], C3, 12)
    return lienzo(520, 215, s, 'Tangente a una circunferencia')


def _t6():
    s = E(130, 105, 100, 60, C4, 'none', 1, 2.6) + C(50, 105, 4, C5, C5) + C(210, 105, 4, C5, C5) + T(50, 95, 'F', C5, 13) + T(210, 95, 'F′', C5, 13)
    s += L(50, 105, 110, 50, MU, 1.4) + L(110, 50, 210, 105, MU, 1.4) + C(110, 50, 4, FG, FG)
    s += T(130, 195, 'PF + PF′ = constante', C4, 13, 'middle', True)
    s += caja(270, 30, 230, 150, 'Curvas', ['óvalo y ovoide: arcos', 'elipse, parábola,', 'hipérbola', 'espiral, hélice'], C3, 12)
    return lienzo(520, 215, s, 'La elipse')


def _t7():
    s = L(20, 110, 260, 110, FG, 2.6) + T(24, 104, 'LT', FG, 12, 'start', True)
    s += C(140, 60, 5, AC, AC) + C(140, 160, 5, C4, C4) + L(140, 60, 140, 160, MU, 1.2, '4 4')
    s += T(150, 56, "A'' (alzado)", AC, 12, 'start', True) + T(150, 168, "A' (planta)", C4, 12, 'start', True)
    s += caja(290, 30, 210, 150, 'Diédrico', ['dos planos: vertical', 'y horizontal', 'cota: altura', 'alejamiento: distancia', 'línea de referencia'], C3, 12)
    return lienzo(520, 210, s, 'Sistema diédrico: el punto')


def _t8():
    s = L(20, 110, 260, 110, FG, 2.6) + L(60, 30, 140, 110, AC, 2.6) + L(140, 110, 210, 172, C4, 2.6)
    s += T(70, 26, "α''", AC, 13, 'start', True) + T(216, 186, "α'", C4, 13, 'start', True)
    s += caja(290, 30, 210, 150, 'El plano', ['trazas: corte con', 'los planos de proyección', 'pertenencia', 'intersección de planos'], C3, 12)
    return lienzo(520, 215, s, 'Trazas de un plano')


def _t9():
    o = (130, 130)
    s = ''
    for a, c, lab in [(90, FG, 'z'), (210, C4, 'x'), (330, C2, 'y')]:
        r = math.radians(a)
        s += L(o[0], o[1], o[0] + 90 * math.cos(r), o[1] - 90 * math.sin(r), c, 2.4, flecha=True)
        s += T(o[0] + 102 * math.cos(r), o[1] - 102 * math.sin(r) + 5, lab, c, 14, 'middle', True)
    s += T(130, 205, 'isométrica: ejes a 120°', MU, 12, 'middle', True)
    s += cubo(300, 80, 70, AC) + T(340, 205, 'caballera: frente real', AC, 12, 'middle', True)
    return lienzo(520, 215, s, 'Perspectivas')


def _t10():
    s = L(20, 70, 500, 70, C4, 2) + C(260, 70, 5, C5, C5) + T(266, 62, 'punto de fuga', C5, 12, 'start', True) + T(24, 62, 'línea del horizonte', C4, 12, 'start', True)
    s += L(180, 200, 260, 70, FG, 2.4) + L(340, 200, 260, 70, FG, 2.4)
    for k in range(5):
        y = 200 - k * 26
        t = (200 - y) / 130
        s += L(180 + 80 * t, y, 340 - 80 * t, y, AM, 3)
    return lienzo(520, 215, s, 'Perspectiva cónica')


def _t11():
    s = R(40, 80, 160, 70, FG, 'none', 1, 2, 2.4)
    s += L(40, 175, 200, 175, AC, 1.4) + L(40, 168, 40, 182, AC, 1.4) + L(200, 168, 200, 182, AC, 1.4) + T(120, 170, '80', AC, 13, 'middle', True)
    s += L(225, 80, 225, 150, AC, 1.4) + T(234, 120, '35', AC, 13, 'start', True)
    s += caja(280, 30, 220, 150, 'Normas UNE', ['vistas: alzado, planta,', 'perfil', 'cotas en mm', 'formatos A4, A3…', 'escala en el cajetín'], C3, 12)
    return lienzo(520, 210, s, 'Acotar')


def _t12():
    s = cadena(20, 30, ['boceto', 'croquis', 'plano', 'CAD|y 3D'], None, 100, 50, 26, 13)
    s += ordenador(60, 110, 140, 90, C2) + cubo(105, 130, 40, AC)
    s += caja(260, 110, 240, 90, 'Diseñar', ['necesidad → ideas → prototipo', 'impresión 3D y corte láser'], C3, 12)
    return lienzo(520, 215, s, 'Del boceto al CAD')


D = {1: ('Mediatriz', _t1(), 'Dos arcos iguales desde A y B marcan la mediatriz.'),
     2: ('Semejanza', _t2(), 'Figuras semejantes: misma forma, distinto tamaño.'),
     3: ('Polígonos', _t3(), 'En el hexágono regular, el lado mide lo mismo que el radio.'),
     4: ('Transformaciones', _t4(), 'La simetría refleja la figura como un espejo.'),
     5: ('Tangencias', _t5(), 'La tangente toca la circunferencia en un punto.'),
     6: ('Cónicas', _t6(), 'En la elipse, la suma de distancias a los focos no cambia.'),
     7: ('Diédrico', _t7(), 'Un punto se ve por sus dos proyecciones.'),
     8: ('El plano', _t8(), 'Un plano se dibuja por sus trazas.'),
     9: ('Perspectivas', _t9(), 'Tres ejes para mostrar tres caras a la vez.'),
     10: ('Cónica', _t10(), 'Las líneas paralelas se juntan en el punto de fuga.'),
     11: ('Normalización', _t11(), 'Las cotas dan las medidas reales.'),
     12: ('Diseño', _t12(), 'Del primer boceto al modelo por ordenador.')}
