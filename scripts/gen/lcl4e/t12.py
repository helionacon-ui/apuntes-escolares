from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1942, 'Cela: Pascual Duarte', C4, 0), (1944, 'Laforet: Nada', C4, 1), (1955, 'El Jarama', C2, 0),
              (1962, 'Tiempo de silencio', C3, 2), (1966, 'Cinco horas con Mario', C3, 3),
              (1967, 'Cien años de soledad', AC, 1), (1975, 'Mendoza: Savolta', C5, 0)],
             1938, 1980, label='Narrativa en español de 1939 a 1975')
    rows = [('Años 40', 'existencialismo y tremendismo', C4), ('Años 50', 'realismo social', C2), ('Años 60', 'experimentación', C3),
            ('Boom hispanoamericano', 'realismo mágico: García Márquez, Vargas Llosa, Cortázar', AC), ('Desde 1975', 'variedad: novela histórica, policiaca, autoficción', C5),
            ('Teatro y poesía', 'Buero Vallejo; poesía social, experiencia', C6)]
    f2 = tabla(rows, x2=170, size=12, label='Etapas y tendencias desde 1939')
    return [('Cronología', f1, 'La literatura sigue los cambios de la sociedad: posguerra, censura, apertura, democracia.'),
            ('Tendencias', f2, 'Cada década tiene su tono dominante, aunque conviven muchas voces.')]


T = dict(
    n=12, id='posguerra', titulo='La literatura desde 1939 hasta hoy', bloque='Educación literaria', saberes=['C5', 'C1'],
    objetivo='Conocer las etapas de la literatura española desde la posguerra, el boom hispanoamericano y las tendencias actuales, y leer críticamente obras y fragmentos significativos.',
    flash=[
        'Años 40: angustia existencial; Cela (La familia de Pascual Duarte), Laforet (Nada).',
        'Años 50: realismo social; El Jarama, poesía social (Celaya, Blas de Otero).',
        'Años 60: experimentación; Tiempo de silencio, Cinco horas con Mario.',
        'Boom: García Márquez (Cien años de soledad), Vargas Llosa, Cortázar; realismo mágico.',
        'Teatro: Buero Vallejo (Historia de una escalera). Hoy: gran variedad y voces femeninas.',
    ],
    cero=[
        'Tras la Guerra Civil, la literatura española vive bajo la censura.',
        'Con los años, los escritores pasan de la angustia a la denuncia y a la experimentación.',
        'Desde la democracia, la variedad es enorme; y de América llegan novelas que cambian la literatura.',
    ],
    fondo=[
        ('Posguerra (años 40 y 50)', r'''<p>Muchos autores están en el exilio. En España, la novela refleja la angustia: <i>La familia de Pascual Duarte</i> (1942, Cela) inaugura el <b>tremendismo</b>, violento y crudo; <i>Nada</i> (1944, Carmen Laforet) cuenta la vida gris de una joven en la Barcelona de posguerra. En los 50, el <b>realismo social</b> denuncia la injusticia con un narrador objetivo: <i>El Jarama</i>, <i>La colmena</i>. En poesía, Celaya y Blas de Otero escriben poesía social; en teatro, Buero Vallejo estrena <i>Historia de una escalera</i> (1949).</p>'''),
        ('Experimentación y boom', r'''<p>En los 60 la novela renueva la técnica: monólogo interior, saltos temporales, segunda persona (<i>Tiempo de silencio</i>, <i>Cinco horas con Mario</i>). Al mismo tiempo, la narrativa hispanoamericana vive el <b>boom</b>: <i>Cien años de soledad</i> de García Márquez (realismo mágico), <i>Rayuela</i> de Cortázar, <i>La ciudad y los perros</i> de Vargas Llosa. Antes, Borges y Juan Rulfo (<i>Pedro Páramo</i>) ya habían abierto el camino.</p>'''),
        ('Desde 1975', r'''<p>Con la democracia, la novela recupera el gusto por contar historias: novela histórica, policiaca, de intriga, autoficción. La poesía de la experiencia habla de lo cotidiano. En las últimas décadas destacan muchas autoras y se multiplican los formatos: novela gráfica, poesía en redes, literatura juvenil. La lectura autónoma es la mejor forma de explorar este panorama.</p>
<div class="box trap"><b>Cuidado</b> El boom no es un movimiento español: son autores hispanoamericanos que se hicieron famosos en los años 60.</div>'''),
    ],
    reel='l4-t12-posguerra', sim=('posguerra', 'Ordena las etapas', 'Pulsa las etapas de la literatura desde 1939 en orden cronológico.'),
    ejemplos=[
        dict(t='Etapa', enun='Una novela de 1955 cuenta, con diálogos casi grabados, un domingo de unos jóvenes junto a un río. ¿Qué tendencia es?',
             sol='<p>Narrador objetivo, vida cotidiana, crítica implícita.</p><p class="sol-ok">Realismo social (El Jarama).</p>'),
        dict(t='Realismo mágico', enun='¿Qué es el realismo mágico?',
             sol='<p>Una forma de narrar en la que lo extraordinario aparece como algo natural dentro de un mundo realista.</p><p class="sol-ok">Lo maravilloso contado como cotidiano.</p>'),
        dict(t='Técnica', enun='Cinco horas con Mario es un largo monólogo de Carmen ante el cadáver de su marido. ¿Qué técnica usa?',
             sol='<p>La voz de la protagonista habla sin narrador intermedio, mezclando recuerdos y reproches.</p><p class="sol-ok">Monólogo interior.</p>'),
    ],
    test=[
        dict(q='Nada (1944) es de…', o=[
            ('Carmen Laforet', True, 'Premio Nadal.'),
            ('Cela', False, 'Escribió La familia de Pascual Duarte.'),
            ('Delibes', False, 'No.'),
            ('Ana María Matute', False, 'No.')]),
        dict(q='El realismo social se caracteriza por…', o=[
            ('denunciar la injusticia con un narrador objetivo', True, 'Años 50.'),
            ('la evasión a mundos fantásticos', False, 'No.'),
            ('el lenguaje modernista', False, 'No.'),
            ('el monólogo interior', False, 'Es de los 60.')]),
        dict(q='Cien años de soledad es de…', o=[
            ('García Márquez', True, 'Colombiano, 1967.'),
            ('Vargas Llosa', False, 'Peruano: La ciudad y los perros.'),
            ('Cortázar', False, 'Argentino: Rayuela.'),
            ('Borges', False, 'Escribió cuentos.')]),
        dict(q='Historia de una escalera es una obra de teatro de…', o=[
            ('Buero Vallejo', True, 'Estrenada en 1949.'),
            ('Lorca', False, 'Murió en 1936.'),
            ('Valle-Inclán', False, 'Murió en 1936.'),
            ('Alfonso Sastre', False, 'Escribió Escuadra hacia la muerte.')]),
    ],
    trucos=['Asocia cada década con un adjetivo: angustia, denuncia, experimento, variedad.', 'Para el boom, recuerda un autor por país.', 'Lee el primer capítulo de una novela de cada etapa.'],
    errores=['Confundir el boom con autores españoles.', 'Olvidar el exilio.', 'Pensar que la literatura actual es «una sola corriente».'],
    videos=[('WUNv-aAZUc8', 'Literatura del siglo XX: poesía desde 1939', 'Lengua y seguido')],
    mas=r'''<p>Haz un club de lectura de aula: cada persona elige una novela publicada en los últimos años, la presenta en tres minutos sin desvelar el final y vota la que quiere leer el grupo.</p>''',
)
