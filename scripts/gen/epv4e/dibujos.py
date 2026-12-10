from dib import *

RO, AMA, AZ = '#e11d48', '#eab308', '#2563eb'


def _t1():
    s = R(20, 20, 210, 160, FG, 'none', 1, 2, 2)
    s += ''.join(L(20 + 70 * k, 20, 20 + 70 * k, 180, LN, 1.2, '4 4') for k in (1, 2)) + ''.join(L(20, 20 + 53.3 * k, 230, 20 + 53.3 * k, LN, 1.2, '4 4') for k in (1, 2))
    s += C(90, 73, 14, C4, C4, .6) + montana(20, 180, 210, 60, C6, False)
    s += T(125, 200, 'regla de los tercios', MU, 12, 'middle', True)
    s += caja(270, 20, 230, 160, 'Elementos', ['punto · línea · plano', 'textura · color', 'equilibrio, ritmo,', 'contraste'], C3, 13)
    return lienzo(520, 210, s, 'Composición')


def _t2():
    s = C(80, 70, 40, RO, RO, .35, 0) + C(120, 70, 40, '#16a34a', '#16a34a', .35, 0) + C(100, 105, 40, AZ, AZ, .35, 0) + T(100, 170, 'luz (RGB): suma', FG, 13, 'middle', True)
    s += C(260, 70, 40, '#06b6d4', '#06b6d4', .45, 0) + C(300, 70, 40, '#d946ef', '#d946ef', .45, 0) + C(280, 105, 40, AMA, AMA, .45, 0) + T(280, 170, 'pigmento (CMY): resta', FG, 13, 'middle', True)
    s += caja(360, 30, 140, 110, 'Sensaciones', ['cálidos: cerca', 'fríos: lejos', 'complement.:', 'contraste'], C4, 12)
    return lienzo(520, 190, s, 'Mezcla aditiva y sustractiva')


def _t3():
    s = lapiz(30, 80, 90, -20, AM) + T(80, 120, 'grafito', MU, 12, 'middle', True)
    s += ''.join(L(150 + k * 6, 50, 150 + k * 6, 100, FG, 1, None) for k in range(8)) + ''.join(L(150, 50 + k * 6, 196, 50 + k * 6, FG, 1) for k in range(9)) + T(175, 120, 'trama', MU, 12, 'middle', True)
    s += C(270, 75, 30, AZ, AZ, .25, 0) + C(290, 80, 22, AZ, AZ, .35, 0) + T(280, 120, 'acuarela', MU, 12, 'middle', True)
    s += R(340, 50, 60, 50, C4, C4, .8, 2, 0) + T(370, 120, 'témpera', MU, 12, 'middle', True)
    s += T(260, 170, 'secas: lápiz, cera · húmedas: acuarela, témpera, tinta', FG, 13, 'middle', True)
    return lienzo(520, 190, s, 'Técnicas secas y húmedas')


def _t4():
    s = R(30, 50, 110, 90, MU, GR, .3, 4) + P('M60 70l50 0l-25 40z', FG, 2.4) + T(85, 160, 'matriz', MU, 12, 'middle', True)
    s += flecha(150, 95, 205, 95, C4, 2.4) + T(178, 80, 'tinta', C4, 12, 'middle', True)
    for k in range(3):
        s += R(220 + k * 95, 50, 80, 90, MU, 'var(--surface,#fff)', 1, 2, 1.4) + PG([(240 + k * 95, 70), (290 + k * 95, 70), (265 + k * 95, 110)], C4, C4, .8)
    s += T(355, 160, 'muchas copias iguales', FG, 13, 'middle', True)
    return lienzo(520, 180, s, 'Estampación')


def _t5():
    s = esfera(100, 100, 60, MU) + sol(30, 30, 12) + T(80, 186, 'sombra propia', MU, 12, 'middle', True)
    s += E(150, 160, 50, 10, FG, FG, .2, 0) + T(160, 186, 'sombra arrojada', MU, 12, 'start', True)
    s += caja(270, 30, 230, 130, 'Escultura', ['modelar (añadir)', 'tallar (quitar)', 'construir (unir)', 'se ve desde todos lados'], C4, 12)
    return lienzo(520, 200, s, 'Volumen')


def _t6():
    s = ''
    y = 20
    for k in range(8):
        s += L(30, y + k * 22, 60, y + k * 22, LN, 1)
    s += C(110, 31, 11, AC, AC, .2) + L(110, 42, 110, 108, AC, 3) + L(110, 108, 96, 196, AC, 3) + L(110, 108, 124, 196, AC, 3) + L(110, 56, 86, 104, AC, 3) + L(110, 56, 134, 104, AC, 3)
    s += T(40, 200, '8 cabezas', MU, 12, 'middle', True)
    s += caja(200, 30, 300, 130, 'Proporción', ['la cabeza es la unidad', 'cintura ≈ 3 cabezas', 'manos a mitad del muslo', 'primero la estructura, luego el detalle'], C3, 12)
    return lienzo(520, 210, s, 'Proporciones de la figura humana')


