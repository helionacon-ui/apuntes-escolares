from svgs import *
from ._fig import tabla


def figs():
    rows = [('¿Lo necesito?', 'o solo me apetece ahora', C4), ('¿Lo puedo pedir?', 'prestar o compartir', C3), ('¿Dura?', 'mejor algo que no se rompa', AC), ('¿De dónde viene?', 'producto cercano y de temporada', C6), ('¿Envase?', 'mejor poco plástico', C2)]
    f1 = tabla(rows, x2=160, size=15, label='Antes de comprar')
    rows2 = [('Agua y comida', 'cada día', C2), ('Refugio', 'un lugar limpio y seguro', C3), ('Veterinario', 'vacunas y chip', AC), ('Cariño y ejercicio', 'paseos y juego', C6), ('Nunca', 'abandonar', C4)]
    f2 = tabla(rows2, x2=170, size=15, label='Cuidar a un animal')
    return [('Cinco preguntas', f1, 'Los anuncios quieren que compres: piensa antes de decidir.'),
            ('Los animales sienten', f2, 'Una mascota es una responsabilidad de muchos años.')]


T = dict(
    n=12, id='consumo', titulo='Consumo responsable y animales', bloque='Desarrollo sostenible y ética ambiental', saberes=['C2'],
    objetivo='Consumir con responsabilidad pensando en las personas y en el planeta, reconocer las técnicas de la publicidad y cuidar y respetar a los animales.',
    flash=[
        'Consumo responsable: comprar lo necesario.',
        'Mejor productos cercanos, de temporada y con poco envase.',
        'La publicidad quiere convencerte: piensa antes.',
        'Los animales sienten: merecen respeto y cuidado.',
        'Abandonar un animal es maltrato.',
    ],
    cero=[
        'La fruta de la huerta murciana en su temporada viaja menos.',
        'Un anuncio con tu personaje favorito no hace mejor el producto.',
        'Una mascota necesita cuidados todos los días, no solo cuando apetece.',
    ],
    fondo=[
        ('Consumir con cabeza', r'''<p>Cada cosa que compramos ha necesitado agua, energía y trabajo de otras personas. <b>Consumir con responsabilidad</b> es comprar lo que de verdad necesitamos, preferir productos <b>cercanos</b> y de <b>temporada</b>, con poco <b>envase</b>, y alargar la vida de las cosas reparándolas o compartiéndolas.</p>'''),
        ('La publicidad', r'''<p>La <b>publicidad</b> intenta que deseemos un producto: usa personajes famosos, música pegadiza, colores llamativos o frases como «¡solo hoy!». Antes de pedir algo, pregúntate si lo necesitas o si solo te lo ha hecho desear un anuncio.</p>'''),
        ('Respeto a los animales', r'''<p>Los animales <b>sienten</b> dolor, miedo y alegría. Tener una mascota es una responsabilidad: comida, agua, veterinario, paseos y cariño durante toda su vida. <b>Abandonarla</b> es maltrato y está castigado por la ley. También respetamos a los animales salvajes: no se molestan ni se sacan de su hábitat.</p>
<div class="box tip"><b>Idea</b> Antes de pedir una mascota, habla en familia: ¿quién la cuidará cada día y en vacaciones?</div>'''),
    ],
    reel='v5p-t12-consumo', sim=('consumo', '¿Compra responsable?', 'Lee cada decisión de compra y valora si es responsable, mejorable o poco responsable.'),
    ejemplos=[
        dict(t='Comprar', enun='Quieres unas zapatillas nuevas, pero las tuyas están bien. ¿Qué te preguntas?',
             sol='<p>Necesidad o deseo.</p><p class="sol-ok">«¿Las necesito o solo me las ha hecho desear un anuncio?»</p>'),
        dict(t='Productos', enun='En diciembre, ¿qué es más responsable: naranjas de la Región o fresas traídas en avión?',
             sol='<p>Cercanía y temporada.</p><p class="sol-ok">Las naranjas: son de temporada y viajan menos.</p>'),
        dict(t='Animales', enun='Un vecino quiere dejar a su perro en la calle porque se va de vacaciones. ¿Qué le dirías?',
             sol='<p>Abandonar es maltrato.</p><p class="sol-ok">Que busque quien lo cuide o una residencia, y que abandonarlo está prohibido.</p>'),
    ],
    test=[
        dict(q='Consumir con responsabilidad es…', o=[
            ('comprar lo que necesitamos', True, 'Pensando en el planeta.'),
            ('comprar todo lo que anuncian', False, 'No.'),
            ('tirar las cosas enseguida', False, 'No.'),
            ('no pensar', False, 'No.')]),
        dict(q='Un producto de temporada y cercano…', o=[
            ('viaja menos y contamina menos', True, 'Más sostenible.'),
            ('siempre es peor', False, 'No.'),
            ('viene en avión', False, 'No.'),
            ('no existe', False, 'Sí existe.')]),
        dict(q='La publicidad sirve para…', o=[
            ('convencernos de comprar', True, 'Hay que pensar antes.'),
            ('decir siempre la verdad completa', False, 'No siempre.'),
            ('enseñar matemáticas', False, 'No.'),
            ('nada', False, 'Tiene un objetivo.')]),
        dict(q='Abandonar a una mascota es…', o=[
            ('maltrato', True, 'Castigado por la ley.'),
            ('normal en vacaciones', False, 'Nunca.'),
            ('un juego', False, 'No.'),
            ('bueno para el animal', False, 'No.')]),
    ],
    trucos=['¿Lo necesito o lo deseo?', 'Mascota: compromiso para toda su vida.'],
    errores=['Comprar por impulso después de un anuncio.', 'Tirar lo que se puede reparar.', 'Pedir una mascota sin pensar quién la cuidará.'],
    videos=[('FLVCLv3LdUs', 'Objetivos de Desarrollo Sostenible: ¿qué son los ODS?', 'Smile and Learn - Español')],
    mas=r'''<p>Haz una lista de la compra con tu familia y marca los productos de la Región y de temporada. Visita con tu familia un mercado de abastos.</p>''',
)
