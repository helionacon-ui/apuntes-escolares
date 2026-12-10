from dib import *


def _t1():
    s = mapa_esp(20, 10, 1, C2, True)
    s += caja(290, 20, 210, 74, 'Lenguas', ['castellano, catalán/valenciano,', 'gallego, euskera…'], AC, 12)
    s += caja(290, 104, 210, 86, 'Variedades', ['lugar: hablas murcianas', 'situación: formal / informal', 'grupo: edad, profesión'], C4, 12)
    return lienzo(520, 205, s, 'Lenguas de España y variedades')


def _t2():
    s = R(20, 20, 150, 170, MU, 'var(--surface,#fff)', 1, 4) + ''.join(L(34, 40 + k * 14, 156, 40 + k * 14, LN, 2) for k in range(10))
    s += R(30, 34, 132, 30, C4, C4, .15, 3, 0) + R(30, 160, 132, 22, C6, C6, .15, 3, 0)
    s += rotulo(162, 48, 200, 48, 'introducción', C4) + rotulo(162, 110, 200, 110, 'desarrollo', AC) + rotulo(162, 170, 200, 170, 'conclusión', C6)
    s += cadena(310, 30, [('Tema|1 frase', AC), ('Resumen|lo esencial', C3)], None, 92, 56, 16, 12) + T(410, 140, 'con tus palabras', MU, 13, 'middle', True) + T(410, 162, 'y sin opinar', MU, 13, 'middle', True)
    return lienzo(520, 205, s, 'Tema, estructura y resumen')


def _t3():
    s = R(30, 30, 190, 40, AC, AC, .15, 8) + T(125, 56, 'Tesis: mi opinión', AC, 14, 'middle', True)
    for k, t in enumerate(['dato', 'ejemplo', 'autoridad']):
        s += R(20 + k * 70, 100, 62, 36, C6, C6, .15, 6) + T(51 + k * 70, 123, t, C6, 12, 'middle', True) + L(51 + k * 70, 100, 125, 72, MU, 1.6, flecha=True)
    s += R(30, 160, 190, 34, C3, C3, .15, 8) + T(125, 182, 'Conclusión', C3, 14, 'middle', True)
    s += caja(260, 30, 120, 90, 'Informar', ['noticia', 'reportaje'], C2, 13) + caja(390, 30, 120, 90, 'Opinar', ['editorial', 'columna'], C4, 13)
    s += T(385, 160, '¿quién lo dice? ¿con qué datos?', MU, 13, 'middle', True)
    return lienzo(520, 205, s, 'Argumentar y distinguir información de opinión')


def _t4():
    s = R(20, 30, 480, 44, MU, 'none', 1, 8) + T(36, 58, 'Ana entró en el Teatro Romano.', FG, 14, 'start', True) + T(290, 58, 'Allí, ella lo fotografió.', FG, 14, 'start', True)
    s += flecha(305, 76, 210, 76, C4, 2, None, curva=-20) + flecha(345, 76, 60, 76, AC, 2, None, curva=-34)
    s += T(170, 122, 'pronombres y adverbios remiten a lo dicho', MU, 12, 'middle', True)
    s += cadena(20, 145, [('además', C6), ('sin embargo', C4), ('por tanto', C3), ('en resumen', C2)], None, 110, 40, 12, 13)
    return lienzo(520, 200, s, 'Hilos de cohesión')


def _t5():
    s = cadena(20, 30, [('des', C4), ('orden', AC), ('ado', C6)], None, 80, 50, 8, 18)
    s += T(52, 104, 'prefijo', C4, 12, 'middle', True) + T(148, 104, 'raíz', AC, 12, 'middle', True) + T(244, 104, 'sufijo', C6, 12, 'middle', True)
    s += caja(310, 20, 190, 90, 'Formación', ['derivación: mar → marinero', 'composición: sacacorchos', 'siglas: ONU'], C3, 12)
    s += T(150, 150, 'sinónimos: alegre / contento', C2, 13, 'middle', True) + T(150, 176, 'antónimos: alegre / triste', C4, 13, 'middle', True) + T(400, 160, 'hiperónimo: flor → rosa', C6, 13, 'middle', True)
    return lienzo(520, 195, s, 'Piezas de las palabras')


def _t6():
    s = R(20, 30, 130, 44, AC, AC, .14, 8) + T(85, 58, 'Mis primos', AC, 15, 'middle', True)
    s += R(160, 30, 340, 44, C4, C4, .14, 8) + T(330, 58, 'visitaron Cartagena en verano', C4, 15, 'middle', True)
    s += T(85, 96, 'SUJETO', AC, 12, 'middle', True) + T(330, 96, 'PREDICADO', C4, 12, 'middle', True)
    s += L(180, 110, 180, 130, MU, 1.4) + L(290, 110, 290, 130, MU, 1.4) + L(430, 110, 430, 130, MU, 1.4)
    s += etiqueta(190, 150, 'N: visitaron', C4, 12) + etiqueta(300, 150, 'CD: Cartagena', C3, 12) + etiqueta(430, 150, 'CC tiempo', C6, 12)
    s += T(260, 190, 'concuerdan: primos (3.ª plural) ↔ visitaron', MU, 12, 'middle', True)
    return lienzo(520, 205, s, 'Sujeto, predicado y complementos')


