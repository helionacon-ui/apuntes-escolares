from dib import *


def _t1():
    s = persona(60, 50, C3, 1, 'saluda') + T(60, 150, 'emisor', C3, 13, 'middle', True) + persona(460, 50, C6, 1) + T(460, 150, 'receptor', C6, 13, 'middle', True)
    s += flecha(100, 80, 420, 80, AC, 2.4, 'mensaje · por un canal · con un código')
    s += etiqueta(260, 130, 'contexto: dónde y con quién', MU, 12)
    s += etiqueta(150, 190, 'informal: «¡Acho, qué tal!»', C4, 12) + etiqueta(380, 190, 'formal: «Buenos días»', C2, 12)
    return lienzo(520, 210, s, 'Elementos de la comunicación')


def _t2():
    s = R(30, 40, 150, 100, C6, C6, .15, 6) + T(105, 80, 'Calblanque', C6, 15, 'middle', True) + T(105, 104, 'mi excursión', MU, 13, 'middle', True)
    s += persona(220, 60, AC, 1, 'saluda') + T(220, 170, 'exposición', AC, 13, 'middle', True)
    s += T(400, 70, 'inicio → desarrollo → cierre', C3, 14, 'middle', True)
    s += T(400, 130, 'mira al público,', FG, 13, 'middle', True) + T(400, 150, 'voz clara, sin prisa', FG, 13, 'middle', True)
    return lienzo(520, 190, s, 'Partes de una exposición oral')


def _t3():
    s = R(30, 30, 220, 150, MU, 'var(--surface,#fff)', 1, 6)
    for k in range(3):
        y = 50 + k * 44
        s += R(42, y - 6, 196, 12, C4, C4, .5, 2, 0) + ''.join(L(42, y + 12 + j * 9, 238, y + 12 + j * 9, MU, 1.2) for j in range(2))
    s += T(140, 200, 'la idea principal suele ir al principio', C4, 13, 'middle', True)
    s += cadena(276, 40, ['Antes|predigo', 'Durante|infiero', 'Después|resumo'], None, 68, 52, 12, 12)
    return lienzo(520, 215, s, 'Ideas principales y estrategias')


def _t4():
    s = cadena(20, 40, ['Planificar|¿para quién?', 'Escribir|borrador', 'Revisar|corregir', 'Publicar|limpio'], None, 112, 60, 14, 12)
    s += T(260, 150, 'conectores: primero, después, además, por eso, finalmente', AC, 14, 'middle', True)
    return lienzo(520, 175, s, 'Proceso de escritura')


def _t5():
    s = ordenador(30, 30, 160, 100) + T(110, 70, 'NOTICIA', C4, 14, 'middle', True) + T(110, 92, '¿fuente fiable?', MU, 12, 'middle', True)
    s += caja(230, 30, 130, 80, 'Información', ['hechos'], AC, 13) + caja(370, 30, 130, 80, 'Opinión', ['lo que alguien cree'], C3, 13)
    s += caja(230, 120, 270, 60, 'Publicidad', ['quiere que compres'], C5, 13)
    s += check(40, 200, False) + T(60, 205, 'si no hay autor ni fecha, desconfía', C5, 12, 'start', True)
    return lienzo(520, 220, s, 'Información, opinión y publicidad')


def _t6():
    w = [('Mi', 'det.', C3), ('hermana', 'sust.', AC), ('pequeña', 'adj.', C6), ('juega', 'verbo', C4), ('aquí', 'adv.', C5)]
    s, x = '', 20
    for t, n, c in w:
        ww = len(t) * 12 + 30
        s += R(x, 50, ww, 50, c, c, .16, 10) + T(x + ww / 2, 82, t, c, 20, 'middle', True) + T(x + ww / 2, 124, n, c, 13, 'middle', True)
        x += ww + 10
    s += T(260, 170, 'Cada palabra tiene un papel en la oración', FG, 15, 'middle', True)
    return lienzo(520, 190, s, 'Clases de palabras en una oración')


def _t7():
    s = cadena(20, 40, [('Indicativo|lo real: voy', AC), ('Subjuntivo|deseo: que vaya', C3), ('Imperativo|orden: ¡ve!', C4)], None, 150, 60, 20, 13)
    s += recta(40, 150, 440, -1, 1, 1, marcas=[], puntos=[(-1, C2, 'fui'), (0, FG, 'voy'), (1, C6, 'iré')])
    s += T(40, 190, 'pasado', C2, 12, 'start') + T(260, 190, 'presente', FG, 12) + T(480, 190, 'futuro', C6, 12, 'end')
    return lienzo(520, 205, s, 'Modos y tiempos del verbo')


def _t8():
    s = R(30, 50, 180, 60, AC, AC, .16, 10) + T(120, 88, 'Los niños', AC, 22, 'middle', True) + T(120, 136, 'SUJETO', AC, 13, 'middle', True)
    s += R(220, 50, 270, 60, C4, C4, .16, 10) + T(355, 88, 'juegan en la playa', C4, 22, 'middle', True) + T(355, 136, 'PREDICADO (núcleo: juegan)', C4, 13, 'middle', True)
    s += P('M120 112v20q0 20 120 30', C6, 1.6, dash='4 4') + T(260, 190, 'concuerdan en número: niños → juegan', C6, 13, 'middle', True)
    return lienzo(520, 205, s, 'Sujeto, predicado y concordancia')


