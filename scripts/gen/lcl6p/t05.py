from svgs import *
from ._fig import tabla


def figs():
    rows = [('Qué', 'lo que ha pasado', AC), ('Quién', 'los protagonistas', C2), ('Cuándo', 'el momento', C3), ('Dónde', 'el lugar', C4), ('Cómo', 'de qué manera', C5), ('Por qué', 'la causa', C6)]
    f1 = tabla(rows, w=300, x2=90, size=15, label='Las seis preguntas de la noticia')
    rows2 = [('¿Quién lo firma?', 'autor o institución conocida', AC), ('¿Es reciente?', 'busca la fecha', C2), ('¿Lo dicen otras?', 'compara al menos dos fuentes', C3),
             ('¿Quiere venderte algo?', 'puede ser publicidad', C4), ('¿Te pide datos?', 'no los des; avisa a un adulto', C5)]
    f2 = tabla(rows2, x2=170, size=13.5, label='¿Es fiable esta información?')
    return [('La noticia responde a seis preguntas', f1, 'El titular resume lo más importante; la entradilla responde a las preguntas básicas.'),
            ('Navegar con cabeza', f2, 'Ante la duda, pregunta a un adulto antes de creer o compartir algo.')]


T = dict(
    n=5, id='medios', titulo='Los medios, la publicidad e internet', bloque='Comunicación', saberes=['B5'],
    objetivo='Reconocer las partes de una noticia, distinguir información, opinión y publicidad, buscar información en fuentes fiables y usar internet de forma segura y respetuosa.',
    flash=[
        'Noticia: titular, entradilla y cuerpo.',
        'Responde a qué, quién, cuándo, dónde, cómo y por qué.',
        'La publicidad quiere convencernos para comprar.',
        'Fuente fiable: autor conocido, fecha y otras fuentes que dicen lo mismo.',
        'En internet no se dan datos personales.',
    ],
    cero=[
        'Un periódico digital, la radio y la televisión son medios de comunicación.',
        'Un anuncio de zapatillas con un deportista famoso es publicidad.',
        'Hay noticias falsas que parecen verdaderas.',
    ],
    fondo=[
        ('La noticia', r'''<p>Una <b>noticia</b> informa de un hecho reciente e interesante. Tiene tres partes:</p>
<ul><li><b>Titular</b>: frase corta que llama la atención.</li><li><b>Entradilla</b>: el primer párrafo, con lo más importante.</li><li><b>Cuerpo</b>: los detalles, de más a menos importantes.</li></ul>
<p>Debe ser <b>objetiva</b>: cuenta hechos, no opiniones.</p>'''),
        ('Información, opinión y publicidad', r'''<ul><li><b>Información</b>: hechos comprobables. «El ayuntamiento ha plantado 200 árboles».</li><li><b>Opinión</b>: lo que alguien piensa. «Faltan muchos más árboles».</li><li><b>Publicidad</b>: quiere que compres o hagas algo. Usa eslóganes, música, colores y famosos.</li></ul>
<div class="box key"><b>Idea clave</b> Pregúntate siempre: ¿me informa, me da una opinión o me quiere vender algo?</div>'''),
        ('Buscar información', r'''<p>Para un trabajo de clase:</p><ol><li>Escribe palabras clave en un buscador infantil o en una enciclopedia.</li><li>Elige páginas de instituciones, museos o medios conocidos.</li><li>Compara al menos dos fuentes.</li><li>Escribe la información <b>con tus palabras</b> y di de dónde la has sacado.</li></ol>'''),
        ('Internet seguro', r'''<ul><li>No compartas tu nombre completo, dirección, colegio ni fotos con desconocidos.</li><li>No abras enlaces de mensajes extraños.</li><li>Si algo te hace sentir mal, cuéntaselo a un adulto de confianza.</li><li>Trata a los demás con el mismo respeto que en persona.</li></ul>
<div class="box trap"><b>Cuidado</b> Antes de reenviar un mensaje, comprueba si es verdad.</div>'''),
    ],
    reel='l6p-t5-medios', sim=('noticia', 'Construye una noticia', 'Elige las respuestas a las seis preguntas y verás el titular y la entradilla que salen.'),
    ejemplos=[
        dict(t='Noticia', enun='Escribe un titular para: «El sábado, 80 voluntarios recogieron 300 kg de basura en una playa de Águilas».',
             sol='<p>Corto y con lo esencial.</p><p class="sol-ok">«80 voluntarios limpian una playa de Águilas».</p>'),
        dict(t='Distinguir', enun='¿Información, opinión o publicidad? «¡Prueba el nuevo yogur Supercrema y sé el más fuerte!».',
             sol='<p>Quiere que lo compres y exagera.</p><p class="sol-ok">Publicidad.</p>'),
        dict(t='Fiabilidad', enun='Un mensaje dice: «Mañana no hay clase en toda España. ¡Reenvía!». No tiene fecha ni firma. ¿Qué haces?',
             sol='<p>No tiene fuente ni fecha y pide reenviar.</p><p class="sol-ok">No reenviarlo y preguntar a un adulto o al colegio.</p>'),
    ],
    test=[
        dict(q='La entradilla de una noticia es…', o=[
            ('el primer párrafo con lo más importante', True, 'Resume la noticia.'),
            ('el titular', False, 'El titular va antes.'),
            ('la opinión del periodista', False, 'La noticia no opina.'),
            ('la foto', False, 'No.')]),
        dict(q='«Creo que el nuevo parque es precioso» es…', o=[
            ('una opinión', True, 'Dice lo que alguien piensa.'),
            ('una información', False, 'No es un hecho comprobable.'),
            ('publicidad', False, 'No vende nada.'),
            ('una entradilla', False, 'No.')]),
        dict(q='Una web es más fiable si…', o=[
            ('tiene autor conocido y fecha', True, 'Se sabe quién responde.'),
            ('tiene muchos colores', False, 'Eso no la hace fiable.'),
            ('te pide tus datos', False, 'Mala señal.'),
            ('la comparte mucha gente', False, 'Las falsas también se comparten mucho.')]),
        dict(q='Si un desconocido te pide una foto por internet…', o=[
            ('no la envías y avisas a un adulto', True, 'Es lo más seguro.'),
            ('se la envías si es simpático', False, 'Nunca.'),
            ('le das tu dirección', False, 'Nunca.'),
            ('le preguntas su edad y decides', False, 'Mejor avisar a un adulto.')]),
    ],
    trucos=['Busca la fecha y el autor antes de creer una información.', 'En publicidad, fíjate en lo que no dicen.'],
    errores=['Copiar y pegar sin entender ni citar.', 'Creer un titular sin leer la noticia.', 'Compartir datos personales.'],
    videos=[('pEfxZpAjO7k', 'La publicidad para niños', 'Mister Peter')],
    mas=r'''<p>Haced en clase un periódico mural con noticias del barrio. En ESO estudiarás otros géneros periodísticos, como la entrevista y el artículo de opinión.</p>''',
)