def _t7():
    s = caja(20, 20, 220, 90, 'Coordinación', ['O1  y / pero / o  O2', 'mismo nivel'], C6, 13)
    s += R(270, 20, 230, 90, AC, AC, .1, 10) + T(385, 44, 'Subordinación', AC, 14, 'middle', True) + R(300, 58, 170, 36, C4, C4, .2, 6) + T(385, 82, 'que vengas (CD)', C4, 13, 'middle', True)
    s += T(260, 146, 'Quiero [que vengas]: la subordinada hace de CD', FG, 13, 'middle', True)
    s += T(260, 176, 'truco: cámbiala por «eso»  →  Quiero eso', MU, 13, 'middle', True)
    return lienzo(520, 195, s, 'Coordinación y subordinación')


def _t8():
    s = caja(20, 20, 150, 110, 'De relativo', ['= adjetivo', 'el libro', '[que leí]'], AC, 13)
    s += caja(185, 20, 150, 110, 'Adverbiales', ['causa: porque', 'condición: si', 'fin: para que'], C4, 12)
    s += caja(350, 20, 150, 110, 'El nexo', ['es la pista', 'principal'], C6, 13)
    s += T(260, 165, 'La casa [que compraron] está en el Puerto de Mazarrón.', FG, 13, 'middle', True)
    return lienzo(520, 190, s, 'Tipos de subordinadas')


def _t9b():
    s = caja(20, 20, 230, 120, 'Romanticismo', ['sentimiento y libertad', 'noche, ruinas, pasado', 'mirada hacia dentro'], C3, 13)
    s += caja(270, 20, 230, 120, 'Realismo', ['sociedad tal como es', 'ciudad, presente', 'narrador como espejo'], C2, 13)
    s += corazon(135, 170, .8) + T(135, 196, 'yo', C3, 12, 'middle', True) + E(385, 172, 16, 22, C2, C2, .2) + L(385, 194, 385, 200, C2, 3) + T(420, 178, 'espejo', C2, 12, 'start', True)
    return lienzo(520, 200, s, 'Romanticismo frente a Realismo')


def _t10():
    s = L(20, 110, 500, 110, FG, 3)
    for x, t, y0, c in ((40, 'Modernismo', 'belleza, musicalidad', C3), (200, 'Generación del 98', 'el «problema de España»', C4), (360, 'Vanguardias', 'romper las reglas', C6)):
        s += R(x, 50, 140, 44, c, c, .15, 8) + T(x + 70, 77, t, c, 13, 'middle', True) + T(x + 70, 140, y0, MU, 12, 'middle', True) + C(x + 70, 110, 6, c, c)
    s += T(260, 180, 'en torno a 1900: renovar una literatura gastada', FG, 13, 'middle', True)
    return lienzo(520, 195, s, 'Hacia 1900')


def _t11():
    s = caja(20, 20, 230, 120, 'Generación del 27', ['lo popular + lo moderno', 'imágenes sorprendentes', 'Lorca, Alberti, Cernuda…'], C3, 12)
    s += caja(270, 20, 230, 120, 'Miguel Hernández', ['de Orihuela, cerca de Murcia', 'del soneto clásico', 'a la poesía de guerra'], C6, 12)
    s += T(260, 175, '1936: la Guerra Civil dispersa al grupo', C4, 13, 'middle', True)
    return lienzo(520, 190, s, 'El 27 y Miguel Hernández')


def _t12():
    s = L(20, 100, 500, 100, FG, 3)
    for k, (t, c) in enumerate([('40: angustia', C4), ('50: denuncia', C2), ('60-70: experimentar', C3), ('desde 1975: variedad', C6)]):
        s += C(70 + k * 125, 100, 7, c, c) + T(70 + k * 125, 80 if k % 2 == 0 else 128, t, c, 13, 'middle', True)
    s += T(260, 166, 'la censura condiciona lo que se puede publicar hasta 1975', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Literatura desde 1939')


D = {
    1: ('Lenguas y variedades', _t1(), 'En España conviven varias lenguas, y el español cambia según el lugar y la situación.'),
    2: ('Entender un texto', _t2(), 'Primero la estructura, luego el tema en una frase y por último el resumen.'),
    3: ('Argumentar', _t3(), 'Una tesis se sostiene con argumentos; en los medios, separa informar de opinar.'),
    4: ('Coherencia y cohesión', _t4(), 'Pronombres, adverbios y conectores cosen las frases entre sí.'),
    5: ('El léxico', _t5(), 'Conociendo las piezas, adivinas el significado de palabras nuevas.'),
    6: ('La oración simple', _t6(), 'El núcleo del predicado es el verbo; cada complemento cumple una función.'),
    7: ('La oración compuesta', _t7(), 'Coordinadas al mismo nivel; subordinadas, una dentro de otra.'),
    8: ('Relativo y adverbiales', _t8(), 'La de relativo hace de adjetivo; las adverbiales expresan causa, condición, fin…'),
    9: ('Dos miradas del siglo XIX', _t9b(), 'Hacia dentro y al pasado, o a la calle y al presente.'),
    10: ('Renovar la literatura', _t10(), 'Tres respuestas al cambio de siglo.'),
    11: ('El 27', _t11(), 'Poesía popular y moderna a la vez.'),
    12: ('Desde 1939', _t12(), 'De la angustia de posguerra a la variedad de hoy.'),
}
