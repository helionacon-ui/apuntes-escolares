from svgs import *
from ._fig import eje, tabla


def figs():
    f1 = eje([(1931, 'Proclamación', C6, 0), (1931.9, 'Constitución', AC, 1), (1933.9, 'Bienio radical-cedista', C2, 2), (1934.8, 'Asturias', C4, 0),
              (1936.1, 'Frente Popular', C5, 1), (1936.6, 'Golpe y guerra', C4, 2), (1939.3, 'Fin de la guerra', MU, 0)],
             1930, 1940.5, w=560, label='Segunda República y Guerra Civil')
    rows = [('Reformas', 'agraria, educativa, militar, religiosa', AC), ('Mujer', 'voto femenino (Clara Campoamor), divorcio', C5),
            ('Autonomías', 'Estatuto de Cataluña (1932)', C2), ('Problemas', 'crisis económica, extremismos, violencia política', C4)]
    f2 = tabla(rows, x2=110, size=12.5, label='La obra de la República')
    return [('Cronología', f1, 'Cinco años de República y casi tres de guerra.'),
            ('Reformas y problemas', f2, 'La República quiso modernizar España en un contexto muy difícil.')]


T = dict(
    n=9, id='republica-guerra', titulo='La Segunda República y la Guerra Civil', bloque='Sociedades y territorios', saberes=['B5', 'C1'],
    objetivo='Explicar la proclamación, la Constitución y las etapas de la Segunda República, las causas, el desarrollo y las consecuencias de la Guerra Civil, con su impacto en la Región de Murcia.',
    flash=[
        '14 de abril de 1931: Segunda República.',
        'Constitución de 1931: sufragio universal (también femenino), Estado laico, autonomías.',
        'Bienio reformista, bienio radical-cedista, Frente Popular (1936).',
        'Julio de 1936: golpe de Estado militar y Guerra Civil (1936-1939).',
        'Consecuencias: cientos de miles de muertos, exilio, represión y dictadura.',
    ],
    cero=[
        'En 1931 España se convirtió en república y aprobó reformas profundas.',
        'Las tensiones políticas y sociales crecieron hasta 1936.',
        'Un golpe militar fracasado a medias provocó una guerra civil de casi tres años.',
    ],
    fondo=[
        ('La República y sus reformas', r'''<p>Tras las elecciones municipales de abril de 1931 se proclamó la República. La <b>Constitución de 1931</b> reconoció el sufragio universal —las mujeres votaron por primera vez en 1933, gracias en gran parte a <b>Clara Campoamor</b>—, el divorcio, la separación Iglesia-Estado y las autonomías. El gobierno de Azaña emprendió reformas: agraria, militar y educativa (miles de escuelas y las Misiones Pedagógicas).</p>'''),
        ('Etapas y tensiones', r'''<p>El <b>bienio reformista</b> (1931-1933) chocó con la oposición de la derecha, la Iglesia y los grandes propietarios, y con la impaciencia de anarquistas. El <b>bienio radical-cedista</b> (1933-1935) frenó las reformas; en 1934 estalló la revolución de Asturias. En febrero de 1936 ganó el <b>Frente Popular</b>; la violencia política creció.</p>'''),
        ('La Guerra Civil', r'''<p>El 17-18 de julio de 1936 parte del ejército se sublevó. El golpe fracasó en las grandes ciudades y comenzó una guerra entre el bando republicano y el sublevado (Franco). Alemania e Italia ayudaron a los sublevados; la URSS y las Brigadas Internacionales, a la República. Cartagena fue la principal base naval republicana y sufrió bombardeos; la Región de Murcia quedó en la retaguardia republicana, acogió refugiados y hospitales. La guerra terminó el 1 de abril de 1939 con la victoria de Franco.</p>
<div class="box trap"><b>Cuidado</b> La guerra no empezó por unas elecciones, sino por un golpe de Estado contra un gobierno elegido.</div>'''),
    ],
    reel='gh4-t9-republica', sim=('republica', 'Ordena la República y la guerra', 'Pon en orden los acontecimientos de 1931 a 1939.'),
    ejemplos=[
        dict(t='Fuente', enun='En 1931, Clara Campoamor defendió en las Cortes el voto femenino. ¿Qué derecho se reconoció?',
             sol='<p>El sufragio universal sin distinción de sexo, recogido en la Constitución de 1931.</p><p class="sol-ok">El voto de las mujeres.</p>'),
        dict(t='Internacionalización', enun='¿Por qué se dice que la Guerra Civil fue un preludio de la Segunda Guerra Mundial?',
             sol='<p>Alemania e Italia probaron armas y tácticas (bombardeo de Guernica) y los bloques ideológicos se enfrentaron indirectamente.</p><p class="sol-ok">Ensayo del conflicto mundial.</p>'),
        dict(t='Región', enun='¿Qué papel tuvo Cartagena en la Guerra Civil?',
             sol='<p>Fue la principal base de la flota republicana, por lo que fue bombardeada; en marzo de 1939 cayó en manos de los sublevados.</p><p class="sol-ok">Base naval republicana.</p>'),
    ],
    test=[
        dict(q='La Segunda República se proclamó el…', o=[
            ('14 de abril de 1931', True, 'Tras las municipales.'),
            ('18 de julio de 1936', False, 'Es la fecha del golpe.'),
            ('1 de abril de 1939', False, 'Fin de la guerra.'),
            ('6 de diciembre de 1978', False, 'Constitución actual.')]),
        dict(q='Las mujeres votaron por primera vez en unas elecciones generales en…', o=[
            ('1933', True, 'Con la Constitución de 1931.'),
            ('1977', False, 'Fueron las primeras de la democracia actual.'),
            ('1890', False, 'Solo votaban hombres.'),
            ('1812', False, 'No.')]),
        dict(q='Ayudaron al bando sublevado…', o=[
            ('Alemania e Italia', True, 'Aviación y tropas.'),
            ('la URSS', False, 'Ayudó a la República.'),
            ('Francia y Reino Unido', False, 'Promovieron la no intervención.'),
            ('EE. UU.', False, 'No intervino oficialmente.')]),
        dict(q='La guerra terminó en…', o=[
            ('1939', True, '1 de abril.'),
            ('1936', False, 'Empezó.'),
            ('1945', False, 'Fin de la Segunda Guerra Mundial.'),
            ('1975', False, 'Muerte de Franco.')]),
    ],
    trucos=['Divide en tres bienios.', 'Distingue golpe (1936) y guerra (1936-1939).', 'Asocia cada reforma con un grupo opositor.'],
    errores=['Pensar que la guerra la provocaron las elecciones.', 'Olvidar la ayuda extranjera.', 'Confundir 1933 (voto femenino) con 1977.'],
    videos=[('qkYulkOpzTY', 'La Segunda República española (1931-1936)', 'La cuna de Halicarnaso'), ('2o7VDF2wwvg', 'La Guerra Civil española (1936-1939)', 'La cuna de Halicarnaso')],
    mas=r'''<p>En Cartagena se conservan refugios antiaéreos de la Guerra Civil que hoy son museo. Investiga cómo se vivían los bombardeos en la ciudad.</p>''',
)
