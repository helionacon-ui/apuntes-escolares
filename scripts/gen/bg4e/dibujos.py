import math
from dib import *


def _t1():
    s = cadena(15, 30, ['Observar', 'Hipótesis', 'Experimento', 'Resultados', 'Conclusión'], None, 88, 46, 14, 12)
    s += caja(20, 100, 230, 90, 'Variables', ['independiente: la que cambio', 'dependiente: la que mido', 'controladas: iguales'], C3, 12)
    s += vaso(300, 130, 50, 52, .5, C2) + vaso(380, 130, 50, 52, .5, C2) + hoja(325, 126, .5) + hoja(405, 126, .5)
    s += T(325, 200, 'con sal', C4, 12, 'middle', True) + T(405, 200, 'control', MU, 12, 'middle', True)
    return lienzo(520, 210, s, 'El método científico')


def _t2():
    s = R(30, 60, 110, 60, C2, C2, .12, 30) + ''.join(C(60 + k * 18, 90, 3, FG, FG) for k in range(3)) + P('M90 80q10 8 0 20', FG, 1.6) + T(85, 145, 'procariota', C2, 13, 'middle', True) + T(85, 164, 'sin núcleo', MU, 12, 'middle', True)
    s += celula(260, 90, 70, 50, C6, False) + T(260, 164, 'eucariota animal', C6, 13, 'middle', True)
    s += celula(430, 90, 70, 50, C6, True) + T(430, 164, 'eucariota vegetal', C6, 13, 'middle', True)
    s += T(260, 196, 'núcleo · mitocondrias · (cloroplastos y pared en vegetales)', MU, 12, 'middle', True)
    return lienzo(520, 210, s, 'Tipos de células')


