from dib import *


def _t1():
    s = ''.join(L(30 + k * 40, 50, 30 + k * 40, 80, FG if k % 4 == 0 else LN, 3 if k % 4 == 0 else 2) for k in range(12))
    s += T(260, 36, '4/4: UN-dos-tres-cuatro', C4, 13, 'middle', True)
    s += pentagrama(30, 110, 460, 10) + nota(70, 150, AC) + nota(130, 150, AC) + nota(170, 150, AC, True) + nota(200, 150, AC, True) + nota(260, 140, AC)
    s += T(400, 186, 'tempo: lento ← → rápido (bpm)', MU, 12, 'middle', True)
    return lienzo(520, 200, s, 'Pulso, compás y ritmo')


def _t2():
    teclas = 'CDEFGAB'
    s = ''
    for k in range(14):
        s += R(30 + k * 26, 40, 26, 100, FG, 'var(--surface,#fff)', 1, 2, 1.4)
    for k in range(13):
        if k % 7 in (0, 1, 3, 4, 5):
            s += R(30 + k * 26 + 18, 40, 16, 60, FG, FG, 1, 1, 1)
    for k in (0, 2, 4):
        s += C(43 + k * 26, 125, 7, AC, AC, .7)
    s += T(95, 166, 'acorde de Do: do-mi-sol', AC, 13, 'middle', True)
    s += caja(410, 30, 100, 110, 'Escala', ['mayor:', 'alegre', 'menor:', 'triste'], C4, 12)
    return lienzo(520, 185, s, 'Teclado, escala y acorde')


def _t3():
    s = ''
    for k, (l, c) in enumerate([('A', AC), ('B', C4), ('A', AC), ('B', C4), ('C', C6), ('B', C4)]):
        s += R(20 + k * 82, 40, 74, 50, c, c, .2, 8) + T(57 + k * 82, 72, l, c, 20, 'middle', True)
    s += T(260, 30, 'estrofa · estribillo', MU, 12, 'middle', True)
    s += T(130, 140, 'monodia: una melodía', FG, 13, 'middle', True) + T(390, 140, 'melodía + acompañamiento', FG, 13, 'middle', True)
    s += L(60, 160, 200, 160, AC, 3) + L(310, 156, 470, 156, AC, 3) + L(310, 168, 470, 168, C2, 2) + L(310, 176, 470, 176, C2, 2)
    return lienzo(520, 195, s, 'Forma y textura')


def _t4():
    s = flauta(30, 60, 110) + T(85, 100, 'viento', AM, 12, 'middle', True)
    s += guitarra(210, 150, .8) + T(210, 180, 'cuerda', C4, 12, 'middle', True)
    s += tambor(320, 110, 28) + T(320, 170, 'percusión', C3, 12, 'middle', True)
    s += caja(390, 30, 110, 130, 'Grupos', ['orquesta', 'banda', 'cuarteto', 'combo'], C6, 12)
    return lienzo(520, 195, s, 'Familias de instrumentos')


def _t5():
    s = onda(20, 60, 200, 16, 7, C3, 2) + T(120, 100, 'agudo: vibra rápido', C3, 12, 'middle', True)
    s += onda(20, 140, 200, 16, 2, C4, 2.4) + T(120, 180, 'grave: vibra despacio', C4, 12, 'middle', True)
    s += grafico_barras(280, 30, 220, 130, [30, 60, 85, 110], ['susurro', 'charla', 'tráfico', 'concierto'], [C6, C6, AM, C5], 120)
    s += L(280, 30 + 130 - 130 * 85 / 120, 500, 30 + 130 - 130 * 85 / 120, C5, 1.6, '5 4') + T(286, 60, '85 dB: riesgo', C5, 11, 'start', True)
    return lienzo(520, 200, s, 'Altura e intensidad')


def _t6():
    s = cadena(20, 30, ['Grabar', 'Editar', 'Mezclar', 'Masterizar'], None, 104, 46, 22, 14)
    s += ''.join(R(30, 100 + k * 26, 460, 20, COLS[k], COLS[k], .15, 4, 1.2) + onda(60 + k * 30, 110 + k * 26, 120 + k * 20, 6, 4, COLS[k], 1.6) for k in range(3))
    s += T(500, 196, 'pistas en un programa (DAW)', MU, 12, 'end', True)
    return lienzo(520, 205, s, 'Producción musical')


