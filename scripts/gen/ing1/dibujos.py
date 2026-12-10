from dib import *
from ing4e.dibujos import D as I4


def _t11():
    s = caja(20, 20, 150, 120, 'verb + -ing', ['enjoy reading', 'avoid going', 'finish doing'], C2, 12)
    s += caja(185, 20, 150, 120, 'verb + to', ['decide to go', 'want to stay', 'hope to win'], C4, 12)
    s += caja(350, 20, 150, 120, 'phrasal verbs', ['give up: rendirse', 'look after: cuidar', 'find out: descubrir'], C6, 12)
    s += cadena(30, 160, ['First', 'However', 'Moreover', 'In conclusion'], None, 100, 40, 22, 13)
    return lienzo(520, 215, s, 'Use of English')


D = {1: I4[1], 2: I4[2], 3: I4[4], 4: I4[11], 5: I4[5], 6: I4[6], 7: I4[7], 8: I4[8], 9: I4[9], 10: I4[10],
     11: ('Gerundios y conectores', _t11(), 'Unos verbos piden -ing, otros to; los conectores ordenan el texto.'), 12: I4[12]}
