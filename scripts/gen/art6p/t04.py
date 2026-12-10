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
    objetivo='Elegir la técnica y el material adecuados para cada trabajo, distinguir técnicas secas y húmedas, en dos y en tres dimensiones, y reutilizar materiales con creatividad y seguridad.',
    flash=[
        'Técnicas secas: lápiz, ceras, pastel, rotulador.',
        'Técnicas húmedas: acuarela (transparente) y témpera (opaca).',
        'Collage: componer pegando papeles, telas o fotos.',
        'Volumen: modelar, construir, tallar, papel maché.',
        'Material reciclado: arte que también cuida el planeta.',
    ],
    cero=[
        'Con ceras sobre papel y acuarela encima, la cera repele el agua: es una técnica mixta.',
        'Un rollo de papel higiénico puede convertirse en un castillo.',
        'La plastilina se modela con las manos; el barro, además, se puede cocer.',
    ],
    fondo=[
        ('Dibujar y pintar', r'''<p>Las <b>técnicas secas</b> no necesitan agua: lápiz de grafito (más blando = más oscuro), lápices de colores, ceras, pastel y rotuladores. Las <b>técnicas húmedas</b> se mezclan con agua: la <b>acuarela</b> es transparente y se pinta de claro a oscuro; la <b>témpera</b> es opaca y cubre lo que hay debajo.</p>
<p>El <b>collage</b> consiste en pegar papeles, revistas, telas o fotos para crear una imagen nueva.</p>'''),
        ('El volumen', r'''<p>Con el <b>modelado</b> se da forma a una masa blanda (barro, plastilina, pasta de papel). Con la <b>construcción</b> se unen piezas (cartón, palillos, tapones). Con la <b>talla</b> se quita material de un bloque.</p>
<p>En Lorca, Totana y otras localidades hay tradición alfarera: botijos, cántaros y figuras de barro.</p>'''),
        ('Seguridad y orden', r'''<p>Usa tijeras de punta redonda, protege la mesa, lava los pinceles al terminar y no te lleves materiales a la boca. Las herramientas de corte, siempre con un adulto.</p>
<div class="box tip"><b>Idea</b> Guarda una caja con materiales de reciclaje: tapones, cartones, telas, botones. ¡Son un tesoro!</div>'''),
    ],
    reel='a6p-t4-tecnicas', sim=('tecnicas', '¿Qué técnica es?', 'Lee la descripción y elige la técnica correcta.'),
    ejemplos=[
        dict(t='Elegir', enun='Quieres pintar un cielo transparente, con nubes que dejen ver el blanco del papel. ¿Qué técnica usas?',
             sol='<p>Hace falta una técnica transparente.</p><p class="sol-ok">Acuarela, dejando sin pintar las nubes.</p>'),
        dict(t='Volumen', enun='Tienes que hacer una máscara para el carnaval. ¿Qué técnica de volumen es adecuada?',
             sol='<p>Debe ser ligera y resistente.</p><p class="sol-ok">Papel maché sobre un globo o un molde.</p>'),
        dict(t='Mixta', enun='Dibujas peces con cera blanca y luego pintas encima con acuarela azul. ¿Qué ocurre?',
             sol='<p>La cera repele el agua.</p><p class="sol-ok">Los peces aparecen blancos sobre el mar azul: técnica mixta.</p>'),
    ],
    test=[
        dict(q='¿Qué técnica es transparente?', o=[
            ('acuarela', True, 'Deja ver el papel.'),
            ('témpera', False, 'Es opaca.'),
            ('cera', False, 'Es seca.'),
            ('collage', False, 'Es pegar.')]),
        dict(q='¿Cuál es una técnica seca?', o=[
            ('el pastel', True, 'No usa agua.'),
            ('la acuarela', False, 'Es húmeda.'),
            ('la témpera', False, 'Es húmeda.'),
            ('el barro mojado', False, 'Es modelado.')]),
        dict(q='Modelar es…', o=[
            ('dar forma a una masa blanda', True, 'Como el barro.'),
            ('pegar papeles', False, 'Eso es collage.'),
            ('pintar con agua', False, 'No.'),
            ('hacer fotos', False, 'No.')]),
        dict(q='Las figuras de Salzillo son de…', o=[
            ('madera tallada y pintada', True, 'Madera policromada.'),
            ('plástico', False, 'No.'),
            ('papel', False, 'No.'),
            ('hierro', False, 'No.')]),
    ],
    trucos=['Acuarela: de claro a oscuro. Témpera: puedes tapar errores.', 'Para que el papel no se ondule con agua, usa papel grueso.'],
    errores=['Pintar con acuarela sobre papel muy fino.', 'Mezclar todos los colores en el agua del pincel: se ensucian.', 'Usar cúter sin un adulto.'],
    videos=[('jWMtPOS6zpg', 'Técnicas y materiales de pintura: acuarela, témpera, pastel, ceras y lápices', 'Infantil Pintar con Marta')],
    mas=r'''<p>Visita un taller de alfarería o un museo con esculturas y fíjate en el material. Prueba técnicas mixtas: cera y acuarela, collage y rotulador.</p>''',
)
