from svgs import *
from ._fig import tabla, linea_tiempo


def figs():
    f1 = linea_tiempo([(1526, 'Garcilaso y Boscán: verso italiano', AC), (1543, 'obras de Garcilaso', C2), (1554, 'Lazarillo', C4), (1562, 'Santa Teresa', C5), (1578, 'Cántico espiritual', C6), (1583, 'fray Luis: De los nombres de Cristo', C3)],
                      1500, 1600, 'El siglo XVI')
    rows = [('Endecasílabo', '11 sílabas, de origen italiano', AC), ('Soneto', '14 endecasílabos: ABBA ABBA CDC DCD', C2), ('Lira', '7a 11B 7a 7b 11B (Garcilaso, fray Luis, san Juan)', C3),
            ('Carpe diem', 'disfruta de la juventud', C4), ('Beatus ille', 'elogio de la vida retirada', C5), ('Locus amoenus', 'naturaleza idealizada', C6)]
    f2 = tabla(rows, x2=130, size=12.5, label='Métrica y tópicos renacentistas')
    return [('Cronología', f1, 'La poesía italiana entra hacia 1526; el Lazarillo abre la novela picaresca.'),
            ('Formas y tópicos', f2, 'Tópicos de origen clásico (Horacio, Virgilio) renovados.')]


