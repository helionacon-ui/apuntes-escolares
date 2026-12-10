from dib import *
from gh1e.dibujos import D as G1
from gh2e.dibujos import D as G2
from gh3e.dibujos import D as G3
from gh4e.dibujos import D as G4


def _t4():
    s = cadena(20, 30, [('1700|Felipe V', C4), ('Nueva|Planta', C3), ('Carlos III|reformas', C6)], None, 140, 54, 30, 13)
    s += caja(20, 110, 480, 80, 'Despotismo ilustrado', ['«todo para el pueblo, pero sin el pueblo» · Arsenal de Cartagena (s. XVIII)'], C2, 12)
    return lienzo(520, 210, s, 'El siglo XVIII')


def _t5():
    s = cadena(20, 30, [('1808|guerra', C5), ('1812|Cádiz', C2), ('1814|absolutismo', GR), ('1820|Trienio', C6)], None, 105, 54, 22, 12)
    s += caja(20, 110, 480, 80, 'Constitución de 1812', ['soberanía nacional · división de poderes · Fernando VII la anula en 1814'], C3, 12)
    return lienzo(520, 210, s, 'Crisis del Antiguo Régimen')


def _t10():
    s = mapa_esp(30, 30, 1, GR, True) + T(130, 200, '1936-1939', C5, 14, 'middle', True)
    s += caja(270, 20, 230, 170, 'Guerra Civil', ['golpe de Estado (julio 1936)', 'bando republicano y', 'bando sublevado', 'Cartagena: base de', 'la flota republicana'], C5, 12)
    return lienzo(520, 215, s, 'La Guerra Civil')


def _t11():
    s = cadena(20, 30, [('1939-1959|autarquía', GR), ('1959|Plan de|Estabilización', C2), ('años 60|desarrollismo', C6), ('1975|muerte|de Franco', C5)], None, 105, 62, 22, 11)
    s += caja(20, 115, 480, 75, 'Franquismo', ['dictadura · sin partidos ni elecciones libres · censura · represión'], C3, 12)
    return lienzo(520, 210, s, 'El franquismo')


D = {1: G1[11], 2: G2[4], 3: G3[10], 4: ('Siglo XVIII', _t4(), 'Los Borbones centralizan y reforman.'), 5: ('1808-1833', _t5(), 'Guerra, Constitución y vuelta al absolutismo.'),
     6: G4[3], 7: G4[6], 8: G4[4], 9: G4[9], 10: ('Guerra Civil', _t10(), 'Tres años de guerra que dividieron el país.'),
     11: ('Franquismo', _t11(), 'De la autarquía al desarrollismo, siempre en dictadura.'), 12: G4[12]}
