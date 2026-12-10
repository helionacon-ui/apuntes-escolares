from dib import *


def _t1():
    s = ''
    for k, (p, v) in enumerate([('je', 'parle'), ('tu', 'parles'), ('il/elle', 'parle'), ('nous', 'parlons'), ('vous', 'parlez'), ('ils', 'parlent')]):
        x = 30 + (k % 3) * 160
        y = 30 + (k // 3) * 56
        s += R(x, y, 140, 44, COLS[k], COLS[k], .14, 8) + T(x + 70, y + 28, f'{p} {v}', COLS[k], 14, 'middle', True)
    s += T(260, 160, 'négation: je ne parle pas', C5, 15, 'middle', True) + T(260, 186, 'el sujeto es obligatorio', MU, 12, 'middle', True)
    return lienzo(520, 200, s, 'Presente y negación')


def _t2():
    s = cadena(20, 40, [('avoir / être', AC), ('+ participe', C4), ("j'ai mangé", C6)], None, 140, 46, 30, 14)
    s += T(260, 130, 'con être: aller, venir, partir… (concuerda)', FG, 13, 'middle', True) + T(260, 158, 'elle est allée', C3, 14, 'middle', True)
    return lienzo(520, 180, s, 'Passé composé')


def _t3():
    s = L(30, 100, 490, 100, FG, 2.4, flecha=True) + R(80, 86, 300, 28, C2, C2, .2, 4) + T(200, 78, "il pleuvait (imparfait: escenario)", C2, 13, 'middle', True)
    s += L(340, 84, 340, 130, C4, 3) + T(340, 150, 'je suis sorti (passé composé: acción)', C4, 13, 'middle', True)
    return lienzo(520, 175, s, 'Imparfait y passé composé')


def _t4():
    s = caja(20, 30, 230, 90, 'Futur proche', ['aller + infinitif', 'je vais manger'], AC, 13) + caja(270, 30, 230, 90, 'Futur simple', ['infinitif + -ai, -as…', 'je mangerai'], C6, 13)
    s += T(260, 160, 'demain, la semaine prochaine, dans deux ans', MU, 13, 'middle', True)
    return lienzo(520, 180, s, 'El futuro')


def _t5():
    s = vaso(40, 50, 60, 80, .7, C2) + T(70, 160, "de l'eau", C2, 14, 'middle', True)
    s += manzana(200, 90, 1.2) + T(200, 160, 'une pomme', C5, 14, 'middle', True)
    s += caja(290, 30, 210, 120, 'Cantidad', ['beaucoup de', 'un peu de', 'un kilo de'], C4, 13)
    return lienzo(520, 180, s, 'Partitivos y cantidades')


def _t6():
    s = T(130, 50, 'un chat noir', AC, 16, 'middle', True) + T(130, 80, 'une voiture noire', C5, 16, 'middle', True)
    s += grafico_barras(260, 20, 240, 120, [3, 5, 8], ['grand', 'plus grand', 'le plus grand'], [C2, AC, C4], 8)
    s += T(130, 130, 'plus … que · moins … que', FG, 13, 'middle', True)
    return lienzo(520, 175, s, 'Describir y comparar')


def _t7():
    s = caja(20, 20, 150, 80, 'COD', ['le, la, les'], AC, 14) + caja(185, 20, 150, 80, 'COI', ['lui, leur'], C4, 14) + caja(350, 20, 150, 80, 'y / en', ['lugar · cantidad'], C6, 13)
    s += T(260, 136, 'Je le vois. · Je lui parle. · J’y vais. · J’en veux.', FG, 13, 'middle', True)
    s += T(260, 164, 'van delante del verbo', MU, 13, 'middle', True)
    return lienzo(520, 180, s, 'Pronombres complemento')


def _t8():
    s = bocadillo(20, 20, 220, 44, 'Tu viens ?', AC, 15) + bocadillo(270, 20, 230, 44, 'Est-ce que tu viens ?', C4, 14)
    s += lineas(140, 110, ['qui ? quoi ? où ?', 'quand ? comment ?', 'pourquoi ?'], C6, 14, 'middle', 22, True)
    s += caja(280, 90, 220, 80, 'Conectores', ['et, mais, parce que'], C3, 13)
    return lienzo(520, 185, s, 'Preguntar y enlazar')


def _t9():
    s = caja(20, 20, 150, 90, 'tu', ['Écoute !'], AC, 15) + caja(185, 20, 150, 90, 'nous', ['Écoutons !'], C4, 15) + caja(350, 20, 150, 90, 'vous', ['Écoutez !'], C6, 15)
    s += T(260, 146, 'cortesía: Pourriez-vous… ? · Je voudrais…', FG, 13, 'middle', True)
    s += T(260, 172, 'consejo: Tu devrais…', MU, 13, 'middle', True)
    return lienzo(520, 185, s, 'Imperativo y cortesía')


def _t10():
    s = R(30, 30, 200, 50, C3, C3, .12, 8) + T(130, 62, 'beaucoup', C3, 20, 'middle', True) + T(130, 100, '[bo-ku]: letras mudas', MU, 13, 'middle', True)
    s += caja(270, 20, 230, 110, 'Faux amis', ['la carte = el mapa', 'le cuisinier ≠ cocina', 'la boutique = tienda'], C5, 12)
    s += T(130, 150, '70 soixante-dix · 80 quatre-vingts', FG, 13, 'middle', True)
    return lienzo(520, 175, s, 'Sonidos, números y falsos amigos')


def _t11():
    s = globo(100, 100, 70) + ''.join(C(70 + dx, 80 + dy, 6, C4, C4) for dx, dy in ((0, 0), (40, 20), (20, 50), (-20, 30)))
    s += caja(200, 20, 300, 120, 'Francofonía', ['Francia, Bélgica, Suiza, Canadá', 'Senegal, Marruecos…', 'más de 300 millones de hablantes'], C2, 12)
    s += T(350, 170, 'la vie quotidienne: la boulangerie, le marché', MU, 12, 'middle', True)
    return lienzo(520, 190, s, 'La francofonía')


def _t12():
    s = sobre(30, 50, 90, 56, AC) + T(75, 130, 'message', AC, 13, 'middle', True)
    s += cadena(160, 40, ['Idées', 'Plan', 'Écrire', 'Relire'], None, 76, 46, 14, 13)
    s += T(330, 140, "D'abord… Ensuite… Enfin…", C4, 14, 'middle', True) + T(330, 166, 'À mon avis…', C6, 14, 'middle', True)
    return lienzo(520, 185, s, 'Escribir en francés')


D = {
    1: ('El presente', _t1(), 'Muchas terminaciones suenan igual; la negación rodea al verbo.'),
    2: ('Passé composé', _t2(), 'Auxiliar + participio; con être, el participio concuerda.'),
    3: ('Contar el pasado', _t3(), 'El imparfait pinta el fondo; el passé composé cuenta lo que ocurrió.'),
    4: ('El futuro', _t4(), 'Futur proche para lo inmediato; futur simple para lo demás.'),
    5: ('Artículos', _t5(), 'Para cantidades no contadas se usa el partitivo.'),
    6: ('Describir', _t6(), 'El adjetivo concuerda; se compara con plus, moins y aussi.'),
    7: ('Pronombres', _t7(), 'Sustituyen al complemento y van delante del verbo.'),
    8: ('Preguntar', _t8(), 'Entonación, est-ce que o palabra interrogativa.'),
    9: ('Dar instrucciones', _t9(), 'Imperativo sin sujeto; la cortesía suaviza.'),
    10: ('Sonidos', _t10(), 'Se escriben más letras de las que se pronuncian.'),
    11: ('Francofonía', _t11(), 'El francés se habla en los cinco continentes.'),
    12: ('Escribir', _t12(), 'Ordena tus ideas con conectores sencillos.'),
}
