from dib import *
from lcl4e.dibujos import D as D4


def _t2():
    s = persona(50, 40, AC, 1) + persona(470, 40, C6, 1) + flecha(80, 70, 440, 70, C4, 2.4) + T(260, 60, 'mensaje · canal · código', C4, 13, 'middle', True)
    s += T(50, 140, 'emisor', AC, 12, 'middle', True) + T(470, 140, 'receptor', C6, 12, 'middle', True)
    s += caja(130, 100, 260, 80, 'Propiedades del texto', ['adecuación · coherencia · cohesión'], C3, 12)
    return lienzo(520, 195, s, 'Comunicación y propiedades del texto')


def _t5():
    s = cadena(20, 30, [('El', C3), ('perro', AC), ('ladra', C4), ('mucho', C6)], None, 96, 44, 20, 15)
    s += T(68, 96, 'det.', C3, 12, 'middle', True) + T(184, 96, 'sustantivo', AC, 12, 'middle', True) + T(300, 96, 'verbo', C4, 12, 'middle', True) + T(416, 96, 'adverbio', C6, 12, 'middle', True)
    s += T(260, 140, 'pan-ader-o: raíz + sufijos', FG, 13, 'middle', True)
    s += T(260, 168, 'sinónimos · antónimos · polisemia', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Categorías y formación de palabras')


def _t8():
    s = persona(70, 40, C4, 1, 'arriba') + guitarra(120, 140, .6) + T(90, 180, 'juglar: recita en la plaza', C4, 12, 'middle', True)
    s += libro(200, 60, 80, 60, C3) + T(240, 150, 'clérigo: escribe', C3, 12, 'middle', True)
    s += caja(320, 20, 180, 150, 'Obras', ['jarchas', 'Cantar de mio Cid', 'Berceo', 'Manrique', 'La Celestina'], C6, 12)
    return lienzo(520, 195, s, 'Literatura medieval')


def _t9():
    s = caja(20, 20, 230, 120, 'Poesía', ['Garcilaso: amor', 'y naturaleza', 'San Juan, Santa Teresa:', 'poesía religiosa'], C3, 12)
    s += caja(270, 20, 230, 120, 'Lazarillo (1554)', ['novela picaresca', 'narrador en 1.ª persona', 'un niño y sus amos', 'autor anónimo'], C4, 12)
    s += T(260, 170, 'siglo XVI: mirar a Grecia y Roma', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'El Renacimiento')


def _t10():
    s = persona(120, 40, MU, 1.4, 'lado') + L(150, 60, 190, 20, FG, 2) + T(120, 186, 'don Quijote: idealismo', C3, 12, 'middle', True)
    s += persona(220, 70, C4, 1, 'abajo') + E(220, 100, 20, 20, C4, C4, .2) + T(260, 186, 'Sancho: realismo', C4, 12, 'middle', True)
    s += caja(320, 20, 180, 140, 'El Quijote', ['1605 y 1615', 'parodia de los libros', 'de caballerías', 'primera novela', 'moderna'], C6, 12)
    return lienzo(520, 200, s, 'Cervantes y el Quijote')


def _t11():
    s = caja(20, 20, 230, 110, 'Poesía barroca', ['Góngora: culteranismo', 'Quevedo: conceptismo'], C3, 12)
    s += caja(270, 20, 230, 110, 'Teatro', ['Lope: comedia nueva', 'Calderón: La vida', 'es sueño'], C4, 12)
    s += T(260, 160, 'siglo XVII: crisis, desengaño y contraste', MU, 13, 'middle', True)
    return lienzo(520, 180, s, 'El Barroco')


def _t12():
    s = caja(20, 20, 230, 120, 'Ilustración (s. XVIII)', ['razón y educación', 'Moratín: comedia', 'con lección'], AC, 12)
    s += caja(270, 20, 230, 120, 'Romanticismo (s. XIX)', ['sentimiento y libertad', 'Espronceda, Bécquer,', 'Rosalía de Castro'], C3, 12)
    s += bombilla(130, 170, .4) + corazon(385, 170, .7)
    return lienzo(520, 200, s, 'Ilustración y Romanticismo')


D = {
    1: D4[1],
    2: ('Comunicar', _t2(), 'Un texto adecuado, coherente y cohesionado comunica bien.'),
    3: D4[2],
    4: D4[3],
    5: ('Las palabras', _t5(), 'Cada palabra tiene una clase y unas piezas.'),
    6: D4[6],
    7: D4[7],
    8: ('Edad Media', _t8(), 'Textos para recitar en voz alta y textos escritos por clérigos.'),
    9: ('Renacimiento', _t9(), 'Armonía en la poesía y realismo en el Lazarillo.'),
    10: ('El Quijote', _t10(), 'Un caballero idealista y un escudero práctico recorren España.'),
    11: ('Barroco', _t11(), 'Juegos de palabras, contrastes y teatro para el gran público.'),
    12: ('Razón y sentimiento', _t12(), 'Del siglo de la razón al del sentimiento.'),
}