def _t7():
    s = cadena(20, 40, [('canto de|trabajo', MU), ('blues', C2), ('jazz', AC), ('rock and roll', C4)], None, 106, 56, 18, 13)
    s += T(260, 140, 'blues: 12 compases, I – IV – V', FG, 14, 'middle', True) + T(260, 168, 'jazz: improvisación y swing', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Raíces afroamericanas')


def _t8():
    s = L(20, 100, 500, 100, FG, 3)
    for k, (d, t, c) in enumerate([('1950', 'rock and roll', C4), ('1960', 'pop', C5), ('1970', 'punk, disco', C3), ('1980', 'electrónica', C2), ('1990', 'hip hop', C6)]):
        x = 60 + k * 100
        s += C(x, 100, 7, c, c) + T(x, 80, d, c, 14, 'middle', True) + T(x, 128, t, MU, 12, 'middle', True)
    s += T(260, 170, 'cada generación inventa su sonido', FG, 13, 'middle', True)
    return lienzo(520, 185, s, 'Estilos de la música popular')


def _t9():
    s = guitarra(70, 140, .8) + persona(160, 40, C5, 1, 'arriba') + T(120, 196, 'cante · toque · baile', C4, 12, 'middle', True)
    s += ''.join(C(260 + k * 20, 80, 8 if k in (2, 5, 7, 9, 11) else 4, C4, C4 if k in (2, 5, 7, 9, 11) else 'none') for k in range(12))
    s += T(370, 60, 'compás de 12 tiempos', C4, 13, 'middle', True) + T(370, 120, 'acentos en 3, 6, 8, 10, 12', MU, 12, 'middle', True)
    s += T(370, 160, 'Cante de las Minas (La Unión)', C3, 13, 'middle', True)
    return lienzo(520, 210, s, 'El flamenco')


def _t10():
    s = persona(70, 50, C6, 1, 'arriba') + persona(140, 50, C5, 1, 'arriba') + guitarra(200, 160, .7)
    s += T(120, 186, 'cuadrillas y parrandas', C6, 13, 'middle', True)
    s += caja(270, 20, 230, 140, 'Región de Murcia', ['malagueñas, jotas', 'aguilando de Navidad', 'trovo', 'auroros'], C4, 12)
    return lienzo(520, 200, s, 'Música tradicional murciana')


def _t11():
    s = R(20, 30, 220, 130, FG, FG, .85, 6) + P('M60 140l40 -60 30 30 50 -70', C5, 3) + T(130, 186, 'música de suspense', MU, 12, 'middle', True)
    s += caja(270, 20, 230, 70, 'Leitmotiv', ['tema = personaje'], AC, 13) + caja(270, 100, 230, 70, 'Videojuegos', ['música que cambia contigo'], C6, 13)
    return lienzo(520, 200, s, 'Música para la imagen')


def _t12():
    s = cadena(20, 40, ['Escuchar', 'Imitar', 'Variar', 'Crear'], None, 100, 46, 26, 14)
    s += caja(20, 110, 230, 70, 'Músicas del mundo', ['gamelán, raga, son…'], C3, 12) + caja(270, 110, 230, 70, 'Derechos', ['autoría · licencias abiertas'], C4, 12)
    return lienzo(520, 195, s, 'Crear música')


D = {
    1: ('Ritmo', _t1(), 'El pulso se agrupa en compases; las figuras crean el ritmo.'),
    2: ('Melodía y acordes', _t2(), 'Un acorde son notas que suenan a la vez.'),
    3: ('Forma y textura', _t3(), 'Las partes se nombran con letras; la textura dice cuántas capas suenan.'),
    4: ('Timbre', _t4(), 'Cada familia produce el sonido de una manera.'),
    5: ('El sonido', _t5(), 'Por encima de 85 dB durante mucho tiempo, el oído sufre.'),
    6: ('Tecnología musical', _t6(), 'Grabar, editar y mezclar pistas con el ordenador.'),
    7: ('Blues y jazz', _t7(), 'De los cantos de trabajo al jazz y al rock.'),
    8: ('Música popular', _t8(), 'Una cadena de estilos de los años 50 a hoy.'),
    9: ('Flamenco', _t9(), 'Ritmos complejos que se marcan con palmas.'),
    10: ('Tradición murciana', _t10(), 'Música que se aprendía escuchando a los mayores.'),
    11: ('Música e imagen', _t11(), 'La música cambia lo que sentimos al ver una escena.'),
    12: ('Crear', _t12(), 'Escuchar, imitar, variar y crear; y respetar la autoría.'),
}
