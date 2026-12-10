from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Más cosechas', ['arado, molinos,', 'rotación trienal'], C6), ('Más población', ['excedentes'], C2), ('Comercio', ['ferias, rutas', 'Hansa, Mediterráneo'], AC), ('Ciudades', ['burgueses,', 'gremios'], C5)],
               label='El renacer urbano (siglos XI-XIII)', bw=110)
    rows = [('Burguesía', 'comerciantes y artesanos de los burgos', AC), ('Gremio', 'asociación de artesanos de un oficio: maestros, oficiales, aprendices', C2), ('Feria', 'mercado grande y periódico; Murcia tuvo feria desde 1266', C3),
            ('Concejo', 'gobierno municipal; regidores y alcaldes', C4), ('Letra de cambio', 'documento para pagar sin llevar monedas', C5), ('Muralla', 'protege y marca quién paga impuestos al entrar', C6)]
    f2 = tabla(rows, x2=125, size=12, label='La vida en la ciudad')
    return [('Por qué crecen las ciudades', f1, 'Desde el siglo XI la mejora agrícola permitió alimentar a más personas y comerciar con los excedentes.'),
            ('Burgueses y gremios', f2, '«El aire de la ciudad hace libre»: muchos siervos huían a las ciudades.')]


T = dict(
    n=8, id='ciudades', titulo='Las ciudades y el comercio medieval', bloque='Sociedades y territorios: la Edad Media', saberes=['B5'],
    objetivo='Explicar el renacimiento de las ciudades y del comercio en la Plena Edad Media, describir la organización de los gremios y el papel de la burguesía, y analizar la morfología de una ciudad medieval.',
    flash=[
        'Siglos XI-XIII: crecimiento agrícola, demográfico y urbano.',
        'Burguesía: nuevo grupo social de comerciantes y artesanos.',
        'Gremios: maestros, oficiales y aprendices de un mismo oficio.',
        'Rutas: Mediterráneo (Venecia, Génova, Barcelona) y Báltico (Hansa).',
        'Ciudad: muralla, plaza, catedral, mercado, barrios por oficios.',
    ],
    cero=[
        'Muchas calles de Murcia todavía llevan nombres de oficios: Platería, Trapería.',
        'Las ferias reunían a comerciantes de lugares lejanos.',
        'En la ciudad aparece un grupo nuevo: la burguesía.',
    ],
    fondo=[
        ('El renacer urbano', r'''<p>Desde el siglo XI, nuevas técnicas como el <b>arado de vertedera</b>, la <b>rotación trienal</b> y los molinos aumentaron las cosechas. Creció la población y los excedentes se vendían en mercados. Las ciudades (o <b>burgos</b>) renacieron y sus habitantes, los <b>burgueses</b>, se dedicaban al comercio y la artesanía. Muchas obtuvieron del rey <b>fueros</b> y privilegios y se gobernaron con un <b>concejo</b>.</p>'''),
        ('Gremios y comercio', r'''<p>Los artesanos de un mismo oficio se agrupaban en <b>gremios</b>, que fijaban precios, calidad y horarios y protegían a sus miembros. Había tres categorías: <b>aprendiz</b>, <b>oficial</b> y <b>maestro</b>, que tenía taller propio tras hacer una «obra maestra». El comercio se organizó en grandes rutas: la mediterránea (Venecia, Génova, Barcelona, Valencia) y la del norte (ciudades de la <b>Hansa</b>), unidas por <b>ferias</b> como las de Champaña. Surgieron la <b>letra de cambio</b> y los primeros bancos.</p>'''),
        ('La ciudad medieval', r'''<p>Estaba rodeada de <b>murallas</b> con puertas donde se cobraban impuestos. Dentro había calles estrechas, plazas con mercado, la catedral, el ayuntamiento y barrios de oficios o de distintas comunidades. En Murcia, Alfonso X concedió en 1266 una <b>feria</b> anual, origen de la Feria de Septiembre; las calles <b>Platería</b> y <b>Trapería</b> recuerdan a plateros y traperos (comerciantes de tejidos). La higiene era escasa y los incendios, frecuentes.</p>
<div class="box trap"><b>Cuidado</b> Burgués viene de «burgo», ciudad; no significaba rico, aunque algunos burgueses llegaron a ser muy ricos.</div>'''),
    ],
    reel='gh2-t8-ciudades', sim=('gremio', 'Tu taller en el gremio', 'Decide cuántas piezas fabricas y a qué precio vendes: verás si cumples las normas del gremio y cuánto ganas.'),
    ejemplos=[
        dict(t='Causas', enun='Explica la relación entre las mejoras agrícolas y el crecimiento de las ciudades.',
             sol='<p>Excedentes.</p><p class="sol-ok">Al producir más alimentos, no hacía falta que todos trabajaran el campo: parte de la población pudo dedicarse al comercio y la artesanía en las ciudades.</p>'),
        dict(t='Gremio', enun='Ordena las categorías del gremio y explica cómo se ascendía.',
             sol='<p>De menor a mayor.</p><p class="sol-ok">Aprendiz, oficial y maestro; para ser maestro había que presentar una obra maestra y tener medios para abrir taller.</p>'),
        dict(t='Calles', enun='¿Qué nos dicen los nombres de las calles Platería y Trapería de Murcia?',
             sol='<p>Toponimia urbana.</p><p class="sol-ok">Que allí se concentraban los talleres y tiendas de plateros y de vendedores de tejidos: los oficios se agrupaban por calles.</p>'),
    ],
    test=[
        dict(q='La burguesía era el grupo de…', o=[
            ('comerciantes y artesanos de las ciudades', True, 'Vivían en los burgos.'),
            ('nobles con castillos', False, 'No.'),
            ('monjes', False, 'No.'),
            ('siervos', False, 'No.')]),
        dict(q='En un gremio, el que ya sabe el oficio pero trabaja para otro es el…', o=[
            ('oficial', True, 'Cobra un salario.'),
            ('aprendiz', False, 'Está aprendiendo.'),
            ('maestro', False, 'Tiene taller propio.'),
            ('vasallo', False, 'No.')]),
        dict(q='La Hansa era una liga de ciudades comerciales del…', o=[
            ('norte de Europa (Báltico y mar del Norte)', True, 'Lübeck, Hamburgo…'),
            ('Mediterráneo', False, 'No.'),
            ('norte de África', False, 'No.'),
            ('interior de Castilla', False, 'No.')]),
        dict(q='La feria de Murcia fue concedida por…', o=[
            ('Alfonso X en 1266', True, 'Origen de la Feria de Septiembre.'),
            ('Abderramán II', False, 'No.'),
            ('los Reyes Católicos', False, 'No.'),
            ('Carlomagno', False, 'No.')]),
    ],
    trucos=['Campo produce más → más gente → comercio → ciudades.', 'Aprendiz → oficial → maestro.', 'Mediterráneo y Hansa: las dos grandes rutas.'],
    errores=['Pensar que las ciudades medievales eran grandes como hoy.', 'Confundir burgués con noble.', 'Olvidar que los gremios controlaban precios y calidad.'],
    videos=[('m0EXtS81glg', 'Las ciudades medievales (2.º ESO)', 'Profe Héctor GH_HG')],
    mas=r'''<p>Da un paseo (real o con un mapa) por el centro de Murcia o de Lorca y anota calles con nombres de oficios o de antiguas puertas de la muralla. Dibuja un plano con ellas.</p>''',
)
