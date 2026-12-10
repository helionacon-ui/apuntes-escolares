from svgs import *
from ._fig import tabla


def figs():
    rows = [('Época arcaica', 's. VIII-VI a. C.: polis y colonias (Emporion)', AC), ('Época clásica', 's. V-IV a. C.: democracia en Atenas, Pericles', C2), ('Época helenística', 's. IV-I a. C.: Alejandro Magno', C3),
            ('Polis', 'ciudad-estado independiente: Atenas, Esparta', C4), ('Juegos Olímpicos', 'desde el 776 a. C., en Olimpia', C5)]
    f1 = tabla(rows, x2=135, size=12, label='La historia de Grecia')
    rows2 = [('Asamblea', 'todos los ciudadanos: votaban leyes y guerra', AC), ('Consejo (Bulé)', '500 ciudadanos por sorteo', C2), ('Tribunales', 'jurados de ciudadanos', C3),
             ('Ciudadanos', 'varones libres, hijos de atenienses', C4), ('Excluidos', 'mujeres, metecos (extranjeros) y esclavos', C5)]
    f2 = tabla(rows2, x2=135, size=12, label='La democracia ateniense')
    return [('Etapas', f1, 'Grecia nunca fue un único Estado: eran muchas polis.'),
            ('Democracia', f2, 'Demos = pueblo; kratos = poder. Pero no todo el pueblo votaba.')]


T = dict(
    n=9, id='grecia', titulo='La Grecia antigua', bloque='Sociedades y territorios: la Antigüedad', saberes=['B3', 'C1'],
    objetivo='Describir el medio y las etapas de la historia de Grecia, comparar Atenas y Esparta, analizar la democracia ateniense y sus límites, y conocer la expansión helenística de Alejandro Magno.',
    flash=[
        'Polis: ciudades-estado independientes.',
        'Atenas: democracia (Clístenes, 508 a. C.; Pericles, s. V).',
        'Esparta: oligarquía militar.',
        'Colonias griegas por el Mediterráneo (Emporion, en Girona).',
        'Alejandro Magno: imperio helenístico (336-323 a. C.).',
    ],
    cero=[
        'Grecia es un país de montañas e islas: cada valle, una polis.',
        'De los griegos vienen la democracia, la filosofía y el teatro.',
        'La democracia griega tenía límites que hoy no aceptaríamos.',
    ],
    fondo=[
        ('Las polis y la colonización', r'''<p>El relieve montañoso dividió Grecia en <b>polis</b>: ciudades independientes con su acrópolis, su ágora y su territorio. Compartían lengua, religión (dioses del Olimpo) y los <b>Juegos Olímpicos</b>. Entre los siglos VIII y VI a. C. fundaron <b>colonias</b> por el Mediterráneo, como <i>Emporion</i> (Ampurias) en la península.</p>'''),
        ('Atenas y Esparta', r'''<p><b>Atenas</b> desarrolló la <b>democracia</b>: los ciudadanos decidían en la <b>Asamblea</b>, y muchos cargos se sorteaban. En el siglo V a. C., con <b>Pericles</b>, vivió su esplendor (Partenón). Pero solo eran ciudadanos los varones libres hijos de atenienses: quedaban fuera las <b>mujeres</b>, los <b>metecos</b> y los <b>esclavos</b>. <b>Esparta</b> era una oligarquía militar: los espartanos se dedicaban a la guerra desde niños. Ambas se enfrentaron en la guerra del Peloponeso.</p>'''),
        ('Alejandro y el helenismo', r'''<p>Macedonia dominó Grecia y su rey <b>Alejandro Magno</b> conquistó el Imperio persa hasta la India (336-323 a. C.). Tras su muerte, su imperio se dividió en reinos <b>helenísticos</b>, que difundieron la cultura griega; en Alejandría (Egipto) se creó una gran biblioteca.</p>
<div class="box trap"><b>Cuidado</b> La democracia ateniense era directa, no representativa, y excluía a la mayoría de la población.</div>'''),
    ],
    reel='gh1e-t9-grecia', sim=('atenas', '¿Podrías votar en Atenas?', 'Elige un habitante de Atenas en el siglo V a. C.: verás si podía participar en la Asamblea y por qué.'),
    ejemplos=[
        dict(t='Comparar', enun='Diferencia entre la democracia ateniense y la actual.',
             sol='<p>Quién vota y cómo.</p><p class="sol-ok">En Atenas votaban directamente solo los varones ciudadanos; hoy votan todas las personas adultas con nacionalidad, y lo hacemos sobre todo eligiendo representantes.</p>'),
        dict(t='Polis', enun='¿Por qué Grecia estaba dividida en polis?',
             sol='<p>Relieve.</p><p class="sol-ok">Porque las montañas y el mar separaban los valles e islas, y cada comunidad se organizó de forma independiente.</p>'),
        dict(t='Alejandro', enun='¿Qué significa «helenístico»?',
             sol='<p>Héleno = griego.</p><p class="sol-ok">Se refiere a la época y la cultura que mezcló lo griego con lo oriental tras las conquistas de Alejandro Magno.</p>'),
    ],
    test=[
        dict(q='En la Asamblea de Atenas podían votar…', o=[
            ('los varones ciudadanos', True, 'Excluía a muchos.'),
            ('todos los habitantes', False, 'No.'),
            ('solo los ricos', False, 'No: todos los ciudadanos.'),
            ('las mujeres y los esclavos', False, 'No.')]),
        dict(q='Esparta era…', o=[
            ('una oligarquía militar', True, 'Guerreros.'),
            ('una democracia', False, 'Eso Atenas.'),
            ('un imperio persa', False, 'No.'),
            ('una colonia romana', False, 'No.')]),
        dict(q='Alejandro Magno era rey de…', o=[
            ('Macedonia', True, 'Al norte de Grecia.'),
            ('Atenas', False, 'No.'),
            ('Egipto', False, 'Lo conquistó.'),
            ('Roma', False, 'No.')]),
        dict(q='Emporion fue…', o=[
            ('una colonia griega en la península', True, 'Ampurias (Girona).'),
            ('una ciudad egipcia', False, 'No.'),
            ('un dios griego', False, 'No.'),
            ('una batalla', False, 'No.')]),
    ],
    trucos=['Demo-cracia = poder del pueblo (pero no de todos).', 'Atenas piensa, Esparta lucha.', 'Alejandro → helenismo.'],
    errores=['Decir que en Atenas votaban las mujeres.', 'Pensar que Grecia era un solo país.', 'Confundir polis con policía.'],
    videos=[('Lz0oir98uDs', 'La política en la antigua Grecia: Atenas y Esparta', 'Clases Particulares en Ávila')],
    mas=r'''<p>Organizad en clase una asamblea al estilo ateniense para decidir una norma del aula: sortead los cargos y debatid. Después, reflexionad sobre quién quedaría excluido en Atenas.</p>''',
)
