from svgs import *
from ._fig import tabla


def figs():
    rows = [('Poríferos', 'esponjas', MU), ('Cnidarios', 'medusas, anémonas, corales', C3), ('Gusanos', 'planos, cilíndricos, anillados', C5),
            ('Moluscos', 'caracol, mejillón, pulpo', C2), ('Equinodermos', 'erizo, estrella de mar', C4), ('Artrópodos', 'insectos, arañas, cangrejos', AC)]
    f1 = tabla(rows, x2=125, size=13, label='Grupos de invertebrados')
    rows2 = [('Insectos', '6 patas, 3 partes, antenas, alas: abeja, mosca', AC), ('Arácnidos', '8 patas, sin antenas: araña, escorpión, garrapata', C2), ('Crustáceos', '10 patas o más, 2 pares de antenas: gamba, cangrejo', C3), ('Miriápodos', 'muchas patas: ciempiés, milpiés', C4)]
    f2 = tabla(rows2, x2=110, size=12, label='Los artrópodos')
    return [('Sin columna vertebral', f1, 'Más del 95 % de las especies animales son invertebrados.'),
            ('Artrópodos', f2, 'Es el grupo con más especies del planeta.')]


T = dict(
    n=9, id='invertebrados', titulo='Los animales invertebrados', bloque='Biodiversidad', saberes=['D3', 'C2'],
    objetivo='Reconocer las características de los animales, diferenciar vertebrados e invertebrados y describir los principales grupos de invertebrados (esponjas, cnidarios, gusanos, moluscos, artrópodos y equinodermos) con ejemplos de la costa y el campo de la Región.',
    flash=[
        'Animales: pluricelulares, heterótrofos, casi todos se desplazan.',
        'Invertebrados: sin columna vertebral (más del 95 % de las especies).',
        'Moluscos: cuerpo blando y concha (no siempre).',
        'Artrópodos: exoesqueleto y patas articuladas; mudan.',
        'Insectos 6 patas; arácnidos 8; crustáceos 10 o más.',
    ],
    cero=[
        'La mayoría de los animales son pequeños y sin huesos.',
        'En la orilla de la playa encontramos muchos invertebrados.',
        'Las abejas son imprescindibles para la polinización.',
    ],
    fondo=[
        ('Los animales', r'''<p>Son seres <b>pluricelulares</b>, <b>heterótrofos</b>, con células sin pared, y la mayoría se desplaza y tiene órganos de los sentidos. Se dividen en <b>vertebrados</b> (con columna vertebral) e <b>invertebrados</b>. Simetría: radial (medusa) o bilateral (casi todos).</p>'''),
        ('Grupos', r'''<p><b>Poríferos</b> (esponjas), <b>cnidarios</b> (medusas, como la «aguamala» y la medusa huevo frito del Mar Menor, anémonas, corales), <b>gusanos</b> (planos como la tenia, cilíndricos como la lombriz intestinal, anillados como la lombriz de tierra), <b>moluscos</b> (gasterópodos: caracol; bivalvos: mejillón, almeja; cefalópodos: pulpo, sepia), <b>equinodermos</b> (erizo y estrella de mar) y <b>artrópodos</b>.</p>'''),
        ('Artrópodos', r'''<p>Tienen el cuerpo cubierto por un <b>exoesqueleto</b> y <b>patas articuladas</b>; para crecer deben <b>mudar</b>. <b>Insectos</b>: tres partes (cabeza, tórax y abdomen), 6 patas, antenas y casi siempre alas; muchos sufren metamorfosis (mariposa, abeja). <b>Arácnidos</b>: 8 patas y sin antenas. <b>Crustáceos</b>: dos pares de antenas, casi todos acuáticos (langostino del Mar Menor). <b>Miriápodos</b>: muchísimas patas.</p>
<div class="box trap"><b>Cuidado</b> Las arañas no son insectos: tienen ocho patas y no tienen antenas.</div>'''),
    ],
    reel='bg1e-t9-invertebrados', sim=('invertebrado', '¿Qué invertebrado es?', 'Lee la descripción de un animal y elige su grupo.'),
    ejemplos=[
        dict(t='Insecto', enun='¿Es la araña un insecto? Justifica.',
             sol='<p>Cuenta patas y antenas.</p><p class="sol-ok">No: tiene 8 patas, dos partes del cuerpo y no tiene antenas; es un arácnido.</p>'),
        dict(t='Moluscos', enun='¿Qué tienen en común un caracol, un mejillón y un pulpo?',
             sol='<p>Mira el cuerpo.</p><p class="sol-ok">Son moluscos: cuerpo blando con pie muscular; el pulpo perdió la concha externa.</p>'),
        dict(t='Muda', enun='¿Por qué los saltamontes mudan?',
             sol='<p>Exoesqueleto rígido.</p><p class="sol-ok">Porque su exoesqueleto no crece: para aumentar de tamaño se desprenden de él y forman uno nuevo.</p>'),
    ],
    test=[
        dict(q='Un animal con 6 patas, antenas y alas es…', o=[
            ('un insecto', True, 'Mosca, abeja…'),
            ('un arácnido', False, '8 patas.'),
            ('un crustáceo', False, '10 patas o más.'),
            ('un molusco', False, 'Sin patas articuladas.')]),
        dict(q='La medusa es un…', o=[
            ('cnidario', True, 'Células urticantes.'),
            ('molusco', False, 'No.'),
            ('pez', False, 'No es vertebrado.'),
            ('equinodermo', False, 'No.')]),
        dict(q='El erizo de mar es un…', o=[
            ('equinodermo', True, 'Piel con púas.'),
            ('molusco', False, 'No.'),
            ('cnidario', False, 'No.'),
            ('crustáceo', False, 'No.')]),
        dict(q='Los artrópodos tienen…', o=[
            ('exoesqueleto y patas articuladas', True, 'Su nombre lo dice.'),
            ('columna vertebral', False, 'Son invertebrados.'),
            ('concha siempre', False, 'No.'),
            ('cuerpo sin simetría', False, 'No.')]),
    ],
    trucos=['6 insecto, 8 araña, 10 cangrejo.', 'Artro-podo = pata articulada.', 'Equino-dermo = piel de erizo.'],
    errores=['Llamar insecto a la araña.', 'Pensar que el pulpo es un pez.', 'Confundir medusa y equinodermo.'],
    videos=[('GfhI4OSWW1Q', 'Los invertebrados: poríferos y cnidarios (1.º ESO)', 'Manuel Greciano')],
    mas=r'''<p>Haz un inventario de invertebrados en un rincón del patio o un parque durante 15 minutos (sin capturarlos): fotografía o dibuja y clasifica al menos cinco.</p>''',
)
