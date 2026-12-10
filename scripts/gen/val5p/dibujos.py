from dib import *

RO, AMA, AZ = '#e11d48', '#eab308', '#2563eb'


def _t1():
    emos = [('alegría', 'feliz', AMA), ('tristeza', 'triste', AZ), ('enfado', 'serio', RO), ('sorpresa', 'sorpresa', C3)]
    s = ''
    for k, (t, e, c) in enumerate(emos):
        s += cara(70 + k * 125, 70, 30, e, c) + T(70 + k * 125, 130, t, c, 13, 'middle', True)
    s += cadena(60, 150, ['Para', 'Respira', 'Piensa', 'Actúa'], None, 86, 36, 16, 13)
    return lienzo(520, 200, s, 'Emociones y el semáforo de la calma')


def _t2():
    s = caja(20, 30, 150, 80, 'Respeto', ['escucho'], AC, 14) + caja(185, 30, 150, 80, 'Responsabilidad', ['cumplo'], C4, 13) + caja(350, 30, 150, 80, 'Solidaridad', ['ayudo'], C6, 14)
    s += persona(200, 130, C6, .8, 'lado') + persona(250, 130, AC, .8, 'lado') + T(260, 210, 'los valores se ven en lo que hacemos', MU, 12, 'middle', True)
    return lienzo(520, 220, s, 'Valores en acción')


def _t3():
    s = R(30, 30, 200, 130, MU, 'var(--surface,#fff)', 1, 6) + T(130, 56, 'Normas de clase', AC, 15, 'middle', True)
    s += lineas(50, 86, ['1. Levanto la mano', '2. Cuido el material', '3. Respeto el turno'], FG, 13, 'start', 22)
    s += cadena(270, 50, [('norma', AC), ('convivir|mejor', C6)], None, 90, 50, 20, 13)
    s += balon(300, 150, 14) + T(400, 156, 'sin reglas, no hay partido', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'Para qué sirven las normas')


def _t4():
    s = movil(40, 40, 50, 90) + T(65, 160, 'pantallas', MU, 12, 'middle', True)
    s += grafico_barras(150, 40, 200, 110, [1, 2, 4], ['poco', 'bien', 'demasiado'], [C6, AMA, RO], 4)
    s += caja(380, 40, 120, 110, 'Antes de subir', ['¿es mío?', '¿hace daño?', '¿lo verán', 'otros?'], C3, 12)
    return lienzo(520, 190, s, 'Uso sano de las pantallas')


def _t5():
    s = persona(60, 50, C4, 1, 'arriba') + persona(130, 50, C6, 1, 'arriba') + persona(200, 50, AC, 1, 'arriba')
    s += T(130, 160, 'todos los niños y niñas', FG, 13, 'middle', True)
    s += caja(280, 30, 220, 130, 'Derechos', ['educación', 'salud', 'jugar', 'ser escuchados'], C2, 13)
    return lienzo(520, 180, s, 'Los derechos de la infancia')


def _t6():
    s = vaso(60, 60, 80, 100, .3, C2) + ''.join(R(72 + k * 18, 50 - k * 6, 14, 18, FG, 'var(--surface,#fff)', 1, 2) for k in range(3))
    s += T(100, 190, 'votar en el consejo de clase', MU, 12, 'middle', True)
    s += cadena(220, 60, ['Propuesta', 'Debate', 'Votación', 'Acuerdo'], None, 62, 46, 10, 11)
    return lienzo(520, 205, s, 'Decidir en democracia')


def _t7():
    s = balanza(140, 40, 'niñas', 'niños', 0, C3, 180)
    s += T(140, 180, 'mismos derechos y oportunidades', C3, 13, 'middle', True)
    s += persona(360, 50, C5, 1) + lapiz(380, 100, 50, -30) + persona(450, 50, C2, 1) + balon(480, 120, 10)
    s += T(410, 180, 'cualquiera puede elegir', MU, 12, 'middle', True)
    return lienzo(520, 195, s, 'Igualdad')


