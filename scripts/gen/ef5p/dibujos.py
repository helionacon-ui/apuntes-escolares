from dib import *

AMA = '#eab308'


def _t1():
    dias = ['L', 'M', 'X', 'J', 'V', 'S', 'D']
    vals = [60, 75, 60, 90, 60, 120, 90]
    s = grafico_barras(30, 30, 300, 130, vals, dias, [C6] * 7, 120)
    s += L(30, 160 - 130 * 60 / 120, 330, 160 - 130 * 60 / 120, C5, 2, '6 4') + T(334, 160 - 130 * 60 / 120 + 4, '60 min', C5, 12, 'start', True)
    s += persona(440, 50, AC, 1.1, 'lado', pierna='corre') + T(440, 170, 'una semana activa', MU, 12, 'middle', True)
    return lienzo(520, 195, s, 'Minutos de actividad en una semana')


def _t2():
    s = persona(80, 40, AC, 1.1, 'arriba') + P('M60 140l40 0', AC, 3) + T(80, 170, 'cae con rodillas dobladas', MU, 12, 'middle', True)
    s += persona(250, 50, C4, 1, 'lado') + P('M250 130a20 8 0 1 0 1 0', C4, 2, flecha=True) + T(250, 170, 'pivotar', MU, 12, 'middle', True)
    s += persona(400, 50, C6, 1, 'lado') + balon(430, 60, 10) + T(400, 170, 'usa los dos lados', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'Habilidades motrices')


def _t3():
    caps = [('resistencia', '10 min sin parar', C6), ('fuerza', 'trepar', AC), ('velocidad', '¡ya!', C4), ('flexibilidad', 'estirar', C3)]
    s = ''
    for k, (t, d, c) in enumerate(caps):
        s += caja(20 + k * 125, 30, 112, 70, t, [d], c, 13)
    s += corazon(80, 150, 1.2) + T(130, 156, 'cuenta 15 s × 4', C5, 13, 'start', True)
    s += fraccion_barra(300, 130, 200, 24, 3, 1, C6) + T(400, 172, 'suave · medio · intenso', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'Capacidades físicas e intensidad')


def _t4():
    s = cadena(20, 40, [('Calentar|5-10 min', C4), ('Parte principal', AC), ('Vuelta a la calma|estirar', C6)], None, 150, 56, 20, 13)
    s += coche(40, 170, .8) + T(120, 196, 'como un motor: mejor en marcha', MU, 12, 'middle', True)
    s += persona(380, 120, C6, .7, 'arriba') + T(420, 196, 'no te sientes de golpe', MU, 12, 'middle', True)
    return lienzo(520, 210, s, 'Calentamiento y vuelta a la calma')


def _t5():
    s = coche(30, 100, 1) + T(80, 140, 'sin gasolina no anda', MU, 12, 'middle', True)
    s += vaso(200, 40, 50, 70, .8, C2) + T(225, 140, 'bebe antes de tener sed', C2, 12, 'middle', True)
    s += P('M340 60a30 30 0 1 0 30 40a24 24 0 1 1 -30 -40z', C3, 2.4, C3, .3) + T(370, 140, 'duerme 9-11 horas', C3, 12, 'middle', True)
    s += manzana(460, 80) + T(460, 140, 'fruta', C5, 12, 'middle', True)
    return lienzo(520, 160, s, 'Comida, agua y descanso')


def _t6():
    s = R(30, 110, 220, 30, FG, 'none', 1, 0, 1.4) + L(140, 110, 140, 140, FG, 1.4) + persona(70, 40, AC, .9) + persona(210, 40, C4, .9) + R(134, 96, 12, 14, C5, C5, .6, 1, 1)
    s += T(140, 170, 'el pañuelo', FG, 13, 'middle', True)
    s += PG([(360, 70), (400, 70), (380, 130)], C4, C4, .3) + L(380, 130, 380, 140, FG, 3) + P('M380 60q30 -30 60 0', FG, 1.6) + T(380, 170, 'la peonza', FG, 13, 'middle', True)
    return lienzo(520, 185, s, 'Juegos tradicionales')


def _t7():
    s = R(20, 20, 480, 170, C6, C6, .06, 6) + L(260, 20, 260, 190, C6, 2)
    s += persona(90, 50, AC, .7) + persona(90, 120, AC, .7) + persona(180, 80, AC, .7) + persona(320, 90, C4, .7) + persona(400, 60, C4, .7) + persona(400, 130, C4, .7)
    s += balon(105, 62, 7) + P('M110 62Q150 50 176 82', AC, 2, dash='5 4', flecha=True)
    s += T(130, 200, 'ataque: abrirse y pasar', AC, 12, 'middle', True) + T(390, 200, 'defensa: todos ayudan', C4, 12, 'middle', True)
    return lienzo(520, 210, s, 'Atacar y defender')


