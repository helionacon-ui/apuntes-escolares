from dib import *
from gh1e.dibujos import D as G1
from gh2e.dibujos import D as G2
from gh3e.dibujos import D as G3


def _t1():
    s = cadena(20, 30, [('identificar', C2), ('describir', C4), ('analizar', C6), ('interpretar', C3)], None, 105, 46, 22, 13)
    s += caja(20, 100, 480, 90, 'Comentar una obra', ['autor, estilo y fecha · materiales y técnica · composición · función y significado'], C3, 12)
    return lienzo(520, 210, s, 'El lenguaje del arte')


def _t3():
    s = arco(40, 60, 70, 110, MU) + arco(120, 60, 70, 110, MU) + arco(200, 60, 70, 110, MU) + L(30, 60, 280, 60, MU, 3)
    s += T(155, 200, 'arco de medio punto', MU, 12, 'middle', True)
    s += caja(310, 20, 190, 170, 'Arte romano', ['arco y bóveda', 'hormigón', 'teatro, anfiteatro,', 'acueducto', 'Teatro Romano', 'de Cartagena'], C3, 12)
    return lienzo(520, 210, s, 'Arte romano')


def _t4():
    s = caja(20, 20, 150, 170, 'Paleocristiano', ['basílica', 'catacumbas'], C2, 12)
    s += caja(185, 20, 150, 170, 'Bizantino', ['cúpula', 'mosaicos dorados', 'Santa Sofía'], AM, 12)
    s += caja(350, 20, 150, 170, 'Islámico', ['arco de herradura', 'decoración geométrica', 'Mezquita de', 'Córdoba'], C6, 12)
    return lienzo(520, 210, s, 'Tres artes')


def _t8():
    s = persona(80, 40, C4, 1.6) + T(80, 200, 'figuras alargadas', C4, 12, 'middle', True)
    s += caja(170, 20, 330, 170, 'Renacimiento en España', ['plateresco y estilo herreriano', '(El Escorial)', 'El Greco: figuras alargadas,', 'colores fríos, luz espiritual', 'Toledo'], C3, 12)
    return lienzo(520, 215, s, 'El Greco')


def _t10():
    s = cadena(20, 30, [('Neoclasicismo', C2), ('Goya', C5), ('Romanticismo', C3), ('Realismo', GR)], None, 105, 46, 22, 12)
    s += caja(20, 100, 480, 90, 'Goya (1746-1828)', ['retratos de corte · grabados críticos · Pinturas negras: abre el camino al arte moderno'], C5, 12)
    return lienzo(520, 210, s, 'De Goya al Realismo')


def _t11():
    s = sol(70, 70, 26, AM)
    for k in range(5):
        s += P(f'M20 {130 + k * 14} q20 -8 40 0 t40 0 t40 0 t40 0', C2, 3)
    s += T(100, 210, 'pincelada suelta, luz al aire libre', C2, 12, 'middle', True)
    s += caja(220, 20, 280, 170, 'Fin del siglo XIX', ['Impresionismo: Monet', 'arquitectura del hierro:', 'torre Eiffel', 'Modernismo: Gaudí;', 'Casa Cervantes (Cartagena)'], C3, 12)
    return lienzo(520, 225, s, 'Impresionismo y Modernismo')


def _t12():
    s = R(30, 30, 60, 60, C5, C5, .4, 0, 2) + C(130, 70, 30, AM, AM, .4) + PG([(60, 180), (110, 110), (160, 180)], C2, C2, .4)
    s += R(170, 120, 40, 60, AC, AC, .4, 0, 2) + T(120, 205, 'formas y colores puros', FG, 12, 'middle', True)
    s += caja(240, 20, 260, 170, 'Vanguardias', ['fauvismo · cubismo (Picasso)', 'expresionismo · surrealismo', 'abstracción', 'desde 1945: pop art,', 'arte conceptual'], C3, 12)
    return lienzo(520, 220, s, 'Las vanguardias')


D = {1: ('Comentario', _t1(), 'Cuatro pasos para comentar una obra.'), 2: G1[12], 3: ('Roma', _t3(), 'El arco y la bóveda permiten grandes obras.'),
     4: ('Tres artes', _t4(), 'Basílicas, cúpulas y arcos de herradura.'), 5: G2[10], 6: G2[11], 7: G3[7],
     8: ('El Greco', _t8(), 'Figuras alargadas y luz espiritual.'), 9: G3[12], 10: ('Goya', _t10(), 'Goya une la Ilustración y el arte moderno.'),
     11: ('Impresionismo', _t11(), 'Pintar la luz y el instante.'), 12: ('Vanguardias', _t12(), 'El arte del siglo XX rompe las reglas.')}
