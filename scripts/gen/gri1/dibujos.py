from dib import *
from lat4e.dibujos import D as L4


def _tabla(filas, titulo, c=C2):
    s = T(260, 26, titulo, c, 15, 'middle', True)
    for i, fila in enumerate(filas):
        for j, celda in enumerate(fila):
            x, y = 40 + j * 150, 40 + i * 34
            s += R(x, y, 140, 30, c, c if i == 0 else 'none', .15, 4, 1.4) + T(x + 70, y + 20, celda, FG if i else c, 13, 'middle', i == 0)
    return s


def _t1():
    s = ''
    for k, (g, l) in enumerate([('Α α', 'a'), ('Β β', 'b'), ('Γ γ', 'g'), ('Δ δ', 'd'), ('Λ λ', 'l'), ('Π π', 'p'), ('Σ σ', 's'), ('Ω ω', 'o larga')]):
        x, y = 30 + (k % 4) * 120, 30 + (k // 4) * 80
        s += R(x, y, 100, 60, C2, C2, .1, 8, 2) + T(x + 50, y + 30, g, C2, 22, 'middle', True) + T(x + 50, y + 50, l, MU, 12, 'middle')
    s += T(260, 200, 'alfabeto: de alfa y beta, las dos primeras letras', AC, 13, 'middle', True)
    return lienzo(520, 215, s, 'El alfabeto griego')


def _t2():
    s = cadena(20, 40, [('micénico', GR), ('dialectos|jonio, ático…', C4), ('koiné', C2), ('griego|moderno', C6)], None, 105, 54, 22, 12)
    s += caja(20, 120, 480, 70, 'Transcribir', ['φ → f · χ → c, qu · θ → t · υ → y · -ος → -o (λόγος → logos)'], C3, 12)
    return lienzo(520, 210, s, 'Historia del griego')


def _t3():
    return lienzo(520, 200, _tabla([['caso', '1.ª (fem.)', '2.ª (masc.)'], ['nominativo', 'ἡ χώρα', 'ὁ λόγος'], ['acusativo', 'τὴν χώραν', 'τὸν λόγον'], ['genitivo', 'τῆς χώρας', 'τοῦ λόγου']], 'Artículo + nombre'), 'Declinaciones')


def _t4():
    s = cadena(30, 40, [('ὁ', C2), ('καλὸς', C4), ('ἵππος', C6)], None, 120, 54, 40, 18)
    s += T(260, 130, 'el caballo hermoso: mismo género, número y caso', AC, 13, 'middle', True)
    s += T(260, 160, 'artículo + adjetivo + nombre concuerdan', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'Concordancia')


def _t5():
    return lienzo(520, 200, _tabla([['persona', 'λύω (desatar)', 'εἰμί (ser)'], ['1.ª sing.', 'λύ-ω', 'εἰμί'], ['2.ª sing.', 'λύ-εις', 'εἶ'], ['3.ª sing.', 'λύ-ει', 'ἐστί(ν)']], 'Presente activo', C4), 'El verbo')


def _t6():
    s = cadena(20, 50, [('ἔ-λυ-ον|imperfecto', C2), ('λύ-σ-ω|futuro', C4), ('ἔ-λυ-σ-α|aoristo', C6)], None, 140, 56, 30, 13)
    s += T(260, 150, 'aumento ἐ- = pasado · sigma σ = futuro y aoristo', AC, 13, 'middle', True)
    return lienzo(520, 180, s, 'Tiempos del verbo')


def _t7():
    s = cadena(30, 40, [('φύλαξ|nominativo', C5), ('φύλακ-ος|genitivo', C2)], None, 150, 56, 50, 13)
    s += T(260, 140, 'el tema se ve en el genitivo: quita -ος', AC, 14, 'middle', True)
    s += T(260, 168, 'φύλαξ = guardián', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'Tercera declinación')


def _t8():
    return lienzo(520, 200, _tabla([['', 'singular', 'plural'], ['yo / nosotros', 'ἐγώ', 'ἡμεῖς'], ['tú / vosotros', 'σύ', 'ὑμεῖς'], ['este', 'οὗτος', 'οὗτοι']], 'Pronombres', C6), 'Pronombres')


def _t9():
    s = cadena(20, 30, ['sujeto|nominativo', 'verbo', 'CD|acusativo'], None, 140, 54, 30, 13)
    s += caja(20, 110, 230, 80, 'Preposiciones', ['ἐν + dativo: en', 'εἰς + acusativo: hacia'], C3, 12)
    s += caja(270, 110, 230, 80, 'Traducir', ['verbo → sujeto → CD', '→ complementos'], C6, 12)
    return lienzo(520, 210, s, 'Sintaxis de los casos')


def _t10():
    s = cadena(30, 40, [('τῆλε|lejos', C2), ('φωνή|voz', C4)], None, 120, 56, 30, 13)
    s += flecha(310, 68, 350, 68, AC, 2.6) + etiqueta(430, 68, 'teléfono', AC, 15)
    s += caja(30, 120, 460, 70, 'Raíces griegas', ['bio- vida · geo- tierra · -logía estudio · demo- pueblo · -cracia poder'], C3, 12)
    return lienzo(520, 205, s, 'Helenismos')


def _t11():
    s = caja(20, 30, 230, 150, 'Atenas', ['democracia (s. V a. C.)', 'asamblea de ciudadanos', 'filosofía y teatro', 'Acrópolis'], C2, 12)
    s += caja(270, 30, 230, 150, 'Esparta', ['dos reyes', 'educación militar', 'ciudadanos soldados'], C5, 12)
    return lienzo(520, 200, s, 'Dos modelos de pólis')


def _t12():
    s = columna(60, 60, 110, 36, MU) + columna(120, 60, 110, 36, MU) + columna(180, 60, 110, 36, MU) + PG([(40, 60), (220, 60), (130, 25)], MU, 'none', 1, 2.4)
    s += caja(260, 20, 240, 170, 'Legado griego', ['dioses del Olimpo: Zeus, Atenea…', 'épica: Homero', 'teatro: tragedia y comedia', 'cerámica griega hallada', 'en la Región de Murcia'], C3, 12)
    return lienzo(520, 210, s, 'Religión y legado')


D = {1: ('Alfabeto', _t1(), 'Muchas letras griegas se parecen a las nuestras.'), 2: ('Historia', _t2(), 'Del micénico al griego de hoy.'),
     3: ('Casos', _t3(), 'El artículo ayuda a reconocer el caso.'), 4: ('Concordancia', _t4(), 'Artículo, adjetivo y nombre concuerdan.'),
     5: ('Verbo', _t5(), 'La terminación indica la persona.'), 6: ('Pasado y futuro', _t6(), 'El aumento marca el pasado; la sigma, futuro y aoristo.'),
     7: ('Tercera', _t7(), 'El genitivo descubre el tema.'), 8: ('Pronombres', _t8(), 'Pronombres personales y demostrativos.'),
     9: ('Sintaxis', _t9(), 'Cada caso cumple una función.'), 10: ('Léxico', _t10(), 'Muchas palabras nuevas se forman con raíces griegas.'),
     11: ('La pólis', _t11(), 'Atenas y Esparta, dos formas de ciudad.'), 12: ('Legado', _t12(), 'Arte, mitos y teatro que siguen vivos.')}
