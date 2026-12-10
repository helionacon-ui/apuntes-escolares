from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Célula', ['unidad básica', 'de la vida'], AC), ('Tejido', ['células iguales', 'con una función'], C2), ('Órgano', ['varios tejidos', 'ej.: estómago'], C3),
                ('Aparato o sistema', ['órganos que', 'cooperan'], C4), ('Organismo', ['el cuerpo', 'completo'], C5)], label='Niveles de organización', bw=118, h=76, filas=1)
    rows = [('Epitelial', 'recubre y protege: piel, mucosas', AC), ('Conectivo', 'une y sostiene: hueso, cartílago, sangre, grasa', C2), ('Muscular', 'se contrae: esquelético, liso, cardíaco', C3),
            ('Nervioso', 'recibe y transmite impulsos: neuronas', C4)]
    f2 = tabla(rows, x2=120, size=12.5, label='Los cuatro tipos de tejido')
    return [('De la célula al organismo', f1, 'Cada nivel tiene propiedades nuevas que no tienen sus partes por separado.'),
            ('Tejidos', f2, 'Todos los órganos están formados por combinaciones de estos cuatro tejidos.')]


T = dict(
    n=2, id='organizacion', titulo='La organización del cuerpo humano', bloque='El cuerpo humano', saberes=['C1'],
    objetivo='Describir los niveles de organización del cuerpo humano, reconocer las partes de la célula animal y los cuatro tipos de tejido, y relacionar aparatos y sistemas con las funciones vitales.',
    flash=[
        'Niveles: célula → tejido → órgano → aparato o sistema → organismo.',
        'Célula animal: membrana, citoplasma, núcleo, mitocondrias, ribosomas…',
        'Cuatro tejidos: epitelial, conectivo, muscular y nervioso.',
        'Funciones vitales: nutrición, relación y reproducción.',
        'El cuerpo tiene del orden de 3 · 10¹³ células (unos 30 billones).',
    ],
    cero=[
        'Todo ser vivo está hecho de células, igual que una casa de ladrillos.',
        'Las células se especializan: una neurona no se parece a un glóbulo rojo.',
        'Cada aparato se encarga de una tarea, pero todos trabajan coordinados.',
    ],
    fondo=[
        ('La célula humana', r'''<p>Es <b>eucariota</b> y <b>animal</b>: tiene núcleo con el ADN, membrana plasmática, citoplasma y orgánulos como las <b>mitocondrias</b> (obtienen energía), los <b>ribosomas</b> (fabrican proteínas), el retículo endoplasmático y el aparato de Golgi. No tiene pared celular ni cloroplastos. Las células se diferencian: un <b>glóbulo rojo</b> maduro pierde el núcleo para llevar más oxígeno; una <b>neurona</b> tiene prolongaciones de hasta un metro.</p>'''),
        ('Tejidos y órganos', r'''<p>Un <b>tejido</b> es un conjunto de células parecidas que hacen una misma función. Un <b>órgano</b> combina varios tejidos: el estómago tiene epitelio (mucosa), músculo liso, tejido conectivo y nervios. Varios órganos forman un <b>aparato</b> (digestivo, respiratorio…) o un <b>sistema</b> (nervioso, endocrino, inmunitario).</p>'''),
        ('Funciones vitales', r'''<p><b>Nutrición</b>: aparatos digestivo, respiratorio, circulatorio y excretor. <b>Relación</b>: sistema nervioso, órganos de los sentidos, sistema endocrino y aparato locomotor. <b>Reproducción</b>: aparatos reproductores. Las <b>células madre</b> pueden convertirse en otros tipos celulares; se investigan para regenerar tejidos.</p>
<div class="box trap"><b>Cuidado</b> Aparato y sistema se usan casi como sinónimos, pero los sistemas suelen tener órganos de un solo tipo de tejido predominante (nervioso, muscular).</div>'''),
    ],
    reel='bg3-t2-organizacion', sim=('niveles', 'Del átomo al organismo', 'Elige un nivel de organización: verás un ejemplo del cuerpo humano, su tamaño aproximado y qué lo forma.'),
    ejemplos=[
        dict(t='Ordenar niveles', enun='Ordena de menor a mayor: corazón, cardiomiocito (célula muscular cardíaca), aparato circulatorio, tejido muscular cardíaco.',
             sol='<p>Célula → tejido → órgano → aparato.</p><p class="sol-ok">Cardiomiocito, tejido muscular cardíaco, corazón, aparato circulatorio.</p>'),
        dict(t='Identificar tejido', enun='¿Qué tipo de tejido es la sangre?',
             sol='<p>Tiene células (glóbulos) en una matriz líquida (plasma): es un tejido conectivo especial.</p><p class="sol-ok">Conectivo.</p>'),
        dict(t='Relacionar', enun='Un futbolista del FC Cartagena corre tras el balón. Nombra tres aparatos o sistemas que actúan y su función.',
             sol='<p>Relación y nutrición a la vez.</p><p class="sol-ok">Nervioso (ve el balón y ordena el movimiento), locomotor (corre), respiratorio y circulatorio (llevan oxígeno a los músculos).</p>'),
    ],
    test=[
        dict(q='¿Qué orgánulo produce la energía de la célula?', o=[
            ('La mitocondria', True, 'Realiza la respiración celular.'),
            ('El ribosoma', False, 'Fabrica proteínas.'),
            ('El núcleo', False, 'Guarda el ADN.'),
            ('El cloroplasto', False, 'Las células animales no tienen.')]),
        dict(q='El tejido que recubre el cuerpo y los órganos es…', o=[
            ('epitelial', True, 'Piel y mucosas.'),
            ('nervioso', False, 'Transmite impulsos.'),
            ('muscular', False, 'Se contrae.'),
            ('óseo', False, 'Es un tejido conectivo.')]),
        dict(q='El estómago es un…', o=[
            ('órgano', True, 'Está formado por varios tejidos.'),
            ('tejido', False, 'Tiene varios tejidos.'),
            ('aparato', False, 'Es parte del aparato digestivo.'),
            ('organismo', False, 'No.')]),
        dict(q='¿Qué función vital realiza el aparato excretor?', o=[
            ('nutrición', True, 'Elimina los desechos del metabolismo.'),
            ('relación', False, 'No.'),
            ('reproducción', False, 'No.'),
            ('ninguna', False, 'Forma parte de la nutrición.')]),
    ],
    trucos=['Recuerda la secuencia con una comparación: ladrillo, pared, habitación, piso, edificio.', 'Asocia cada tejido con una palabra: cubrir, unir, mover, comunicar.', 'Dibuja una célula y rotula sus partes de memoria.'],
    errores=['Confundir órgano con aparato.', 'Decir que las células humanas tienen pared celular.', 'Pensar que la sangre no es un tejido.'],
    videos=[('vt5AuHSg0A0', 'Organización del cuerpo humano (parte 1)', 'YUCAAN')],
    mas=r'''<p>Observa al microscopio (o en fotografías del laboratorio de tu instituto) células de la mucosa de la boca teñidas con azul de metileno. Dibuja lo que ves y señala el núcleo y la membrana.</p>''',
)
