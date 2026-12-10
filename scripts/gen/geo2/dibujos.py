from dib import *
from gh1e.dibujos import D as G1
from gh3e.dibujos import D as G3
from bg4e.dibujos import D as B4


def _t1():
    s = mapa_esp(30, 30, 1, C2, True)
    s += caja(270, 20, 230, 170, 'Organización', ['17 comunidades autónomas', '2 ciudades autónomas', '50 provincias', 'municipios', 'en la UE desde 1986'], C3, 12)
    return lienzo(520, 210, s, 'Organización territorial')


def _t4():
    s = T(260, 24, 'tres vertientes', FG, 13, 'middle', True) + etiqueta(90, 55, 'cantábrica', C2, 14) + etiqueta(260, 55, 'atlántica', C4, 14) + etiqueta(430, 55, 'mediterránea', C6, 14)
    s += caja(20, 100, 230, 90, 'Segura', ['río corto e irregular', 'trasvase Tajo-Segura'], C2, 12)
    s += caja(270, 100, 230, 90, 'Gestión del agua', ['embalses · desaladoras', 'regadío por goteo'], C6, 12)
    return lienzo(520, 210, s, 'Las aguas')


def _t5():
    s = arbol(60, 130, 1, C6) + arbol(110, 140, .8, C6) + T(90, 200, 'bosque', C6, 12, 'middle', True)
    s += caja(170, 20, 330, 170, 'Paisajes vegetales', ['atlántico: hayas y robles', 'mediterráneo: encina, pino', 'y matorral', 'Murcia: matorral semiárido', 'y cornical'], C3, 12)
    return lienzo(520, 215, s, 'Vegetación')


def _t10():
    s = cadena(20, 30, [('secano', AM), ('regadío', C2), ('ganadería', C4), ('pesca', C6)], None, 105, 46, 22, 13)
    s += caja(20, 100, 480, 90, 'Campo de Cartagena y Vega del Segura', ['huerta y regadío intensivo · exportación de frutas y hortalizas · despoblación del interior'], C3, 12)
    return lienzo(520, 210, s, 'Espacios rurales')


D = {1: ('Territorio', _t1(), 'España se organiza en comunidades, provincias y municipios.'), 2: G1[2], 3: G1[3],
     4: ('Aguas', _t4(), 'Tres vertientes; el Segura es corto e irregular.'), 5: ('Vegetación', _t5(), 'El clima decide la vegetación.'),
     6: B4[11], 7: G3[1], 8: G3[2], 9: G3[3], 10: ('Rural', _t10(), 'Del secano al regadío intensivo.'), 11: G3[5], 12: G3[6]}