def _t7():
    s = L(20, 80, 500, 80, MU, 1.6, '6 4') + T(500, 72, 'línea de horizonte', MU, 11, 'end', True) + C(260, 80, 5, C4, C4) + T(260, 66, 'punto de fuga', C4, 12, 'middle', True)
    s += P('M120 190L260 80L400 190', FG, 2.4)
    for k in range(5):
        t = k / 5
        yy = 190 - 110 * (1 - (1 - t) ** 1.6) * .9
        hw = (yy - 80) / 110 * 140
        s += L(260 - hw, yy, 260 + hw, yy, 'var(--c4,#8a5a2b)', 3)
    return lienzo(520, 200, s, 'Perspectiva cónica')


def _t8():
    s = R(30, 30, 140, 100, FG, 'none', 1, 4, 2) + persona(100, 50, AC, .8) + T(100, 150, 'normal', MU, 12, 'middle', True)
    s += R(190, 30, 140, 100, FG, 'none', 1, 4, 2) + persona(260, 40, AC, 1.1) + T(260, 150, 'contrapicado: poder', MU, 12, 'middle', True)
    s += R(350, 30, 140, 100, FG, 'none', 1, 4, 2) + persona(420, 70, AC, .5) + T(420, 150, 'picado: pequeñez', MU, 12, 'middle', True)
    s += T(260, 186, 'fotografiar es elegir: qué, desde dónde y con qué luz', FG, 13, 'middle', True)
    return lienzo(520, 200, s, 'Ángulos de cámara')


def _t9():
    s = ''.join(R(30 + i * 14, 40 + j * 14, 14, 14, FG, [C2, C3, C4, AC][(i + j) % 4], .5, 0, .6) for i in range(8) for j in range(8))
    s += T(86, 180, 'mapa de bits: píxeles', MU, 12, 'middle', True)
    s += C(260, 100, 50, C4, 'none', 1, 4) + P('M230 100l20 20 40 -40', C4, 5) + T(260, 180, 'vectorial: formas', MU, 12, 'middle', True)
    s += caja(350, 30, 150, 130, 'Logotipo', ['sencillo', 'se reconoce', 'en pequeño', 'y en grande'], C6, 12)
    return lienzo(520, 200, s, 'Imagen digital y diseño')


def _t10():
    s = ''
    for k, (t, sc, y0) in enumerate([('plano general', .4, 80), ('plano medio', 1, 40), ('primer plano', 2.2, 50)]):
        x = 30 + k * 160
        fig = persona(x + 70, y0, AC, sc) if k < 2 else C(x + 70, 72, 30, AC, AC, .2) + C(x + 60, 66, 3, FG, FG) + C(x + 80, 66, 3, FG, FG) + P(f'M{x + 18} 130q52 -46 104 0', AC, 3)
        s += R(x, 30, 140, 100, FG, 'none', 1, 4, 2) + fig + T(x + 70, 150, t, MU, 12, 'middle', True)
    s += T(260, 186, 'cada plano cuenta algo distinto', FG, 13, 'middle', True)
    return lienzo(520, 200, s, 'Tipos de plano')


def _t11():
    s = ''
    for k in range(6):
        x = 30 + k * 78
        s += R(x, 40, 70, 70, MU, 'var(--surface,#fff)', 1, 3) + balon(x + 35, 100 - [0, 25, 40, 40, 25, 0][k], 9)
    s += T(260, 140, 'cada imagen es un fotograma', FG, 13, 'middle', True) + T(260, 166, 'stop motion: plastilina + móvil', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Animación fotograma a fotograma')


def _t12():
    s = cadena(20, 40, ['Idea', 'Bocetos', 'Realizar', 'Exponer'], None, 104, 46, 22, 14)
    s += caja(20, 110, 150, 70, 'Mural', ['pared del barrio'], C4, 13) + caja(185, 110, 150, 70, 'Instalación', ['ocupa el espacio'], C3, 13) + caja(350, 110, 150, 70, 'Performance', ['el cuerpo es obra'], C6, 13)
    return lienzo(520, 195, s, 'Arte contemporáneo y proyecto')


D = {
    1: ('Componer', _t1(), 'Colocar el centro de interés en un cruce de tercios da equilibrio.'),
    2: ('El color', _t2(), 'La luz se suma hacia el blanco; los pigmentos se restan hacia el oscuro.'),
    3: ('Técnicas', _t3(), 'Cada material deja una huella distinta.'),
    4: ('Estampar', _t4(), 'Una matriz permite muchas copias.'),
    5: ('Volumen', _t5(), 'La sombra hace que lo plano parezca redondo.'),
    6: ('Figura humana', _t6(), 'La cabeza sirve de regla para medir el cuerpo.'),
    7: ('Perspectiva', _t7(), 'Las líneas paralelas se juntan en un punto del horizonte.'),
    8: ('Fotografía', _t8(), 'Desde abajo engrandece; desde arriba empequeñece.'),
    9: ('Imagen digital', _t9(), 'Los píxeles se ven al ampliar; los vectores no pierden calidad.'),
    10: ('Cine', _t10(), 'Más cerca, más emoción; más lejos, más lugar.'),
    11: ('Animación', _t11(), 'Muchas imágenes casi iguales pasadas rápido dan movimiento.'),
    12: ('Proyecto', _t12(), 'El arte de hoy usa el espacio, el cuerpo y los materiales más diversos.'),
}
