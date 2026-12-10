from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Sólido', ['forma fija', 'hielo'], AC), ('Líquido', ['toma la forma', 'agua'], C2), ('Gas', ['ocupa todo', 'vapor'], C4)],
               label='Estados de la materia', bw=120, gap=40, h=80, size=14)
    rows = [('Filtrar', 'arena + agua', AC), ('Imantar', 'limaduras de hierro + arena', C2), ('Evaporar', 'sal + agua (salinas)', C4), ('Decantar', 'aceite + agua', C3), ('Tamizar', 'piedras + arena', C5)]
    f2 = tabla(rows, x2=110, size=15, label='Separar mezclas')
    return [('Sólido, líquido y gas', f1, 'Con calor: fusión (sólido → líquido) y evaporación (líquido → gas).'),
            ('Cada mezcla, su método', f2, 'En las salinas de San Pedro del Pinatar el sol evapora el agua y queda la sal.')]


T = dict(
    n=6, id='materia', titulo='La materia y sus cambios', bloque='Cultura científica', saberes=['A4'],
    objetivo='Describir propiedades de la materia (masa, volumen, densidad), sus estados y cambios de estado, distinguir mezclas homogéneas y heterogéneas y elegir el método para separarlas; reconocer cambios físicos y químicos.',
    flash=[
        'Materia: todo lo que tiene masa y ocupa volumen.',
        'Estados: sólido, líquido y gaseoso.',
        'Mezcla heterogénea: se distinguen los componentes. Homogénea: no.',
        'Separar: filtrar, decantar, imantar, evaporar, tamizar.',
        'Cambio químico: se forma una sustancia nueva (oxidarse, quemarse).',
    ],
    cero=[
        'Un globo pesa más inflado que desinflado: el aire es materia.',
        'El agua salada es una mezcla homogénea.',
        'Cuando un clavo se oxida, cambia de sustancia.',
    ],
    fondo=[
        ('Propiedades de la materia', r'''<p>La <b>masa</b> es la cantidad de materia (se mide en kg o g). El <b>volumen</b> es el espacio que ocupa (L, mL). La <b>densidad</b> relaciona las dos: el aceite flota sobre el agua porque es menos denso.</p>'''),
        ('Estados y cambios de estado', r'''<p>Al calentar: <b>fusión</b> (hielo → agua) y <b>evaporación</b> (agua → vapor). Al enfriar: <b>condensación</b> (vapor → gotas) y <b>solidificación</b> (agua → hielo).</p>
<p>Son <b>cambios físicos</b>: la sustancia sigue siendo la misma.</p>'''),
        ('Mezclas y cambios químicos', r'''<p>En una mezcla <b>heterogénea</b> se ven los componentes (arena y piedras); en una <b>homogénea</b>, no (agua con azúcar).</p>
<p>En un <b>cambio químico</b> aparecen sustancias nuevas: la madera que se quema, el hierro que se oxida, el bizcocho que se hornea.</p>
<div class="box trap"><b>Cuidado</b> Disolver azúcar no es un cambio químico: si evaporas el agua, el azúcar sigue ahí.</div>'''),
    ],
    reel='c5p-t6-materia', sim=('separa', '¿Cómo lo separo?', 'Elige el mejor método para separar cada mezcla.'),
    ejemplos=[
        dict(t='Separar', enun='Se te han caído clips en la arena del patio. ¿Cómo los separas?',
             sol='<p>Los clips son de acero (hierro).</p><p class="sol-ok">Con un imán.</p>'),
        dict(t='Cambio', enun='¿Es físico o químico? Hacer cubitos de hielo.',
             sol='<p>Sigue siendo agua.</p><p class="sol-ok">Físico (solidificación).</p>'),
        dict(t='Mezcla', enun='¿Qué tipo de mezcla es una ensalada?',
             sol='<p>Se distinguen los componentes.</p><p class="sol-ok">Heterogénea.</p>'),
    ],
    test=[
        dict(q='El paso de líquido a gas se llama…', o=[
            ('evaporación', True, 'Como el agua al hervir.'),
            ('fusión', False, 'Es de sólido a líquido.'),
            ('condensación', False, 'Es de gas a líquido.'),
            ('solidificación', False, 'Es de líquido a sólido.')]),
        dict(q='Para separar aceite y agua se puede…', o=[
            ('decantar', True, 'El aceite queda arriba.'),
            ('imantar', False, 'No son magnéticos.'),
            ('tamizar', False, 'Son líquidos.'),
            ('masticar', False, 'No.')]),
        dict(q='¿Cuál es un cambio químico?', o=[
            ('quemar un papel', True, 'Se forman cenizas y humo: sustancias nuevas.'),
            ('romper un papel', False, 'Sigue siendo papel.'),
            ('derretir chocolate', False, 'Sigue siendo chocolate.'),
            ('congelar zumo', False, 'Sigue siendo zumo.')]),
        dict(q='El agua del mar es una mezcla…', o=[
            ('homogénea', True, 'No se distingue la sal disuelta.'),
            ('heterogénea', False, 'No se ven los componentes.'),
            ('química', False, 'No es un tipo de mezcla.'),
            ('sólida', False, 'Es líquida.')]),
    ],
    trucos=['¿Se ven las partes? Heterogénea. ¿No? Homogénea.', '¿Hay sustancia nueva? Cambio químico.'],
    errores=['Pensar que el aire no es materia.', 'Confundir evaporación y condensación.', 'Creer que disolver es un cambio químico.'],
    videos=[('fxDKpEYAoSE', 'Estados de la materia: sólido, líquido y gaseoso', 'Smile and Learn - Español')],
    mas=r'''<p>Haz cristales de sal: disuelve sal en agua caliente, déjala en un plato al sol unos días y observa. En ESO estudiarás las sustancias y las reacciones químicas.</p>''',
)
