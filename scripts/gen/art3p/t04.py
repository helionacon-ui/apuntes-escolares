from svgs import *
from ._fig import tabla


def figs():
    rows = [('Lápiz de grafito', 'seco: líneas y sombras', MU), ('Ceras y pastel', 'seco: colores intensos', C4), ('Rotuladores', 'seco: color plano', C3),
            ('Acuarela', 'húmedo: transparente', C2), ('Témpera', 'húmedo: cubre bien', AC), ('Collage', 'pegar papeles y telas', C5)]
    f1 = tabla(rows, x2=170, size=15, label='Técnicas en dos dimensiones')
    rows2 = [('Modelado', 'barro o plastilina con las manos', C4), ('Papel maché', 'papel y cola sobre un molde', C3), ('Construcción', 'cartón y materiales reciclados', C6), ('Talla', 'quitar material (jabón, madera)', C5)]
    f2 = tabla(rows2, x2=150, size=15, label='Técnicas en tres dimensiones')
    return [('Secas y húmedas', f1, 'Las técnicas húmedas necesitan agua y un papel más grueso.'),
            ('Crear con volumen', f2, 'Salzillo tallaba la madera y después la pintaba: madera policromada.')]


T = dict(
    n=4, id='tecnicas', titulo='Técnicas y materiales', bloque='Creación e interpretación', saberes=['B3'],
    objetivo='Conocer y usar técnicas secas y húmedas, el collage y técnicas de volumen como el modelado y la construcción con materiales reciclados, cuidando el material.',
    flash=[
        'Secas: lápiz, ceras, rotuladores.',
        'Húmedas: témpera y acuarela.',
        'Collage: pegar papeles y telas.',
        'Volumen: plastilina, barro, cartón.',
        'Reciclar: crear con materiales usados.',
    ],
    cero=[
        'Las ceras dan colores muy intensos.',
        'La acuarela es transparente: se ve el papel.',
        'Con rollos de cartón puedes hacer un castillo.',
    ],
    fondo=[
        ('Técnicas secas y húmedas', r'''<p>Las técnicas <b>secas</b> no necesitan agua: <b>lápiz</b>, <b>lápices de colores</b>, <b>ceras</b> y <b>rotuladores</b>. Las <b>húmedas</b> sí: la <b>témpera</b> cubre bien y la <b>acuarela</b> es transparente. Con el <b>collage</b> pegamos papeles, telas o revistas.</p>'''),
        ('Crear con volumen', r'''<p>Con las manos podemos <b>modelar</b> plastilina o barro. Con cartón, tapones o botellas hacemos <b>construcciones</b>. Los imagineros de la Región, como Salzillo, <b>tallaban</b> la madera y después la pintaban.</p>'''),
        ('Cuidar el material', r'''<p>Protege la mesa con papel, usa un vaso de agua para limpiar el pincel, tapa los rotuladores y recoge al terminar. Reutilizar materiales es crear y cuidar el planeta a la vez.</p>
<div class="box tip"><b>Truco</b> Con la acuarela, pinta primero lo claro y después lo oscuro.</div>'''),
    ],
    reel='a3p-t4-tecnicas', sim=('tecnicas', '¿Qué técnica es?', 'Lee la descripción y elige la técnica correcta.'),
    ejemplos=[
        dict(t='Elegir', enun='Quieres pintar un cielo transparente con nubes. ¿Qué técnica usas?',
             sol='<p>Transparente y con agua.</p><p class="sol-ok">Acuarela.</p>'),
        dict(t='Collage', enun='¿Qué materiales usarías para un collage del mar?',
             sol='<p>Papeles y texturas.</p><p class="sol-ok">Papel de seda azul, revistas, arena y conchas pegadas.</p>'),
        dict(t='Reciclar', enun='Inventa un objeto artístico con una botella de plástico.',
             sol='<p>Usa la imaginación.</p><p class="sol-ok">Un pez decorado con papeles de colores o una maceta-erizo.</p>'),
    ],
    test=[
        dict(q='La témpera es una técnica…', o=[
            ('húmeda', True, 'Usa agua.'),
            ('seca', False, 'No.'),
            ('de volumen', False, 'No.'),
            ('digital', False, 'No.')]),
        dict(q='Pegar papeles y telas se llama…', o=[
            ('collage', True, 'De la palabra francesa para «pegar».'),
            ('acuarela', False, 'No.'),
            ('modelado', False, 'No.'),
            ('dibujo', False, 'No.')]),
        dict(q='¿Qué técnica es transparente?', o=[
            ('la acuarela', True, 'Deja ver el papel.'),
            ('la témpera', False, 'Cubre.'),
            ('las ceras', False, 'Cubren bastante.'),
            ('la plastilina', False, 'No.')]),
        dict(q='Modelar es…', o=[
            ('dar forma con las manos a la plastilina o al barro', True, 'Volumen.'),
            ('pintar con acuarela', False, 'No.'),
            ('recortar papeles', False, 'No.'),
            ('hacer fotos', False, 'No.')]),
    ],
    trucos=['Seca sin agua, húmeda con agua.', 'Claro primero, oscuro después.'],
    errores=['Dejar los rotuladores destapados.', 'Usar mucha agua con la témpera.', 'Tirar materiales que se pueden reutilizar.'],
    videos=[('jWMtPOS6zpg', 'Técnicas y materiales de pintura: acuarela, témpera, pastel, ceras y lápices', 'Infantil Pintar con Marta')],
    mas=r'''<p>Guarda en una caja materiales para reciclar (tapones, cartones, telas) y crea una escultura con tu familia.</p>''',
)