def _t8():
    s = L(20, 140, 500, 140, FG, 2) + persona(60, 50, AC, 1, 'lado', pierna='corre')
    s += T(260, 60, '60 m en 12 s', FG, 18, 'middle', True) + T(260, 90, '60 : 12 = 5 m cada segundo', C4, 15, 'middle', True)
    s += ''.join(L(120 + k * 72, 132, 120 + k * 72, 148, MU, 2) for k in range(6)) + bandera_meta(470, 70)
    s += T(260, 180, 'cada marca es 1 segundo', MU, 12, 'middle', True)
    return lienzo(520, 195, s, 'Velocidad en una carrera')


def _t9():
    s = persona(80, 60, C2, 1) + P('M64 82l32 0M64 90l32 0', C2, 2) + T(80, 160, 'tengo frío', MU, 12, 'middle', True)
    s += persona(200, 60, C3, 1, 'lado') + R(220, 70, 40, 30, C3, 'none', 1, 2, 1.6, '4 4') + T(220, 160, 'mímica: objeto invisible', MU, 12, 'middle', True)
    s += lineas(420, 60, ['1, 2, 3, 4,', '5, 6, 7, 8'], C4, 18, 'middle', 26, True) + T(420, 130, 'contar en ochos', MU, 12, 'middle', True)
    return lienzo(520, 180, s, 'Expresión corporal y ritmo')


def _t10():
    s = R(30, 30, 200, 140, MU, 'var(--surface,#fff)', 1, 4) + P('M60 140q40 -60 80 -40t60 -50', C4, 2.4, dash='6 4') + C(200, 50, 8, C4, C4, .7) + C(140, 100, 8, C4, C4, .7)
    s += L(50, 160, 110, 160, FG, 3) + T(80, 154, '1 cm = 100 m', FG, 11, 'middle', True)
    s += brujula(330, 100, 50) + T(450, 90, 'escala 1:10 000', AC, 13, 'middle', True) + T(450, 120, 'balizas', C4, 13, 'middle', True)
    return lienzo(520, 190, s, 'Plano, escala y brújula')


def _t11():
    s = cadena(30, 40, [('Proteger', C4), ('Avisar · 112', RO), ('Socorrer', C6)], None, 140, 56, 20, 16)
    s += movil(60, 120, 40, 70) + T(130, 150, 'el 112 funciona sin saldo', RO, 13, 'start', True)
    s += P('M380 160q20 -20 40 0', FG, 3) + P('M384 150l10 10M396 150l-10 10', FG, 2) + T(400, 190, 'átate bien las zapatillas', MU, 12, 'middle', True)
    return lienzo(520, 205, s, 'Conducta PAS')


RO = '#e11d48'


def _t12():
    s = persona(80, 50, AC, 1, 'saluda') + persona(150, 50, C4, 1, 'saluda') + T(115, 160, 'felicitar al rival', MU, 12, 'middle', True)
    s += balon(250, 100, 14) + flecha(264, 100, 320, 60, C6, 2.4) + T(334, 58, 'fuera', C6, 12, 'start', True) + T(290, 160, 'balón fuera si hay lesión', MU, 12, 'middle', True)
    s += persona(420, 50, C5, 1, 'arriba') + persona(470, 50, C2, 1, 'arriba') + T(445, 160, 'todos juegan', MU, 12, 'middle', True)
    return lienzo(520, 180, s, 'Juego limpio e igualdad')


D = {
    1: ('Una semana activa', _t1(), 'La línea marca los 60 minutos diarios recomendados.'),
    2: ('Habilidades', _t2(), 'Al caer, dobla las rodillas; practica con los dos lados del cuerpo.'),
    3: ('Capacidades', _t3(), 'Resistencia, fuerza, velocidad y flexibilidad; el pulso dice lo intenso que es.'),
    4: ('Calentar y volver a la calma', _t4(), 'El cuerpo, como un motor, funciona mejor tras calentar.'),
    5: ('Energía para moverse', _t5(), 'Come bien, bebe antes de tener sed y duerme lo suficiente.'),
    6: ('Juegos de siempre', _t6(), 'Juegos que pasan de abuelos a nietos.'),
    7: ('Atacar y defender', _t7(), 'En ataque, abrirse; en defensa, ayudar todos.'),
    8: ('Medir la velocidad', _t8(), 'Velocidad = distancia : tiempo.'),
    9: ('Expresar', _t9(), 'El cuerpo cuenta lo que sientes; la música se cuenta en ochos.'),
    10: ('Orientarse', _t10(), 'En el plano, la escala dice cuánto es 1 cm en la realidad.'),
    11: ('Primeros auxilios', _t11(), 'Primero protégete, luego avisa y después ayuda.'),
    12: ('Juego limpio', _t12(), 'Respetar, ayudar y que todos jueguen.'),
}
