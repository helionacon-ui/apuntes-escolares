import math
from dib import *


def _t1():
    s = persona(60, 60, C3, 1.1, 'saluda') + T(60, 160, 'emisor', C3, 14, 'middle', True)
    s += bocadillo(110, 30, 150, 44, '¡Ven a comer!', C3, 14) + flecha(120, 110, 360, 110, AC, 2.4, 'mensaje')
    s += persona(420, 60, C6, 1.1) + T(420, 160, 'receptor', C6, 14, 'middle', True)
    s += etiqueta(260, 150, 'canal: la voz, el teléfono…', MU, 12) + T(260, 200, 'Elige el registro: «acho» con amigos; «buenos días» con la alcaldesa', FG, 13)
    return lienzo(520, 210, s, 'Elementos de la comunicación')


def _t2():
    s = ''
    for k, c in enumerate((AC, C4, C6, C3, C5)):
        a = math.radians(-90 + k * 72)
        x, y = 260 + 90 * math.cos(a), 110 + 60 * math.sin(a)
        s += persona(x, y - 28, c, .55)
    s += E(260, 110, 50, 24, MU, GR, .15) + T(260, 116, 'asamblea', MU, 13, 'middle', True)
    s += bocadillo(380, 20, 130, 40, 'Me toca a mí', C3, 13) + T(90, 80, 'levanto la mano', AC, 13, 'middle', True) + T(90, 100, 'espero mi turno', AC, 13, 'middle', True) + T(90, 120, 'miro al público', AC, 13, 'middle', True)
    return lienzo(520, 200, s, 'Hablar por turnos en una asamblea')


def _t3():
    s = libro(30, 40, 160, 100, C3) + T(110, 30, 'El faro de Cabo de Palos', C3, 14, 'middle', True)
    s += R(230, 30, 270, 160, MU, 'var(--surface,#fff)', 1, 8)
    s += f'<text x="244" y="62" font-size="16" fill="{FG}">Había una vez un faro<tspan fill="{C5}" font-weight="700" font-size="26">,</tspan></text>'
    s += f'<text x="244" y="96" font-size="16" fill="{FG}">que alumbraba el mar<tspan fill="{C5}" font-weight="700" font-size="26">.</tspan></text>'
    s += etiqueta(365, 136, 'coma: pausa corta', C5, 12) + etiqueta(365, 174, 'punto: pausa larga', C5, 12)
    return lienzo(520, 205, s, 'Leer con pausas en comas y puntos')


def _t4():
    s = caja(20, 40, 150, 110, 'Narrar', ['¿qué pasó?', 'primero, luego,', 'al final'], AC)
    s += caja(185, 40, 150, 110, 'Describir', ['¿cómo es?', 'pequeño, marrón,', 'juguetón'], C6)
    s += caja(350, 40, 150, 110, 'Instruir', ['¿cómo se hace?', '1. pela', '2. corta…'], C4)
    s += T(260, 190, 'Tres tipos de texto para tres cosas distintas', FG, 14, 'middle', True)
    return lienzo(520, 205, s, 'Narrar, describir e instruir')


def _t5():
    s = sobre(30, 50, 140, 90, C3) + T(100, 170, 'carta / correo', C3, 14, 'middle', True)
    s += R(210, 30, 140, 150, FG, 'var(--surface,#fff)', 1, 4) + R(220, 40, 120, 24, C4, C4, .3, 2) + T(280, 57, 'TITULAR', C4, 12, 'middle', True)
    s += ''.join(L(222, 80 + k * 12, 338, 80 + k * 12, MU, 1.4) for k in range(7))
    s += T(280, 200, 'noticia', C4, 14, 'middle', True)
    s += lineas(440, 60, ['¿Qué?', '¿Quién?', '¿Cuándo?', '¿Dónde?', '¿Por qué?'], C6, 14, 'middle', 22, True)
    return lienzo(520, 210, s, 'Carta, noticia y sus preguntas')


def _t6():
    s = ''
    w = [('la', 'determinante', C3), ('casa', 'sustantivo', AC), ('blanca', 'adjetivo', C6)]
    x = 60
    for t, n, c in w:
        s += R(x, 50, 120, 54, c, c, .16, 10) + T(x + 60, 86, t, c, 24, 'middle', True) + T(x + 60, 130, n, c, 13, 'middle', True)
        x += 140
    s += T(260, 180, 'Ana  →  ella   (pronombre: sustituye al nombre)', C4, 15, 'middle', True)
    return lienzo(520, 200, s, 'Determinante, sustantivo, adjetivo y pronombre')


def _t7():
    s = R(60, 40, 120, 60, C3, C3, .2, 10) + T(120, 82, 'cant-', C3, 28, 'middle', True) + T(120, 124, 'raíz: el significado', C3, 13, 'middle', True)
    s += R(300, 40, 120, 60, C6, C6, .2, 10) + T(360, 82, '-amos', C6, 28, 'middle', True) + T(360, 124, 'desinencia: quién y cuándo', C6, 13, 'middle', True)
    s += cadena(60, 150, ['ayer|cantamos', 'hoy|cantamos', 'mañana|cantaremos'], None, 110, 50, 30, 13)
    return lienzo(520, 210, s, 'Raíz y desinencia del verbo')


