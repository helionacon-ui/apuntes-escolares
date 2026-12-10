from dib import *
from bg4e.dibujos import D as D4


def _t2():
    s = cadena(15, 50, [('célula', C6), ('tejido', C2), ('órgano', C4), ('aparato', C3), ('organismo', AC)], None, 86, 50, 14, 13)
    s += celula(58, 150, 30, 20, C6) + corazon(232, 150, .8) + persona(450, 116, AC, .8)
    s += T(260, 30, 'de lo más pequeño a lo más grande', MU, 12, 'middle', True)
    return lienzo(520, 200, s, 'Niveles de organización')


def _t3():
    s = C(110, 100, 80, MU, 'var(--surface,#fff)', 1, 2) + sector(110, 100, 78, 0, 180, C6, .3) + sector(110, 100, 78, 180, 270, C4, .3) + sector(110, 100, 78, 270, 360, C2, .3)
    s += T(150, 100, 'verdura y', C6, 12, 'middle', True) + T(150, 116, 'fruta', C6, 12, 'middle', True) + T(80, 140, 'proteína', C4, 12, 'middle', True) + T(78, 76, 'cereales', C2, 12, 'middle', True)
    s += caja(230, 20, 270, 160, 'Nutrientes', ['glúcidos: energía', 'lípidos: reserva', 'proteínas: construir', 'vitaminas y minerales', 'agua'], C3, 12)
    return lienzo(520, 200, s, 'Plato saludable y nutrientes')


def _t4():
    s = persona(90, 20, MU, 2.2) + P('M90 58v24q-20 22 0 40q24 10 10 30q-30 16 -20 34', C4, 4)
    s += rotulo(90, 66, 200, 40, 'esófago', C4) + rotulo(82, 98, 200, 80, 'estómago', C4) + rotulo(100, 130, 200, 120, 'intestino delgado', C4) + rotulo(84, 160, 200, 160, 'intestino grueso', C4)
    s += caja(370, 30, 130, 140, 'Digestión', ['mecánica:', 'masticar', 'química:', 'enzimas'], C3, 12)
    return lienzo(520, 200, s, 'Aparato digestivo')


def _t5():
    s = corazon(130, 100, 2.2) + flecha(60, 60, 100, 80, C2, 2.4) + flecha(170, 120, 220, 150, C5, 2.4)
    s += T(60, 50, 'sangre pobre en O₂', C2, 12, 'middle', True) + T(230, 170, 'sangre rica en O₂', C5, 12, 'middle', True)
    s += E(350, 80, 26, 44, C2, C2, .25) + E(420, 80, 26, 44, C2, C2, .25) + L(385, 30, 385, 60, C2, 3) + T(385, 150, 'pulmones: O₂ entra, CO₂ sale', C2, 12, 'middle', True)
    return lienzo(520, 190, s, 'Respiración y circulación')


def _t6():
    s = E(80, 90, 24, 40, C4, C4, .3) + E(170, 90, 24, 40, C4, C4, .3) + L(80, 130, 115, 160, C2, 3) + L(170, 130, 135, 160, C2, 3) + R(105, 160, 40, 30, C2, C2, .3, 12)
    s += T(125, 40, 'riñones', C4, 13, 'middle', True) + T(125, 206, 'vejiga', C2, 12, 'middle', True)
    s += caja(250, 30, 250, 130, 'Excreción', ['riñones: orina', 'pulmones: CO₂', 'piel: sudor', 'hígado: transforma'], C3, 12)
    return lienzo(520, 215, s, 'Aparato excretor')


def _t7():
    s = cadena(20, 40, [('Receptor|ojo, piel…', C2), ('Nervios', MU), ('Encéfalo|decide', AC), ('Efector|músculo', C4)], None, 106, 56, 18, 12)
    s += T(260, 140, 'sentidos: vista, oído, olfato, gusto, tacto', FG, 13, 'middle', True)
    s += T(260, 168, 'neurona: impulso eléctrico', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Del estímulo a la respuesta')


def _t8():
    s = caja(20, 20, 230, 90, 'Nervioso', ['impulso eléctrico', 'rápido y breve'], AC, 13) + caja(270, 20, 230, 90, 'Endocrino', ['hormonas por la sangre', 'lento y duradero'], C3, 13)
    s += P('M60 150l40 -10 40 10', FG, 4) + C(60, 150, 6, FG, FG) + C(100, 140, 6, FG, FG) + C(140, 150, 6, FG, FG) + T(100, 180, 'huesos + articulaciones', MU, 12, 'middle', True)
    s += P('M330 150q40 -30 80 0', C5, 6) + T(370, 180, 'músculos: se contraen', C5, 12, 'middle', True)
    return lienzo(520, 195, s, 'Coordinación y movimiento')


def _t9():
    s = cadena(20, 40, [('pubertad', C3), ('fecundación', AC), ('embarazo|9 meses', C6), ('parto', C4)], None, 106, 56, 18, 13)
    s += T(260, 140, 'óvulo + espermatozoide → cigoto', FG, 14, 'middle', True)
    s += T(260, 168, 'salud sexual: respeto, información y prevención', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Reproducción humana')


def _t10():
    s = cadena(20, 40, [('barreras|piel, mucosas', C2), ('defensa|general', C6), ('anticuerpos|memoria', AC)], None, 140, 56, 30, 13)
    s += T(260, 140, 'las vacunas entrenan la memoria inmunitaria', FG, 14, 'middle', True)
    s += T(260, 168, 'antibióticos: solo contra bacterias', C5, 13, 'middle', True)
    return lienzo(520, 185, s, 'Sistema inmunitario')


D = {
    1: D4[1],
    2: ('Organización', _t2(), 'Las células forman tejidos, órganos, aparatos y al final el organismo entero.'),
    3: ('Comer bien', _t3(), 'Alimentos variados aportan todos los nutrientes.'),
    4: ('Digestión', _t4(), 'Romper la comida en piezas tan pequeñas que pasen a la sangre.'),
    5: ('Respiración y circulación', _t5(), 'El corazón bombea; los pulmones cambian CO₂ por O₂.'),
    6: ('Excreción', _t6(), 'Los riñones filtran la sangre y forman la orina.'),
    7: ('Sistema nervioso', _t7(), 'Recibir, decidir y responder.'),
    8: ('Hormonas y movimiento', _t8(), 'Dos sistemas de mensajes y un aparato para moverse.'),
    9: ('Reproducción', _t9(), 'De la pubertad al nacimiento.'),
    10: ('Defensas', _t10(), 'Barreras, defensa general y memoria.'),
    11: D4[11],
    12: D4[12],
}