def _t3():
    s = C(60, 70, 30, AC, AC, .12) + L(48, 60, 72, 80, C4, 4) + L(72, 60, 48, 80, C4, 4)
    s += flecha(96, 70, 140, 50, MU, 2) + flecha(96, 70, 140, 100, MU, 2)
    s += C(170, 45, 24, AC, AC, .12) + C(170, 110, 24, AC, AC, .12) + T(170, 160, 'mitosis: 2 células', AC, 13, 'middle', True) + T(170, 178, 'iguales (2n)', AC, 12, 'middle', True)
    s += C(310, 90, 30, C3, C3, .12)
    for k in range(4):
        s += C(400 + (k % 2) * 60, 50 + (k // 2) * 70, 20, C3, C3, .12)
    s += flecha(342, 90, 376, 90, MU, 2) + T(430, 178, 'meiosis: 4 células (n)', C3, 13, 'middle', True)
    return lienzo(520, 195, s, 'Mitosis y meiosis')


def _t4():
    s = ''
    for k in range(13):
        y = 24 + k * 12.5
        s += L(110 - 36 * math.sin(k * .7), y, 110 + 36 * math.sin(k * .7), y, COLS[k % 4], 2.4)
    s += curva([(110 - 36 * math.sin(k * .35), 24 + k * 6.25) for k in range(25)], AC, 3) + curva([(110 + 36 * math.sin(k * .35), 24 + k * 6.25) for k in range(25)], C4, 3)
    s += T(110, 196, 'ADN: doble hélice', FG, 13, 'middle', True)
    s += cadena(210, 70, [('ADN', AC), ('ARN', C4), ('proteína', C6)], None, 80, 46, 24, 14)
    s += T(240, 140, 'transcripción', MU, 12, 'middle', True) + T(350, 140, 'traducción', MU, 12, 'middle', True)
    return lienzo(520, 210, s, 'Del ADN a la proteína')


def _t5():
    s = T(110, 28, 'Aa × Aa', FG, 16, 'middle', True)
    s += ''.join(R(60 + i * 50, 50 + j * 50, 50, 50, MU, 'none', 1, 0, 1.6) for i in range(2) for j in range(2))
    for i, a in enumerate('Aa'):
        s += T(85 + i * 50, 45, a, AC, 14, 'middle', True) + T(48, 80 + i * 50, a, C4, 14, 'middle', True)
    for (i, j, t) in ((0, 0, 'AA'), (1, 0, 'Aa'), (0, 1, 'Aa'), (1, 1, 'aa')):
        s += T(85 + i * 50, 80 + j * 50, t, C6 if 'A' in t else C5, 15, 'middle', True)
    s += T(110, 180, '3 : 1 en el fenotipo', FG, 13, 'middle', True)
    s += caja(240, 40, 260, 110, 'Dominante y recesivo', ['A (dominante) tapa a a', 'solo aa muestra', 'el carácter recesivo'], C3, 13)
    return lienzo(520, 200, s, 'Cuadro de Punnett')


def _t6():
    s = caja(20, 20, 150, 80, 'Sexo', ['XX · XY'], AC, 14) + caja(185, 20, 150, 80, 'Mutación', ['cambio en el ADN'], C4, 13) + caja(350, 20, 150, 80, 'Biotecnología', ['insulina, vacunas'], C6, 13)
    s += T(260, 130, 'daltonismo y hemofilia: ligados al cromosoma X', FG, 13, 'middle', True)
    s += T(260, 160, 'ADN recombinante: un gen humano dentro de una bacteria', MU, 13, 'middle', True)
    return lienzo(520, 180, s, 'Herencia, mutaciones y biotecnología')


def _t7():
    s = ''
    cols = [C2, C2, C4, C2, C4, C4]
    for g in range(3):
        for i in range(6):
            c = cols[(i + g * 2) % 6] if g < 2 else C4
            s += pajaro(40 + g * 170 + i * 22, 70 + (i % 2) * 20, 1.2, c)
        s += T(90 + g * 170, 140, ['generación 1', 'generación 10', 'generación 50'][g], MU, 12, 'middle', True)
        if g < 2:
            s += flecha(150 + g * 170, 80, 190 + g * 170, 80, MU, 2)
    s += T(260, 180, 'los mejor adaptados dejan más descendientes', FG, 13, 'middle', True)
    return lienzo(520, 195, s, 'Selección natural')


def _t8():
    s = ''
    capas = [('Cenozoico', C6), ('Mesozoico', C4), ('Paleozoico', C2), ('Precámbrico', MU)]
    for k, (t, c) in enumerate(capas):
        s += R(30, 30 + k * 38, 220, 38, c, c, .2, 0, 1.6) + T(140, 54 + k * 38, t, c, 13, 'middle', True)
    s += T(260, 24, 'más moderno', MU, 11, 'start') + T(260, 190, 'más antiguo', MU, 11, 'start')
    s += caja(320, 30, 180, 130, 'Datar', ['superposición:', 'abajo = antes', 'fósiles guía', 'radiactividad'], C3, 12)
    return lienzo(520, 205, s, 'Estratos y tiempo geológico')


def _t9():
    s = C(120, 110, 90, C4, C4, .2) + C(120, 110, 84, C5, C5, .2) + C(120, 110, 46, AM, AM, .3) + C(120, 110, 22, C4, C4, .45)
    s += rotulo(120, 22, 260, 30, 'corteza (hasta 70 km)', C4) + rotulo(170, 70, 260, 70, 'manto', C5) + rotulo(150, 100, 260, 110, 'núcleo externo (líquido)', AM) + rotulo(130, 115, 260, 150, 'núcleo interno (sólido)', C4)
    s += T(380, 190, 'lo sabemos por las ondas sísmicas', MU, 12, 'middle', True)
    return lienzo(520, 205, s, 'Capas de la Tierra')


def _t10():
    s = R(20, 110, 220, 30, C4, C4, .25, 0) + R(260, 110, 240, 30, C4, C4, .25, 0)
    s += flecha(120, 100, 60, 100, AC, 2.4) + flecha(380, 100, 440, 100, AC, 2.4) + P('M240 140q10 -40 20 0', C5, 3, C5, .4)
    s += T(130, 60, 'dorsal: se separan', AC, 13, 'middle', True) + T(250, 170, 'aquí sale magma y nace corteza', MU, 12, 'middle', True)
    s += T(390, 60, 'las placas avanzan cm/año', C2, 13, 'middle', True)
    return lienzo(520, 190, s, 'Tectónica de placas')


def _t11():
    s = montana(30, 160, 140, 100) + nube(140, 30, .8, GR, True) + flecha(170, 120, 260, 150, C2, 2.4, 'agua')
    s += P('M260 160q60 -10 120 0', C2, 3) + T(320, 185, 'sedimentos', C4, 12, 'middle', True)
    s += caja(380, 20, 120, 120, 'Riesgos', ['terremotos', '(Lorca 2011)', 'DANA', 'inundaciones'], C5, 12)
    return lienzo(520, 200, s, 'Modelado del relieve y riesgos')


def _t12():
    s = cadena(20, 30, [('Sol', AM), ('posidonia', C6), ('pez', C2), ('delfín', AC)], None, 100, 44, 22, 13)
    s += grafico_barras(30, 100, 200, 90, [100, 10, 1], ['prod.', 'cons. 1', 'cons. 2'], [C6, C2, AC], 100)
    s += T(390, 208, 'solo ~10 % pasa al siguiente nivel', MU, 12, 'middle', True)
    s += caja(280, 100, 220, 90, 'Mar Menor', ['exceso de nutrientes', '→ eutrofización'], C5, 13)
    return lienzo(520, 215, s, 'Energía en el ecosistema')


D = {
    1: ('Investigar', _t1(), 'Se cambia solo una variable y se compara con un control.'),
    2: ('Células', _t2(), 'Procariotas sin núcleo; eucariotas con núcleo y orgánulos.'),
    3: ('Dividirse', _t3(), 'Mitosis para crecer y reparar; meiosis para formar gametos.'),
    4: ('Genes', _t4(), 'El ADN se copia en ARN y el ARN se traduce en proteína.'),
    5: ('Mendel', _t5(), 'Con el cuadro de Punnett se predicen las proporciones.'),
    6: ('Genética humana', _t6(), 'Algunos rasgos viajan en el cromosoma X; la biotecnología usa genes como herramienta.'),
    7: ('Evolución', _t7(), 'Generación tras generación, el rasgo ventajoso se hace frecuente.'),
    8: ('Historia de la Tierra', _t8(), 'Los estratos de abajo son, en general, los más antiguos.'),
    9: ('Interior terrestre', _t9(), 'Capas deducidas por cómo viajan las ondas de los terremotos.'),
    10: ('Placas', _t10(), 'En las dorsales se separan; en otras zonas chocan o rozan.'),
    11: ('Relieve y riesgos', _t11(), 'El agua desgasta, transporta y deposita; la Región de Murcia conoce bien los riesgos.'),
    12: ('Ecosistemas', _t12(), 'La energía se pierde en cada nivel; por eso hay menos depredadores que plantas.'),
}
