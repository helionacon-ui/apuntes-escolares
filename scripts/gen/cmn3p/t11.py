from svgs import *
from ._fig import tabla


def figs():
    rows = [('Montaña', 'Sierra Espuña, Revolcadores', AC), ('Valle y río', 'el Segura y la Vega', C2), ('Costa', 'Mar Menor, Cabo de Palos', C3), ('Llanura', 'Campo de Cartagena', C4), ('Ciudad', 'Murcia, Cartagena, Lorca', C6)]
    f1 = tabla(rows, x2=130, size=15, label='Paisajes de la Región')
    rows2 = [('Municipio', 'territorio de una localidad', AC), ('Ayuntamiento', 'alcalde/sa y concejales', C3), ('Región de Murcia', '45 municipios · capital Murcia', C4), ('España', '17 comunidades y 2 ciudades autónomas', C6)]
    f2 = tabla(rows2, x2=150, size=14, label='Cómo nos organizamos')
    return [('Nuestros paisajes', f1, 'Revolcadores, en Moratalla, es el punto más alto de la Región.'),
            ('Del municipio a España', f2, 'La Asamblea Regional tiene su sede en Cartagena.')]


T = dict(
    n=11, id='region', titulo='Mi localidad y mi región', bloque='Sociedades y territorios', saberes=['C1', 'C3', 'C4'],
    objetivo='Describir los paisajes de la Región de Murcia y sus elementos naturales y humanos, conocer cómo se organiza el municipio y la comunidad autónoma y valorar las normas de convivencia y de seguridad vial.',
    flash=[
        'Paisaje natural y paisaje humanizado.',
        'Montaña, valle, llanura y costa.',
        'El Segura es el río principal.',
        'Ayuntamiento: alcalde o alcaldesa y concejales.',
        'Región de Murcia: 45 municipios.',
    ],
    cero=[
        'Tu municipio tiene un ayuntamiento que cuida calles, parques y colegios.',
        'El Mar Menor es la laguna salada más grande de España.',
        'Al cruzar la calle, usa el paso de peatones.',
    ],
    fondo=[
        ('Los paisajes', r'''<p>Un paisaje <b>natural</b> casi no ha sido cambiado por las personas (una sierra con bosque); uno <b>humanizado</b> sí (una ciudad, una huerta). En la Región hay <b>montañas</b> (Sierra Espuña, Revolcadores, en Moratalla, el punto más alto), <b>valles</b> como la Vega del Segura, <b>llanuras</b> como el Campo de Cartagena y una <b>costa</b> con playas, calas y el Mar Menor.</p>'''),
        ('Cómo nos organizamos', r'''<p>Vivimos en una <b>localidad</b> que pertenece a un <b>municipio</b>. El <b>ayuntamiento</b>, con el alcalde o la alcaldesa y los concejales, se ocupa de la limpieza, los parques, el agua o la policía local. Los vecinos los eligen votando. La <b>Región de Murcia</b> es una comunidad autónoma con 45 municipios y su capital es Murcia.</p>'''),
        ('Convivencia y seguridad vial', r'''<p>Las <b>normas</b> nos ayudan a convivir: respetar el mobiliario urbano, no tirar basura, cuidar el agua. Como peatones: cruzar por el paso de cebra, mirar a ambos lados y obedecer los semáforos. En bici: casco siempre.</p>
<div class="box tip"><b>Idea</b> Busca en el mapa tu municipio y los que lo rodean.</div>'''),
    ],
    reel='c3p-t11-region', sim=('paisaje', 'Paisajes y municipios', 'Responde sobre los paisajes de la Región y cómo se organiza tu municipio.'),
    ejemplos=[
        dict(t='Paisaje', enun='¿Es natural o humanizado un campo de limoneros?',
             sol='<p>¿Lo han cambiado las personas?</p><p class="sol-ok">Humanizado: es un cultivo.</p>'),
        dict(t='Ayuntamiento', enun='Una farola de tu calle está rota. ¿A quién se lo comunicas?',
             sol='<p>Servicios del municipio.</p><p class="sol-ok">Al ayuntamiento.</p>'),
        dict(t='Seguridad vial', enun='Escribe dos normas para ir al colegio andando.',
             sol='<p>Peatón.</p><p class="sol-ok">Cruzar por el paso de peatones y mirar a los dos lados antes de cruzar.</p>'),
    ],
    test=[
        dict(q='Una ciudad es un paisaje…', o=[
            ('humanizado', True, 'Construido por las personas.'),
            ('natural', False, 'No.'),
            ('de alta montaña', False, 'No.'),
            ('virgen', False, 'No.')]),
        dict(q='El río principal de la Región es…', o=[
            ('el Segura', True, 'Riega la Vega.'),
            ('el Ebro', False, 'Está en el norte.'),
            ('el Tajo', False, 'No.'),
            ('el Duero', False, 'No.')]),
        dict(q='El gobierno del municipio es…', o=[
            ('el ayuntamiento', True, 'Con alcalde o alcaldesa.'),
            ('el colegio', False, 'No.'),
            ('el hospital', False, 'No.'),
            ('el mercado', False, 'No.')]),
        dict(q='La capital de la Región de Murcia es…', o=[
            ('Murcia', True, 'Ciudad de Murcia.'),
            ('Cartagena', False, 'Allí está la Asamblea Regional.'),
            ('Lorca', False, 'No.'),
            ('Yecla', False, 'No.')]),
    ],
    trucos=['Natural = sin cambiar. Humanizado = cambiado.', 'Municipio → Región → España.'],
    errores=['Confundir el municipio con la comunidad autónoma.', 'Cruzar sin mirar.', 'Pensar que el Mar Menor es un lago de agua dulce.'],
    videos=[('Xsg3ntmmlC0', 'La localidad para niños de Primaria', 'Clases Particulares en Ávila')],
    mas=r'''<p>Haz con tu familia un paseo por tu localidad y dibuja un plano con el ayuntamiento, el colegio y los parques.</p>''',
)