def _t9():
    s = C(80, 90, 22, MU, GR, .3) + C(62, 70, 8, MU, GR, .3) + C(98, 70, 8, MU, GR, .3) + P('M102 96q30 10 20 40', MU, 2) + T(80, 150, 'ratón (animal)', MU, 13, 'middle', True)
    s += E(220, 90, 22, 32, FG, GR, .15) + L(220, 58, 220, 80, FG, 1.6) + P('M220 58q0 -30 40 -30', FG, 2) + T(220, 150, 'ratón (ordenador)', FG, 13, 'middle', True)
    s += T(150, 190, 'polisemia: una palabra, varios significados', AC, 13, 'middle', True)
    s += R(320, 40, 180, 120, C3, C3, .08, 6) + T(410, 70, 'DICCIONARIO', C3, 13, 'middle', True) + T(410, 100, 'cantar (no cantaban)', FG, 13, 'middle', True) + T(410, 124, 'bonito (no bonitas)', FG, 13, 'middle', True)
    return lienzo(520, 205, s, 'Polisemia y diccionario')


def _t10():
    s = etiqueta(80, 40, 'papa', MU, 16) + etiqueta(80, 80, 'papá', C4, 16) + T(160, 66, '≠', FG, 24, 'middle', True)
    s += etiqueta(240, 40, 'el', MU, 16) + etiqueta(240, 80, 'él', C4, 16)
    s += R(320, 20, 180, 90, C5, C5, .08, 8) + T(410, 52, '«No, quiero.»', FG, 17, 'middle', True) + T(410, 88, '«No quiero.»', FG, 17, 'middle', True)
    s += T(410, 130, 'la coma cambia el sentido', C5, 12, 'middle', True)
    s += cadena(30, 140, ['aguda|en n, s, vocal', 'llana|no en n, s, vocal', 'esdrújula|siempre'], None, 140, 46, 16, 12)
    return lienzo(520, 200, s, 'Tildes y puntuación')


def _t11():
    s = castillo(30, 90, 120, 80) + T(90, 196, 'leyendas de castillos', MU, 12, 'middle', True)
    s += cadena(180, 40, ['Planteamiento', 'Nudo', 'Desenlace'], None, 104, 44, 10, 11)
    s += R(190, 120, 300, 66, C5, C5, .08, 4) + T(206, 146, 'LUIS: —¡Abrid la puerta!', FG, 14, 'start') + T(206, 172, '(Golpea tres veces)', C5, 14, 'start', italic=True)
    return lienzo(520, 210, s, 'Relato y teatro')


def _t12():
    s = lineas(120, 50, ['En la huerta florida (A)', 'canta el ruiseñor; (B)', 'la mañana encendida (A)', 'brilla con su color. (B)'], FG, 15, 'middle', 28)
    s += P('M240 40q30 28 0 56M248 68q30 28 0 56', C4, 2, dash='3 3')
    s += T(300, 70, 'rima ABAB', C4, 15, 'start', True) + T(300, 100, '7 sílabas: heptasílabos', C3, 13, 'start', True)
    s += T(300, 140, 'recursos: comparación,', C6, 13, 'start', True) + T(300, 160, 'personificación…', C6, 13, 'start', True)
    return lienzo(520, 175, s, 'Verso, rima y medida (estrofa de ejemplo propia)')


D = {
    1: ('Cómo nos comunicamos', _t1(), 'Hay que ajustar el registro al contexto: no hablamos igual con todos.'),
    2: ('Exponer en clase', _t2(), 'Una buena exposición tiene inicio, desarrollo y cierre.'),
    3: ('Comprender lo que lees', _t3(), 'Subraya la idea principal de cada párrafo y luego resume.'),
    4: ('Escribir paso a paso', _t4(), 'Primero se piensa, luego se escribe, se revisa y se pasa a limpio.'),
    5: ('Medios e internet', _t5(), 'Distingue hechos, opiniones y anuncios; comprueba la fuente.'),
    6: ('Cada palabra, su papel', _t6(), 'Determinante, sustantivo, adjetivo, verbo y adverbio.'),
    7: ('El verbo', _t7(), 'El modo dice la actitud (real, deseo, orden) y el tiempo, cuándo ocurre.'),
    8: ('La oración', _t8(), 'Sujeto y verbo concuerdan en número y persona.'),
    9: ('Significados', _t9(), 'Una palabra puede tener varios significados; el diccionario usa el infinitivo y el masculino singular.'),
    10: ('Tilde y coma', _t10(), 'La tilde diferencia palabras; la coma puede cambiar el sentido.'),
    11: ('Relato y teatro', _t11(), 'El relato tiene planteamiento, nudo y desenlace; el teatro, diálogos y acotaciones.'),
    12: ('Poesía', _t12(), 'Se cuentan las sílabas del verso y se marcan las rimas con letras.'),
}