def _t8():
    s = R(30, 50, 170, 60, AC, AC, .16, 10) + T(115, 88, 'El barco', AC, 22, 'middle', True) + T(115, 136, 'SUJETO: ¿quién?', AC, 14, 'middle', True)
    s += R(210, 50, 280, 60, C4, C4, .16, 10) + T(350, 88, 'llega al puerto', C4, 22, 'middle', True) + T(350, 136, 'PREDICADO: ¿qué hace?', C4, 14, 'middle', True)
    s += barco(220, 190, .7) + onda(180, 196, 300, 4, 4, C2, 2)
    return lienzo(520, 205, s, 'Sujeto y predicado')


def _t9():
    s = R(200, 20, 120, 44, AM, AM, .25, 10) + T(260, 49, 'pan', FG, 20, 'middle', True)
    for k, w in enumerate(('panadero', 'panadería', 'empanada')):
        x = 80 + k * 180
        s += L(260, 64, x, 110, MU, 2) + R(x - 70, 110, 140, 40, AM, AM, .12, 10) + T(x, 136, w, FG, 16, 'middle', True)
    s += T(260, 190, 'familia de palabras: todas comparten «pan»', AM, 14, 'middle', True)
    return lienzo(520, 205, s, 'Familia de palabras de pan')


def _t10():
    s = ''
    def fila(y, sil, ton, nom, c):
        out = ''
        for i, si in enumerate(sil):
            out += R(30 + i * 80, y, 74, 44, c if i == ton else MU, c if i == ton else 'none', .25, 8) + T(67 + i * 80, y + 30, si, c if i == ton else FG, 20, 'middle', i == ton)
        return out + T(356, y + 28, nom, c, 14, 'start', True)
    s += fila(30, ['mur', 'cié', 'la', 'go'], 1, 'esdrújula: tilde', C4)
    s += fila(100, ['Car', 'ta', 'ge', 'na'], 2, 'llana en vocal: no', AC)
    s += T(260, 190, 'Busca la sílaba más fuerte y mira dónde está', FG, 14, 'middle', True)
    return lienzo(520, 205, s, 'Sílaba tónica y tilde')


def _t11():
    s = P('M60 130a50 40 0 0 1 100 0z', C6, 2.4, C6, .3) + C(172, 118, 12, C6, C6, .3) + L(75, 130, 70, 145, C6, 4) + L(145, 130, 150, 145, C6, 4) + P('M80 112l20 -16 20 16 20 -16', C6, 1.6) + T(110, 168, 'la tortuga', C6, 14, 'middle', True)
    s += E(280, 120, 40, 22, MU, GR, .3) + C(326, 102, 14, MU, GR, .3) + E(326, 72, 5, 18, MU, GR, .3, 1.8, -10) + E(338, 74, 5, 18, MU, GR, .3, 1.8, 15) + L(260, 140, 250, 152, MU, 3) + L(300, 140, 312, 152, MU, 3) + C(244, 116, 6, MU, 'var(--surface,#fff)', 1, 1.6) + T(290, 168, 'la liebre', MU, 14, 'middle', True)
    s += bandera_meta(420, 60) + R(30, 180, 460, 26, AM, AM, .2, 8) + T(260, 198, 'Moraleja: la constancia gana', FG, 14, 'middle', True)
    return lienzo(520, 215, s, 'La liebre y la tortuga')


def _t12():
    s = T(110, 60, 'luna', C3, 22, 'middle', True) + T(110, 100, 'cuna', C3, 22, 'middle', True) + P('M146 54q20 22 0 40', C3, 2.4) + T(110, 140, 'riman', C3, 14, 'middle', True)
    s += R(220, 30, 270, 120, C5, C5, .08, 6) + T(240, 62, 'ANA: —¿Quién anda ahí?', FG, 15, 'start') + T(240, 96, '(Entra corriendo)', C5, 15, 'start', italic=True)
    s += T(355, 130, 'acotación', C5, 13, 'middle', True) + T(260, 190, '«Al que madruga, Dios le ayuda» · refrán', MU, 14, 'middle', True)
    return lienzo(520, 205, s, 'Rima, teatro y refrán')


D = {
    1: ('Quién habla y quién escucha', _t1(), 'Emisor, mensaje, canal y receptor. Y el registro según con quién hablas.'),
    2: ('Hablar en público', _t2(), 'Pedir turno, escuchar y mirar a quien te escucha.'),
    3: ('Leer bien', _t3(), 'El título te dice de qué va; las comas y los puntos marcan las pausas.'),
    4: ('Tipos de texto', _t4(), 'Narrar cuenta, describir dice cómo es e instruir explica cómo se hace.'),
    5: ('Carta y noticia', _t5(), 'Una noticia responde a las preguntas qué, quién, cuándo, dónde y por qué.'),
    6: ('Las palabras del grupo del nombre', _t6(), 'El determinante presenta, el sustantivo nombra y el adjetivo dice cómo es.'),
    7: ('El verbo por dentro', _t7(), 'La raíz no cambia; la desinencia dice persona, número y tiempo.'),
    8: ('La oración', _t8(), 'Pregunta ¿quién? al verbo y encontrarás el sujeto.'),
    9: ('Familias de palabras', _t9(), 'Las palabras de una familia comparten la misma raíz.'),
    10: ('¿Lleva tilde?', _t10(), 'Primero busca la sílaba tónica; después aplica la regla.'),
    11: ('Una fábula', _t11(), 'Las fábulas tienen animales que hablan y una moraleja.'),
    12: ('Poesía y teatro', _t12(), 'La rima es la repetición de sonidos al final del verso.'),
}
