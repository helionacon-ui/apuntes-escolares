from dib import *
from bg4e.dibujos import D as B4
from bg3e.dibujos import D as B3
from bg1e.dibujos import D as B1


def _t3():
    s = cadena(20, 30, [('actividad|humana', C4), ('impacto', C5), ('medida|correctora', C6)], None, 140, 52, 30, 13)
    s += caja(20, 110, 230, 90, 'Huella ecológica', ['superficie que necesitamos', 'para vivir como vivimos'], C2, 12)
    s += caja(270, 110, 230, 90, 'Sostenibilidad', ['usar sin agotar', 'reducir · reutilizar · reciclar'], C6, 12)
    return lienzo(520, 215, s, 'Impactos y soluciones')


D = {1: B4[1], 2: B4[12], 3: ('Impactos', _t3(), 'Cada impacto pide una medida para corregirlo.'),
     4: B4[8], 5: B4[9], 6: B4[10], 7: B1[3], 8: B4[11], 9: B3[4], 10: B3[7], 11: B1[8], 12: B1[7]}
