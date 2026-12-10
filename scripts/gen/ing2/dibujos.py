from dib import *
from ing4e.dibujos import D as I4
from ing1.dibujos import D as I1


def _t1():
    s = cadena(20, 30, [('skim|idea general', C2), ('scan|datos', C4), ('read closely|detalle', C6)], None, 145, 56, 22, 13)
    s += caja(20, 110, 480, 80, 'True / False', ['copia la frase del texto que lo demuestra (la justificación)'], C3, 12)
    return lienzo(520, 210, s, 'Reading comprehension')


def _t2():
    s = cadena(30, 40, [('He started|two years ago', C2), ('He has been|… for two years', C4)], None, 190, 56, 40, 13)
    s += T(260, 140, 'mismo significado, otra estructura', AC, 14, 'middle', True) + T(260, 168, 'no copies: cambia las palabras', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'In your own words')


def _t12():
    s = sobre(40, 50, 140, 90, C2)
    s += caja(210, 20, 290, 170, 'Formal email', ['Dear Sir or Madam,', 'I am writing to…', 'I look forward to', 'hearing from you.', 'Yours faithfully,'], C3, 12)
    return lienzo(520, 210, s, 'Formal email')


D = {1: ('Reading', _t1(), 'Tres formas de leer según lo que buscas.'), 2: ('Paraphrase', _t2(), 'Decir lo mismo con otras palabras.'),
     3: I4[11], 4: I4[2], 5: I4[7], 6: I4[8], 7: I4[10], 8: I4[9], 9: I4[6], 10: I1[11], 11: I4[12],
     12: ('Formal writing', _t12(), 'Fórmulas fijas para empezar y terminar.')}