T = dict(
    n=9, id='renacimiento', titulo='El Renacimiento: poesía y Lazarillo', bloque='Educación literaria', saberes=['C3', 'C1'],
    objetivo='Explicar el Renacimiento y el humanismo, comentar la poesía de Garcilaso, fray Luis de León y san Juan de la Cruz, y analizar el Lazarillo de Tormes como origen de la novela picaresca.',
    flash=[
        'Renacimiento: antropocentrismo, imitación de los clásicos, idealización de la naturaleza y del amor.',
        'Garcilaso introduce con Boscán el endecasílabo y el soneto italianos.',
        'Fray Luis de León: ascética, «Vida retirada», tópico del beatus ille.',
        'San Juan de la Cruz: mística, «Noche oscura»: unión del alma con Dios como encuentro amoroso.',
        'Lazarillo de Tormes (1554): anónimo, autobiográfico, realista, crítica social; Lázaro sirve a varios amos.',
    ],
    cero=[
        'En el siglo XVI se vuelve a mirar a Grecia y Roma y el ser humano pasa al centro.',
        'La poesía española adopta formas italianas como el soneto.',
        'El Lazarillo cuenta la vida de un niño pobre que sobrevive engañando.',
    ],
    fondo=[
        ('Humanismo y Renacimiento', r'''<p>El Renacimiento llega a España con los Reyes Católicos y se desarrolla con Carlos I (primera mitad del siglo XVI, apertura a Europa) y Felipe II (segunda mitad, Contrarreforma y temas religiosos). Valores: confianza en el ser humano, ideal del <b>cortesano</b> (armas y letras), naturaleza armónica y amor platónico. Nebrija publica la primera gramática del castellano (1492).</p>'''),
        ('Garcilaso de la Vega', r'''<p>Soldado y poeta (h. 1501-1536), murió en combate. Su obra, breve, se publicó en 1543 junto a la de Boscán: sonetos, canciones, elegías y tres <b>églogas</b>, en las que pastores idealizados lloran el amor perdido. Su lenguaje es natural y elegante. En el soneto XXIII («En tanto que de rosa y azucena / se muestra la color en vuestro gesto») desarrolla el <b>carpe diem</b>: disfruta de la juventud antes de que el tiempo la marchite.</p>'''),
        ('Poesía religiosa', r'''<p><b>Fray Luis de León</b>, catedrático de Salamanca, encarcelado por la Inquisición, expresa en sus odas el deseo de paz y armonía: «¡Qué descansada vida / la del que huye el mundanal ruido!». <b>San Juan de la Cruz</b> describe en clave amorosa la unión mística del alma con Dios: en «Noche oscura» la amada sale de noche al encuentro del amado. <b>Santa Teresa de Jesús</b> escribe en prosa (<i>Libro de la vida</i>, <i>Las moradas</i>) con un estilo coloquial.</p>'''),
        ('El Lazarillo de Tormes', r'''<p>Publicado en 1554 sin nombre de autor, es una carta en primera persona en la que Lázaro explica a «Vuestra Merced» un «caso» (su deshonra matrimonial) contando su vida desde niño. Sirve a un <b>ciego</b> (aprende a engañar), un <b>clérigo</b> avaro, un <b>escudero</b> hambriento que aparenta honra, y otros amos. Su realismo, su crítica a la Iglesia y a la honra vacía y su estructura de viaje de amo en amo crean el modelo de la <b>novela picaresca</b>.</p>
<div class="box trap"><b>Cuidado</b> En el Lazarillo, el narrador adulto y el niño protagonista son la misma persona con distinta mirada: eso crea la ironía.</div>'''),
    ],
    reel='l1-t9-renacimiento', sim=('renacimiento', 'Fichas del Renacimiento', 'Elige un autor u obra: verás época, género, temas, forma y un verso o una frase para reconocerlo. Luego ponte a prueba.'),
    ejemplos=[
        dict(t='Tópico literario', enun='¿Qué tópico aparece en «coged de vuestra alegre primavera / el dulce fruto antes que el tiempo airado / cubra de nieve la hermosa cumbre» (Garcilaso)?',
             sol=r'''<p>La primavera es la juventud; la nieve en la cumbre, las canas. Invita a disfrutar antes de la vejez.</p><p class="sol-ok">Carpe diem.</p>'''),
        dict(t='Lira', enun='Mide y da la rima de: «¡Qué descansada vida / la del que huye el mundanal ruido, / y sigue la escondida / senda por donde han ido / los pocos sabios que en el mundo han sido!».',
             sol=r'''<p>7, 11, 7, 7, 11 sílabas; rimas -ida, -ido, -ida, -ido, -ido.</p><p class="sol-ok">Lira: 7a 11B 7a 7b 11B.</p>'''),
        dict(t='Los amos de Lázaro', enun='¿Qué aprende Lázaro con el ciego y qué crítica representa el escudero?',
             sol=r'''<p>Con el ciego, que lo golpea contra el toro de piedra de Salamanca, aprende que debe «avivar el ojo» y desconfiar. El escudero pasa hambre pero aparenta riqueza: crítica a la honra basada en las apariencias.</p><p class="sol-ok">Aprendizaje del engaño y crítica de la falsa honra.</p>'''),
    ],
    test=[
        dict(q='¿Quién introdujo el endecasílabo italiano en Castilla junto a Garcilaso?', o=[('Boscán', True, 'Hacia 1526.'), ('Manrique', False, 'S. XV.'), ('Lope', False, 'S. XVII.'), ('Berceo', False, 'S. XIII.')]),
        dict(q='La poesía mística busca…', o=[('la unión del alma con Dios', True, 'San Juan de la Cruz.'), ('el perfeccionamiento moral', False, 'Es la ascética.'), ('el amor cortés', False, 'No.'), ('la épica', False, 'No.')]),
        dict(q='El Lazarillo está narrado en…', o=[('primera persona, en forma de carta', True, 'A «Vuestra Merced».'), ('tercera persona omnisciente', False, 'No.'), ('verso', False, 'No.'), ('diálogo teatral', False, 'No.')]),
        dict(q='«Beatus ille» significa…', o=[('elogio de la vida retirada', True, 'Dichoso aquel…'), ('aprovecha el momento', False, 'Carpe diem.'), ('lugar ameno', False, 'Locus amoenus.'), ('la muerte iguala', False, 'No.')]),
    ],
    trucos=['Asocia autor-forma: Garcilaso soneto y égloga, fray Luis y san Juan lira.', 'Distingue ascética (esfuerzo moral) de mística (unión con Dios).', 'En el Lazarillo, relaciona cada amo con una crítica.'],
    errores=['Confundir ascética y mística.', 'Atribuir el Lazarillo a un autor conocido.', 'Decir que el Renacimiento es religioso en lugar de humanista.'],
    videos=[('sdNdYMRDPAY', 'El Lazarillo de Tormes: resumen por tratados y análisis', 'Juanma te lo cuenta')],
    mas=r'''<p>Lee el tratado III del Lazarillo (el escudero). Fíjate en cómo Lázaro siente compasión por su amo, a diferencia de con el ciego y el clérigo.</p>''',
)