def _t8():
    cols = [AC, C4, C6, C3, C2, C5]
    s = ''.join(persona(50 + k * 80, 40, c, 1, 'lado', pelo=FG if k % 2 else None) for k, c in enumerate(cols))
    s += P('M30 140h460', MU, 2) + T(260, 170, 'diferentes, con los mismos derechos', FG, 14, 'middle', True)
    return lienzo(520, 190, s, 'La diversidad nos enriquece')


def _t9():
    s = cadena(20, 40, [('Calmarse', C2), ('Escuchar', C6), ('Decir lo|que siento', AC), ('Buscar|solución', C4)], None, 110, 56, 14, 13)
    s += persona(160, 120, AC, .8) + persona(280, 120, C4, .8) + bocadillo(180, 110, 80, 30, 'yo siento…', AC, 12)
    s += T(400, 170, 'mediador si hace falta', MU, 12, 'middle', True)
    return lienzo(520, 200, s, 'Resolver un conflicto')


def _t10():
    s = R(40, 130, 60, 30, MU, MU, .3, 2) + R(140, 130, 60, 30, MU, MU, .3, 2) + persona(70, 73, C4, .75) + persona(170, 96, C6, .45)
    s += L(20, 80, 230, 80, C4, 2, '5 4') + T(130, 186, 'igualdad: lo mismo para todos', MU, 12, 'middle', True)
    s += R(300, 130, 60, 30, MU, MU, .3, 2) + R(380, 100, 60, 60, MU, MU, .3, 2) + persona(330, 73, C4, .75) + persona(410, 66, C6, .45)
    s += L(290, 80, 470, 80, C4, 2, '5 4')
    s += T(400, 190, 'justicia: a cada uno lo que necesita', C6, 12, 'middle', True)
    return lienzo(520, 205, s, 'Igualdad y justicia')


def _t11():
    s = globo(100, 100, 60) + hoja(80, 60, .8) + T(100, 186, 'cuidar el planeta', C6, 12, 'middle', True)
    s += R(230, 70, 70, 50, C6, C6, .2, 4) + T(265, 100, 'Mar Menor', C2, 12, 'middle', True) + onda(230, 126, 70, 4, 3, C2, 2)
    s += caja(330, 40, 170, 110, 'Puedo', ['cerrar el grifo', 'apagar luces', 'ir a pie', 'separar residuos'], C6, 12)
    return lienzo(520, 200, s, 'Cuidar el planeta')


def _t12():
    s = cadena(20, 40, [('¿Lo|necesito?', AC), ('¿Puedo|arreglarlo?', C4), ('¿Lo|comparto?', C6), ('Compro|con cabeza', C2)], None, 110, 56, 14, 13)
    s += monedas_pila(80, 170, 4) + T(150, 170, 'ahorrar', AM, 13, 'start', True)
    s += R(320, 130, 120, 50, RO, RO, .1, 6) + T(380, 160, 'anuncio ≠ verdad', RO, 13, 'middle', True)
    return lienzo(520, 200, s, 'Consumo responsable')


D = {
    1: ('Las emociones', _t1(), 'Todas las emociones valen; lo importante es qué hacemos con ellas.'),
    2: ('Los valores', _t2(), 'Un valor se nota en cómo tratas a los demás.'),
    3: ('Las normas', _t3(), 'Las normas nos ayudan a convivir, como las reglas de un juego.'),
    4: ('Pantallas', _t4(), 'Con medida y pensando antes de publicar.'),
    5: ('Derechos', _t5(), 'Todos los niños y niñas tienen los mismos derechos.'),
    6: ('Democracia', _t6(), 'Proponer, debatir y votar: así se decide entre todos.'),
    7: ('Igualdad', _t7(), 'Niñas y niños: mismos derechos y oportunidades.'),
    8: ('Diversidad', _t8(), 'Cada persona es distinta y todas valen lo mismo.'),
    9: ('Conflictos', _t9(), 'Calmarse, escuchar, hablar y buscar juntos una solución.'),
    10: ('Justicia', _t10(), 'A veces ser justo es dar a cada uno lo que necesita.'),
    11: ('El planeta', _t11(), 'Pequeños gestos de cada día cuidan el planeta.'),
    12: ('Consumo', _t12(), 'Antes de comprar, piensa si de verdad lo necesitas.'),
}
