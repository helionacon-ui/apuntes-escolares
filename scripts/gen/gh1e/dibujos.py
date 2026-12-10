from dib import *
from lat4e.dibujos import D as DL


def _t1():
    s = globo(90, 100, 70) + T(90, 30, 'paralelos y meridianos', MU, 12, 'middle', True)
    s += C(110, 90, 5, C4, C4) + T(118, 86, '37,6° N', C4, 11, 'start', True)
    s += caja(200, 30, 140, 120, 'Mapa', ['título', 'leyenda', 'escala', 'orientación'], C3, 12)
    s += brujula(420, 90, 40) + T(420, 160, 'rosa de los vientos', MU, 12, 'middle', True)
    return lienzo(520, 195, s, 'Representar la Tierra')


def _t2():
    s = montana(30, 160, 140, 110, C6) + T(100, 186, 'cordillera', C6, 12, 'middle', True)
    s += R(200, 110, 120, 50, C4, C4, .2, 0) + T(260, 186, 'meseta', C4, 12, 'middle', True)
    s += onda(360, 150, 140, 6, 3, C2, 2.4) + R(360, 150, 140, 20, C2, C2, .15, 0) + P('M380 150q20 -20 40 0', 'var(--c4,#8a5a2b)', 3) + T(430, 186, 'costa y cabo', C2, 12, 'middle', True)
    return lienzo(520, 200, s, 'Formas de relieve')


def _t3():
    meses = 'EFMAMJJASOND'
    temp = [11, 12, 14, 16, 20, 24, 27, 27, 24, 19, 15, 12]
    lluvia = [25, 25, 25, 30, 25, 10, 2, 8, 40, 45, 35, 25]
    s = ''
    for k in range(12):
        x = 40 + k * 26
        s += R(x, 170 - lluvia[k] * 2, 18, lluvia[k] * 2, C2, C2, .4, 1)
        s += T(x + 9, 186, meses[k], MU, 10)
    s += curva([(49 + k * 26, 170 - temp[k] * 4.5) for k in range(12)], C5, 3) + L(36, 170, 356, 170, FG, 2)
    s += T(200, 30, 'climograma de Murcia (aprox.)', FG, 12, 'middle', True)
    s += caja(380, 40, 120, 120, 'Leyenda', ['línea: °C', 'barras: mm'], C3, 12)
    return lienzo(520, 200, s, 'Climograma')


def _t4():
    s = globo(100, 100, 74) + L(26, 100, 174, 100, C5, 2) + T(100, 96, 'ecuatorial', C5, 11, 'middle', True)
    s += T(100, 56, 'templado', C6, 11, 'middle', True) + T(100, 36, 'polar', C2, 11, 'middle', True) + T(100, 140, 'templado', C6, 11, 'middle', True)
    s += caja(210, 20, 290, 160, 'Paisajes', ['selva: calor y lluvia', 'desierto: muy seco', 'mediterráneo: veranos secos', 'tundra: frío'], C3, 12)
    return lienzo(520, 200, s, 'Zonas climáticas')


def _t5():
    s = mapa_esp(10, 20, .85, C2, True)
    s += caja(230, 20, 270, 160, 'Región de Murcia', ['sierras: Espuña, Revolcadores', 'río Segura', 'Mar Menor: laguna salada', 'Campo de Cartagena'], C6, 12)
    return lienzo(520, 200, s, 'Medio físico de España y Murcia')


def _t6():
    s = R(40, 60, 160, 100, C4, C4, .08, 12) + PG([(80, 130), (100, 80), (120, 130)], MU, GR, .5) + T(120, 186, 'herramientas de piedra', MU, 12, 'middle', True)
    s += caja(240, 30, 260, 130, 'Paleolítico', ['nómadas: caza y recolección', 'dominio del fuego', 'pintura rupestre', 'Cueva de los Aviones (Cartagena)'], C4, 12)
    return lienzo(520, 200, s, 'El Paleolítico')


