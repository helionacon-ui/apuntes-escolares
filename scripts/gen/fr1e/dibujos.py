from dib import *
from fr4e.dibujos import D as D4


def _t1():
    s = persona(60, 50, AC, 1, 'saluda') + bocadillo(90, 16, 200, 40, 'Bonjour ! Je m’appelle Ana.', AC, 13)
    s += caja(20, 120, 230, 70, 'être', ['je suis · tu es · il est'], C4, 13) + caja(270, 120, 230, 70, 'avoir', ["j'ai · tu as · il a"], C6, 13)
    s += T(400, 80, "J'ai douze ans.", C6, 14, 'middle', True)
    return lienzo(520, 200, s, 'Presentarse')


def _t6():
    s = casa(30, 60, 140, 110, C4) + T(100, 196, 'ma maison', C4, 13, 'middle', True)
    s += persona(240, 50, AC, .9) + persona(290, 50, C5, .9) + persona(265, 100, C6, .6) + T(265, 196, 'ma famille', C5, 13, 'middle', True)
    s += caja(350, 30, 150, 140, 'Ma ville', ['la plage', 'le port', 'le marché', 'la gare'], C2, 12)
    return lienzo(520, 210, s, 'Familia, casa y ciudad')


D = {
    1: ('Presentarse', _t1(), 'Être y avoir son los dos verbos que más usarás.'),
    2: D4[1],
    3: D4[5],
    4: D4[6],
    5: D4[8],
    6: ('Mi entorno', _t6(), 'Casa, familia y ciudad: vocabulario de todos los días.'),
    7: D4[9],
    8: D4[4],
    9: D4[2],
    10: D4[10],
    11: D4[11],
    12: D4[12],
}
