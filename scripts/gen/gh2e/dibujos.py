from dib import *


def _t1():
    s = L(20, 100, 500, 100, FG, 3)
    for x, f, t, c in ((40, 'hasta 476', 'Edad Antigua', C4), (200, '476 – 1492', 'Edad Media', C3), (360, 'desde 1492', 'Edad Moderna', C6)):
        s += R(x, 70, 140, 30, c, c, .2, 6) + T(x + 70, 91, t, c, 14, 'middle', True) + T(x + 70, 124, f, MU, 12, 'middle', True)
    s += T(260, 170, '476: cae el Imperio romano de Occidente; llegan los reinos germánicos', FG, 12, 'middle', True)
    return lienzo(520, 185, s, 'La Edad Media, «de en medio»')


def _t2():
    s = caja(20, 20, 230, 120, 'Bizancio', ['capital: Constantinopla', 'herencia romana', 'en Oriente', 'hasta 1453'], C3, 12)
    s += caja(270, 20, 230, 120, 'Carolingios', ['Carlomagno', 'emperador en el 800', 'une gran parte de', 'Europa occidental'], C4, 12)
    s += T(260, 170, 'Oriente sigue unido; Occidente se reorganiza', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Bizancio y Carlomagno')


def _t3():
    s = cadena(20, 40, [('622|Hégira', C6), ('Corán', C3), ('expansión', AC)], None, 140, 56, 30, 13)
    s += T(260, 140, 'Arabia → norte de África → península ibérica (711)', FG, 13, 'middle', True)
    s += T(260, 168, 'cinco pilares: fe, oración, limosna, ayuno, peregrinación', MU, 12, 'middle', True)
    return lienzo(520, 185, s, 'El islam')


def _t4():
    s = ''.join(arco(60 + k * 80, 60, 50, 90, C4) for k in range(3)) + P('M24 60h236', C4, 3)
    s += T(140, 180, 'arcos de herradura: mezquita de Córdoba', C4, 12, 'middle', True)
    s += caja(290, 20, 210, 150, 'Al-Ándalus (711-1492)', ['Córdoba, gran ciudad', 'regadío: acequias', 'y norias', 'ciencia y traducción'], C6, 12)
    return lienzo(520, 195, s, 'Al-Ándalus')


def _t5():
    s = castillo(60, 30, 120, 80, MU) + R(20, 130, 200, 40, C6, C6, .2, 0) + T(120, 155, 'campos del señor', C6, 12, 'middle', True)
    s += PG([(380, 20), (290, 180), (470, 180)], MU, 'none', 1)
    s += T(380, 70, 'rey', C4, 13, 'middle', True) + T(380, 110, 'nobles · clero', C3, 12, 'middle', True) + T(380, 160, 'campesinos', C6, 12, 'middle', True)
    s += L(355, 84, 405, 84, MU, 1.4) + L(330, 128, 430, 128, MU, 1.4)
    return lienzo(520, 195, s, 'El feudalismo')


def _t6():
    s = mapa_esp(10, 20, .8, C2, False)
    s += flecha(110, 30, 110, 140, C4, 3) + T(220, 70, 'Reconquista:', C4, 13, 'start', True) + T(220, 92, 'los reinos cristianos', MU, 12, 'start') + T(220, 110, 'avanzan hacia el sur', MU, 12, 'start')
    s += T(220, 150, 'Castilla · Aragón · Navarra · Portugal', FG, 12, 'start', True)
    return lienzo(520, 185, s, 'Reinos cristianos')


def _t7():
    s = mapa_esp(10, 20, .8, C2, True)
    s += caja(220, 20, 280, 150, 'Reino de Murcia', ['taifa musulmana', '1243-1266: pasa a Castilla', 'Alfonso X el Sabio', 'tierra de frontera', 'con Granada'], C4, 12)
    return lienzo(520, 190, s, 'El reino de Murcia')


def _t8():
    s = casa(30, 60, 60, 50, C4) + casa(100, 40, 60, 70, C3) + casa(170, 60, 60, 50, C2) + L(20, 110, 240, 110, FG, 2)
    s += T(130, 140, 'calles de oficios: Platería, Trapería', C4, 12, 'middle', True)
    s += caja(270, 20, 230, 140, 'Ciudad medieval', ['murallas y mercado', 'gremios de artesanos', 'burguesía', 'ferias y comercio'], C3, 12)
    return lienzo(520, 180, s, 'Ciudades y comercio')


def _t9():
    s = P('M60 170V80l40 -40 40 40v90z', C4, 2.4, C4, .15) + P('M90 170v-30a10 10 0 0 1 20 0v30', C4, 2) + C(100, 80, 10, C4, 'none')
    s += T(100, 190, 'monasterio', C4, 12, 'middle', True)
    s += libro(180, 60, 100, 70, C3) + T(230, 160, 'copistas', C3, 12, 'middle', True)
    s += caja(320, 20, 180, 140, 'Cultura', ['la Iglesia guarda', 'los libros', 'Escuela de Traductores', 'universidades'], C6, 12)
    return lienzo(520, 200, s, 'La Iglesia y la cultura')


def _t10():
    s = R(40, 80, 160, 100, MU, GR, .3, 0) + arco(90, 110, 60, 70, FG) + P('M40 80l80 -50 80 50', MU, 2.4, GR, .3) + R(70, 92, 12, 18, FG, FG, .8, 0) + R(160, 92, 12, 18, FG, FG, .8, 0)
    s += T(120, 196, 'muros gruesos, ventanas pequeñas', MU, 12, 'middle', True)
    s += caja(260, 30, 240, 130, 'Románico', ['arco de medio punto', 'bóveda de cañón', 'aspecto de fortaleza', 'siglos XI-XII'], C3, 12)
    return lienzo(520, 205, s, 'El arte románico')


def _t11():
    s = P('M40 190V90L120 20L200 90V190', C4, 2.4, C4, .12) + P('M80 190V120Q80 80 120 60Q160 80 160 120V190', FG, 2) + C(120, 80, 22, AC, AC, .35) + P('M98 80h44M120 58v44', AC, 1.6)
    s += T(120, 206, 'arco apuntado y rosetón', MU, 12, 'middle', True)
    s += caja(260, 30, 240, 130, 'Gótico', ['altura y luz', 'vidrieras', 'arbotantes', 'siglos XIII-XV'], C6, 12)
    return lienzo(520, 215, s, 'El arte gótico')


def _t12():
    s = cadena(20, 40, [('hambre', C4), ('peste negra|1348', C5), ('guerras', MU)], None, 140, 56, 30, 13)
    s += T(260, 140, 'la población de Europa cae en torno a un tercio', FG, 13, 'middle', True)
    s += T(260, 168, 'crisis que prepara la Edad Moderna', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'La crisis del siglo XIV')


D = {
    1: ('El comienzo', _t1(), 'La Edad Media va del 476 al 1492.'),
    2: ('Bizancio y Carlomagno', _t2(), 'Dos herederos de Roma.'),
    3: ('El islam', _t3(), 'Una religión monoteísta que se expandió muy deprisa.'),
    4: ('Al-Ándalus', _t4(), 'Ocho siglos de presencia musulmana en la península.'),
    5: ('Feudalismo', _t5(), 'Protección a cambio de trabajo y lealtad.'),
    6: ('Reinos cristianos', _t6(), 'Del norte hacia el sur a lo largo de siglos.'),
    7: ('Murcia medieval', _t7(), 'Un reino de frontera incorporado a Castilla en el siglo XIII.'),
    8: ('Ciudades', _t8(), 'Los oficios dieron nombre a calles que aún existen.'),
    9: ('Cultura', _t9(), 'Los monasterios conservaron los libros.'),
    10: ('Románico', _t10(), 'Iglesias que parecen fortalezas.'),
    11: ('Gótico', _t11(), 'Catedrales altas y llenas de luz.'),
    12: ('Crisis', _t12(), 'Hambre, peste y guerras cierran la Edad Media.'),
}