def _t7():
    s = cadena(20, 40, [('agricultura', C6), ('ganadería', C4), ('poblados', MU), ('metales', AM)], None, 104, 46, 22, 13)
    s += T(260, 130, 'Neolítico: se siembra y se cría: vida sedentaria', FG, 13, 'middle', True)
    s += T(260, 158, 'cultura de El Argar en el sureste (Edad del Bronce)', MU, 12, 'middle', True)
    return lienzo(520, 180, s, 'Neolítico y metales')


def _t8():
    s = P('M30 160q60 -40 120 -20t120 -10', C2, 4) + piramide(300, 165, 140, 100, AM) + T(140, 186, 'ríos: Tigris, Éufrates y Nilo', C2, 12, 'middle', True)
    s += T(370, 186, 'pirámides de Egipto', AM, 12, 'middle', True)
    s += T(130, 60, 'escritura cuneiforme', C3, 13, 'middle', True) + T(130, 84, 'y jeroglíficos', C3, 13, 'middle', True)
    return lienzo(520, 200, s, 'Primeras civilizaciones')


def _t9():
    s = columna(40, 60, 110, 36) + columna(90, 60, 110, 36) + columna(140, 60, 110, 36) + P('M30 60h160l-80 -34z', MU, 2, GR, .3)
    s += T(110, 196, 'templo griego', MU, 12, 'middle', True)
    s += caja(220, 20, 280, 150, 'Grecia', ['polis independientes', 'Atenas: democracia', 'filosofía y teatro', 'Juegos Olímpicos'], C2, 12)
    return lienzo(520, 205, s, 'La Grecia antigua')


def _t11():
    s = caja(20, 20, 150, 120, 'Íberos', ['poblados en alto', 'escultura y', 'cerámica'], C4, 12)
    s += caja(185, 20, 150, 120, 'Cartagineses', ['Qart Hadasht', '(hacia 227 a. C.)'], C5, 12)
    s += caja(350, 20, 150, 120, 'Romanos', ['Carthago Nova', 'desde 209 a. C.'], C2, 12)
    s += T(260, 170, 'Cartagena se llama así por Cartago', FG, 13, 'middle', True)
    return lienzo(520, 185, s, 'Pueblos de la península')


def _t12():
    s = columna(40, 60, 100, 30, MU) + T(55, 196, 'dórico', MU, 12, 'middle', True)
    s += columna(110, 60, 100, 30, C3) + T(125, 196, 'jónico', C3, 12, 'middle', True)
    s += columna(180, 60, 100, 30, C4) + T(195, 196, 'corintio', C4, 12, 'middle', True)
    s += caja(260, 20, 240, 150, 'Legado', ['latín y griego en', 'nuestras palabras', 'derecho romano', 'acueductos y calzadas'], C6, 12)
    return lienzo(520, 206, s, 'El legado clásico')


D = {
    1: ('Mapas', _t1(), 'Coordenadas, escala y leyenda para leer un mapa.'),
    2: ('Relieve', _t2(), 'Montañas, mesetas, llanuras y costas.'),
    3: ('Tiempo y clima', _t3(), 'Temperaturas y lluvias de cada mes resumen un clima.'),
    4: ('Climas del mundo', _t4(), 'El Sol calienta distinto según la latitud.'),
    5: ('España y Murcia', _t5(), 'Sierras, el río Segura y el Mar Menor.'),
    6: ('Paleolítico', _t6(), 'Grupos nómadas que vivían de cazar y recolectar.'),
    7: ('Neolítico', _t7(), 'Sembrar y criar permitió quedarse a vivir en un sitio.'),
    8: ('Primeras civilizaciones', _t8(), 'Nacen junto a grandes ríos.'),
    9: ('Grecia', _t9(), 'Ciudades-estado que inventaron la democracia.'),
    10: DL[10],
    11: ('Íberos, cartagineses y romanos', _t11(), 'Tres pueblos que dejaron huella en Cartagena.'),
    12: ('Legado clásico', _t12(), 'Tres órdenes arquitectónicos que aún vemos.'),
}
