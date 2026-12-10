from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Sólido', ['hielo', 'forma fija'], C2), ('Líquido', ['agua', 'toma la forma'], AC), ('Gas', ['vapor', 'se esparce'], C4)], label='Estados del agua', bw=120, gap=30, h=78, size=14)
    rows = [('Renovables', 'Sol, viento, agua', C6), ('No renovables', 'petróleo, carbón, gas', C4), ('Ahorrar', 'apagar luces y aparatos', AC)]
    f2 = tabla(rows, x2=130, size=15, label='Fuentes de energía')
    return [('Sólido, líquido y gas', f1, 'Calentando: fusión y evaporación. Enfriando: condensación y solidificación.'),
            ('La energía', f2, 'En la Región hay grandes plantas solares porque tenemos muchas horas de sol.')]


T = dict(
    n=7, id='materia', titulo='La materia y la energía', bloque='Cultura científica', saberes=['A4', 'C4'],
    objetivo='Reconocer propiedades de los materiales, los estados del agua y sus cambios, hacer mezclas sencillas y distinguir las fuentes de energía renovables y no renovables, proponiendo formas de ahorrar.',
    flash=[
        'Materia: todo lo que tiene masa y ocupa lugar.',
        'Sólido, líquido y gas.',
        'Materiales: duros, flexibles, transparentes…',
        'Energía renovable: Sol, viento, agua.',
        'Ahorrar energía: apagar lo que no usamos.',
    ],
    cero=[
        'Un polo se derrite al sol: pasa de sólido a líquido.',
        'El vidrio es transparente; la madera, no.',
        'Los molinos de viento producen electricidad.',
    ],
    fondo=[
        ('Materiales y propiedades', r'''<p>Los objetos están hechos de <b>materiales</b>: madera, metal, plástico, vidrio, papel, tela. Cada uno tiene <b>propiedades</b>: duro o blando, flexible o rígido, transparente u opaco, impermeable… Elegimos el material según para qué lo queremos.</p>'''),
        ('Estados y mezclas', r'''<p>El agua puede estar en estado <b>sólido</b> (hielo), <b>líquido</b> o <b>gaseoso</b> (vapor). Al calentarla se <b>funde</b> y se <b>evapora</b>; al enfriarla se <b>condensa</b> y se <b>solidifica</b>. Al mezclar sustancias, unas se disuelven (sal en agua) y otras no (arena en agua).</p>'''),
        ('La energía', r'''<p>La energía hace que las cosas funcionen, se muevan o se calienten. Las fuentes <b>renovables</b> no se agotan (solar, eólica, hidráulica); las <b>no renovables</b> sí (petróleo, carbón, gas) y contaminan más.</p>
<div class="box tip"><b>Ahorra</b> Apaga la luz al salir, desenchufa los cargadores y aprovecha la luz del día.</div>'''),
    ],
    reel='c4p-t7-materia', sim=('energias', '¿Renovable o no?', 'Clasifica cada fuente de energía y descubre por qué.'),
    ejemplos=[
        dict(t='Material', enun='¿De qué material harías una ventana? ¿Por qué?',
             sol='<p>Propiedad clave.</p><p class="sol-ok">De vidrio, porque es transparente y deja pasar la luz.</p>'),
        dict(t='Estado', enun='¿Qué le pasa al agua de un charco en un día de calor?',
             sol='<p>Pasa a gas.</p><p class="sol-ok">Se evapora.</p>'),
        dict(t='Mezcla', enun='Mezclas agua con azúcar y agua con aceite. ¿Qué observas?',
             sol='<p>Se disuelve o no.</p><p class="sol-ok">El azúcar se disuelve; el aceite queda flotando encima.</p>'),
    ],
    test=[
        dict(q='El hielo es agua en estado…', o=[
            ('sólido', True, 'Forma fija.'),
            ('líquido', False, 'No.'),
            ('gaseoso', False, 'Eso es el vapor.'),
            ('eléctrico', False, 'No existe.')]),
        dict(q='¿Cuál es una energía renovable?', o=[
            ('la solar', True, 'El Sol no se agota.'),
            ('el carbón', False, 'Se agota.'),
            ('el petróleo', False, 'Se agota.'),
            ('el gas natural', False, 'Se agota.')]),
        dict(q='Un material que no deja pasar el agua es…', o=[
            ('impermeable', True, 'Como un chubasquero.'),
            ('transparente', False, 'Deja pasar la luz.'),
            ('flexible', False, 'Se dobla.'),
            ('frágil', False, 'Se rompe.')]),
        dict(q='Cuando el vapor se enfría y forma gotas se llama…', o=[
            ('condensación', True, 'Como en un espejo del baño.'),
            ('fusión', False, 'Es de sólido a líquido.'),
            ('evaporación', False, 'Es de líquido a gas.'),
            ('solidificación', False, 'Es de líquido a sólido.')]),
    ],
    trucos=['Calor: sólido → líquido → gas.', 'Renovable = se renueva sola.'],
    errores=['Dejar aparatos encendidos sin usar.', 'Pensar que el vapor desaparece.', 'Confundir transparente y blanco.'],
    videos=[('aINlFT1m-sM', 'Tipos de energías: renovables y no renovables', 'Smile and Learn - Español')],
    mas=r'''<p>Busca en casa objetos de cinco materiales distintos y escribe una propiedad de cada uno.</p>''',
)
