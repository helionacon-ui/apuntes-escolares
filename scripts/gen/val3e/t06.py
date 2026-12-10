from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['Quién', 'Qué hace'],
                 [('Legislativo', ['Cortes Generales', 'hacen leyes']), ('Ejecutivo', ['Gobierno', 'gobierna y ejecuta']), ('Judicial', ['jueces y tribunales', 'juzgan']),
                  ('Región', ['Asamblea Regional', 'leyes autonómicas']), ('Municipio', ['ayuntamiento', 'servicios cercanos'])],
                 w0=96, cw=150, rh=30, size=12.5, label='Separación de poderes en España')
    rows = [('Votar', 'desde los 18 años', AC), ('Asociarse', 'ONG, asociaciones juveniles, deportivas', C2), ('Manifestarse', 'de forma pacífica y comunicada', C3),
            ('Informarse', 'contrastar fuentes antes de opinar', C4), ('En el instituto', 'delegados, consejo escolar, junta de delegados', C6), ('Voluntariado', 'ayudar en la comunidad', C5)]
    f2 = tabla(rows, x2=130, size=12.5, label='Formas de participar')
    return [('El Estado de derecho', f1, 'Ningún poder puede acumular todos los demás: así se protege la libertad.'),
            ('Participar', f2, 'La democracia no es solo votar cada cuatro años.')]


T = dict(
    n=6, id='democracia', titulo='Democracia y Constitución', bloque='Sociedad, justicia y democracia', saberes=['B2'],
    objetivo='Explicar qué es la democracia y el Estado de derecho, conocer la Constitución española de 1978 y el Estatuto de Autonomía de la Región de Murcia, y valorar las distintas formas de participación ciudadana.',
    flash=[
        'Democracia: el poder reside en el pueblo, que elige a sus representantes.',
        'Estado de derecho: todos, también los gobernantes, sometidos a la ley.',
        'Separación de poderes: legislativo, ejecutivo y judicial.',
        'Constitución española: 6 de diciembre de 1978; monarquía parlamentaria.',
        'Estatuto de Autonomía de la Región de Murcia: 1982.',
    ],
    cero=[
        'En una democracia decidimos entre todos y respetamos a quien piensa distinto.',
        'Las normas también obligan a quien gobierna.',
        'En tu instituto también se participa: delegados y consejo escolar.',
    ],
    fondo=[
        ('Qué es la democracia', r'''<p>«Democracia» significa gobierno del pueblo. En una democracia representativa elegimos a quienes nos gobiernan en <b>elecciones libres</b> y periódicas. Requiere <b>pluralismo</b> (varios partidos), libertad de expresión y de prensa, respeto a las minorías y <b>separación de poderes</b>, idea de Montesquieu. En un <b>Estado de derecho</b> nadie está por encima de la ley.</p>'''),
        ('La Constitución de 1978', r'''<p>Aprobada en referéndum el <b>6 de diciembre de 1978</b>, define España como un <b>Estado social y democrático de derecho</b> y una <b>monarquía parlamentaria</b>. Sus valores superiores son la libertad, la justicia, la igualdad y el pluralismo político. El título I recoge los derechos y deberes. Reconoce las comunidades autónomas: la <b>Región de Murcia</b> tiene su Estatuto desde 1982, una Asamblea Regional con sede en Cartagena y un Gobierno regional en Murcia.</p>'''),
        ('Participar', r'''<p>Se participa votando (desde los 18 años), afiliándose a partidos o sindicatos, en asociaciones y ONG, con manifestaciones pacíficas, en el voluntariado y también en el instituto: eligiendo delegados o en el <b>consejo escolar</b>. Una ciudadanía <b>informada y crítica</b> es la mejor defensa de la democracia frente a la desinformación y el populismo.</p>
<div class="box trap"><b>Cuidado</b> La mayoría decide, pero no puede quitar derechos fundamentales a las minorías.</div>'''),
    ],
    reel='val3-t6-democracia', sim=('poderes', '¿Qué poder actúa?', 'Lee la noticia y decide si actúa el poder legislativo, el ejecutivo o el judicial.'),
    ejemplos=[
        dict(t='Poderes', enun='Un juez de Cartagena condena a una empresa por contaminar. ¿Qué poder actúa?',
             sol='<p>Juzgar y hacer cumplir la ley.</p><p class="sol-ok">El poder judicial.</p>'),
        dict(t='Estado de derecho', enun='¿Por qué un ministro que comete un delito debe ser juzgado como cualquier ciudadano?',
             sol='<p>Igualdad ante la ley.</p><p class="sol-ok">Porque en un Estado de derecho la ley obliga a todos, también a quienes gobiernan.</p>'),
        dict(t='Participar', enun='Propón dos formas de participar en la vida de tu instituto.',
             sol='<p>Piensa en órganos y proyectos.</p><p class="sol-ok">Presentarse a delegado o votar con criterio, y participar en un proyecto de mediación o de reciclaje.</p>'),
    ],
    test=[
        dict(q='La Constitución española se aprobó en…', o=[
            ('1978', True, 'El 6 de diciembre.'),
            ('1982', False, 'Estatuto de Murcia.'),
            ('1975', False, 'Muerte de Franco.'),
            ('1986', False, 'Entrada en la CEE.')]),
        dict(q='Las leyes estatales las aprueban…', o=[
            ('las Cortes Generales', True, 'Congreso y Senado.'),
            ('el Gobierno', False, 'Ejecuta.'),
            ('los jueces', False, 'Juzgan.'),
            ('el rey', False, 'Las sanciona, pero no las hace.')]),
        dict(q='El Estado de derecho significa que…', o=[
            ('todos están sometidos a la ley', True, 'También los gobernantes.'),
            ('manda el más votado sin límites', False, 'No.'),
            ('hay un solo partido', False, 'No.'),
            ('el rey gobierna', False, 'No.')]),
        dict(q='La sede de la Asamblea Regional de Murcia está en…', o=[
            ('Cartagena', True, 'Lo fija el Estatuto.'),
            ('Murcia', False, 'Allí está el Gobierno regional.'),
            ('Lorca', False, 'No.'),
            ('Molina de Segura', False, 'No.')]),
    ],
    trucos=['Legislativo hace, ejecutivo aplica, judicial juzga.', '1978 Constitución, 1982 Estatuto.', 'Democracia = votar + derechos + pluralismo.'],
    errores=['Pensar que democracia es solo votar.', 'Confundir Gobierno y Cortes.', 'Creer que la mayoría puede hacer cualquier cosa.'],
    videos=[('Gi3iKzVtU6E', 'La Constitución Española de 1978', 'El blog del profe Pedro')],
    mas=r'''<p>Consulta en la web del Congreso o de la Asamblea Regional cómo se tramita una ley. Después, organiza en clase una simulación: propuesta, debate, enmiendas y votación.</p>''',
)
