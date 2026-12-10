from dib import *
from gh4e.dibujos import D as G4
from val3e.dibujos import D as V3


def _t3():
    s = cadena(20, 30, [('Viena|1815', C3), ('1820', C4), ('1830', C4), ('1848', C5)], None, 100, 50, 24, 13)
    s += caja(20, 110, 230, 90, 'Restauración', ['vuelven los reyes absolutos', 'equilibrio entre potencias'], C3, 12)
    s += caja(270, 110, 230, 90, 'Nacionalismo', ['unificación de Italia (1870)', 'unificación de Alemania (1871)'], C5, 12)
    return lienzo(520, 215, s, 'Restauración y revoluciones')


def _t5():
    s = persona(70, 60, C4, 1.1, 'arriba') + persona(130, 60, C5, 1.1, 'arriba') + persona(190, 60, C2, 1.1, 'arriba')
    s += R(50, 20, 160, 26, FG, AM, .3, 4, 2) + T(130, 38, '8 horas', FG, 14, 'middle', True)
    s += caja(250, 20, 250, 170, 'Movimiento obrero', ['ludismo: romper máquinas', 'sindicatos y huelgas', 'socialismo (Marx)', 'anarquismo (Bakunin)', 'logros: jornada, seguridad', 'y voto']
              , C5, 12)
    return lienzo(520, 210, s, 'Trabajadores organizados')


def _t11():
    s = cadena(20, 30, [('Muro de|Berlín 1989', C5), ('fin URSS|1991', C4), ('Maastricht|1992', C2), ('euro|2002', C6)], None, 105, 50, 22, 12)
    s += globo(110, 150, 44, C2) + T(110, 214, 'globalización', C2, 12, 'middle', True)
    s += caja(200, 105, 300, 95, 'Unión Europea', ['España entra en 1986', 'mercado único y libre circulación', 'Parlamento elegido por la ciudadanía'], C3, 12)
    return lienzo(520, 225, s, 'Un mundo nuevo')


D = {1: G4[1], 2: G4[2], 3: ('Restauración', _t3(), 'Tras Napoleón vuelven los reyes, pero las revoluciones y los nacionalismos crecen.'),
     4: G4[4], 5: ('Obreros', _t5(), 'Los trabajadores se unieron para conseguir derechos.'), 6: G4[5], 7: G4[7], 8: G4[8], 9: G4[10], 10: G4[11],
     11: ('Globalización', _t11(), 'El fin de la Guerra Fría abrió la etapa de la globalización y la UE.'), 12: V3[11]}
