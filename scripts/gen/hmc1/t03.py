from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1815, 'Congreso de Viena', MU, 0), (1820, 'ola liberal', AC, 1), (1830, 'ola liberal', AC, 2), (1848, 'Primavera de los pueblos', C5, 3),
              (1861, 'Reino de Italia', C4, 0), (1870, 'Roma, capital', C4, 1), (1871, 'Imperio alemán', C3, 2)], 1810, 1875,
             label='Restauración, revoluciones y unificaciones')
    rows = [('Liberalismo', 'derechos, constitución, sufragio censitario', AC), ('Democracia', 'sufragio universal masculino', C2), ('Nacionalismo', 'cada nación, su Estado', C4),
            ('Italia', 'Piamonte: Cavour y Garibaldi', C3), ('Alemania', 'Prusia: Bismarck', C5)]
    f2 = tabla(rows, x2=130, size=13, label='Ideologías y unificaciones')
    return [('1815-1871', f1, 'La Restauración no pudo frenar las ideas liberales y nacionales.'),
            ('Ideas y unificaciones', f2, 'El nacionalismo unió Italia y Alemania y dividió imperios.')]


T = dict(
    n=3, id='liberalismo', titulo='Restauración, liberalismo y nacionalismo (1815-1871)', bloque='Sociedades en el tiempo', saberes=['A2', 'A4'],
    objetivo='Explicar la Restauración, las oleadas revolucionarias de 1820, 1830 y 1848 y los procesos de unificación de Italia y Alemania.',
    flash=[
        'Congreso de Viena (1814-1815): restaura monarquías absolutas; Santa Alianza.',
        'Revoluciones de 1820, 1830 y 1848: liberalismo y nacionalismo.',
        '1848: sufragio universal masculino en Francia y «primavera de los pueblos».',
        'Italia: Cavour (Piamonte) y Garibaldi; reino en 1861.',
        'Alemania: Bismarck, «sangre y hierro»; Imperio en 1871.',
    ],
    cero=[
        'Tras Napoleón, los reyes intentaron volver al pasado.',
        'Pero burgueses y estudiantes querían constituciones y naciones libres.',
        'Hasta 1861 y 1871 no existían Italia ni Alemania como Estados.',
    ],
    fondo=[
        ('La Restauración', r'''<p>Las potencias vencedoras de Napoleón (Austria, Prusia, Rusia y Gran Bretaña) se reunieron en el <b>Congreso de Viena</b> (1814-1815), dirigido por Metternich. Restauraron el absolutismo, redibujaron fronteras sin contar con los pueblos y crearon la <b>Santa Alianza</b> para intervenir contra revoluciones (los Cien Mil Hijos de San Luis acabaron con el Trienio Liberal español en 1823).</p>'''),
        ('Las oleadas revolucionarias', r'''<p><b>1820</b>: revoluciones liberales en el sur de Europa, empezando por España (Riego) y la independencia de Grecia. <b>1830</b>: en Francia cae Carlos X y Bélgica se independiza. <b>1848</b>: revoluciones en casi toda Europa; en Francia se proclama la II República con <b>sufragio universal masculino</b>; los pueblos del Imperio austriaco reclaman autonomía. Ese año Marx y Engels publican el Manifiesto comunista.</p>'''),
        ('Liberalismo y nacionalismo', r'''<p>El <b>liberalismo</b> defiende derechos individuales, constitución, separación de poderes y sufragio censitario; la <b>democracia</b> lo amplía al sufragio universal. El <b>nacionalismo</b> afirma que cada nación tiene derecho a su Estado. Hay dos ideas de nación: <b>cultural</b> (lengua, historia; Herder) y <b>voluntaria</b> (deseo de vivir juntos; Renan).</p>'''),
        ('Unificaciones', r'''<p><b>Italia</b>: el reino de Piamonte-Cerdeña, con su ministro Cavour, se alió con Francia contra Austria; Garibaldi conquistó el sur con los «camisas rojas». Reino de Italia en 1861; Roma fue capital en 1870. <b>Alemania</b>: Prusia, con Bismarck, venció a Dinamarca, Austria (1866) y Francia (1870); el Imperio alemán (II Reich) se proclamó en Versalles en 1871.</p>
<div class="box trap"><b>Cuidado</b> En 1848 el sufragio universal era solo masculino.</div>'''),
    ],
    reel='hm1-t3-liberalismo', sim=('olas', 'Las tres oleadas', 'Elige una oleada revolucionaria o una unificación y explora sus protagonistas, países y resultados.'),
    ejemplos=[
        dict(t='Sufragio', enun='¿En qué se diferencia el sufragio censitario del universal masculino?',
             sol=r'''<p class="sol-ok">El censitario solo deja votar a hombres con cierta renta o propiedades; el universal masculino, a todos los hombres adultos.</p>'''),
        dict(t='Nación', enun='Un nacionalista dice: «Somos nación porque hablamos la misma lengua». ¿Qué concepto usa?',
             sol=r'''<p class="sol-ok">El concepto cultural u orgánico de nación (Herder).</p>'''),
        dict(t='Unificación', enun='¿Qué papel tuvo la guerra en la unificación alemana?',
             sol=r'''<p class="sol-ok">Decisivo: tres guerras ganadas por Prusia (Dinamarca, Austria, Francia) permitieron a Bismarck unir los Estados alemanes bajo Prusia.</p>'''),
    ],
    test=[
        dict(q='El Congreso de Viena lo dirigió…', o=[('Metternich', True, 'Canciller austriaco.'), ('Bismarck', False, 'Posterior.'), ('Napoleón', False, 'Derrotado.'), ('Cavour', False, 'Italia.')]),
        dict(q='En 1848 Francia estableció…', o=[('el sufragio universal masculino', True, 'II República.'), ('el voto femenino', False, 'No.'), ('el absolutismo', False, 'No.'), ('el imperio', False, 'Más tarde.')]),
        dict(q='El Imperio alemán se proclamó en…', o=[('1871', True, 'Versalles.'), ('1848', False, 'No.'), ('1861', False, 'Italia.'), ('1815', False, 'Viena.')]),
        dict(q='Garibaldi está asociado a…', o=[('la unificación italiana', True, 'Camisas rojas.'), ('la alemana', False, 'No.'), ('la Santa Alianza', False, 'No.'), ('Bélgica', False, 'No.')]),
    ],
    trucos=['1820-1830-1848: «veinte, treinta, cuarenta y ocho».', 'Italia = Piamonte; Alemania = Prusia.', 'Distingue liberalismo y democracia por el sufragio.'],
    errores=['Situar la unificación alemana en 1848.', 'Pensar que el Congreso de Viena fue liberal.', 'Confundir nacionalismo cultural y voluntario.'],
    videos=[('aQ7so8WIev4', 'Liberalismo y nacionalismo', 'Diego ArteHistoria')],
    mas=r'''<p>Compara un mapa de Europa de 1815 con otro de 1871. ¿Qué Estados han aparecido y cuáles han perdido territorio?</p>''',
)
