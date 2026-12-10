from svgs import *
from ._fig import tabla


def figs():
    rows = [('Mirar', 'a quien habla', AC), ('Esperar', 'mi turno', C2), ('Pensar', 'lo que voy a decir', C3), ('Hablar', 'claro, sin gritar', C4), ('Respetar', 'otras opiniones', C6)]
    f1 = tabla(rows, x2=110, size=15, label='Normas para conversar')
    rows2 = [('Inicio', 'saludo y tema', AC), ('Desarrollo', 'tres ideas con ejemplos', C3), ('Final', 'resumen y gracias', C6)]
    f2 = tabla(rows2, x2=120, size=15, label='Una exposición en clase')
    return [('Escuchar también es comunicar', f1, 'Escuchar bien es mirar, estar en silencio y entender.'),
            ('Hablar ante la clase', f2, 'Ensaya en casa delante de tu familia.')]


T = dict(
    n=2, id='hablar-escuchar', titulo='Hablar y escuchar', bloque='Comunicación', saberes=['B2'],
    objetivo='Escuchar con atención, respetar el turno de palabra, contar experiencias con orden y preparar una exposición oral breve ante la clase.',
    flash=[
        'Escuchar: mirar a quien habla y no interrumpir.',
        'Pedir el turno levantando la mano.',
        'Hablar claro, despacio y con voz adecuada.',
        'Para contar algo: primero, después, al final.',
        'Exposición: inicio, desarrollo y final.',
    ],
    cero=[
        'En la asamblea de clase cada uno habla cuando le toca.',
        'Contar lo que hiciste el fin de semana es una narración oral.',
        'Si miras al público al hablar, te entienden mejor.',
    ],
    fondo=[
        ('Conversar', r'''<p>En una conversación todos hablan y todos escuchan. Para que funcione: <b>escucha</b> mirando a quien habla, <b>espera tu turno</b>, habla con un tono adecuado y <b>respeta</b> las opiniones distintas. Si no entiendes algo, pregunta: «¿Puedes repetirlo?».</p>'''),
        ('Contar con orden', r'''<p>Para contar una experiencia usa palabras de orden: <b>primero</b>, <b>después</b>, <b>luego</b>, <b>al final</b>. Así quien escucha no se pierde. Di también <b>dónde</b> y <b>cuándo</b> pasó y <b>cómo te sentiste</b>.</p>'''),
        ('Exponer', r'''<p>Una <b>exposición</b> tiene tres partes: un <b>inicio</b> (saludo y tema), un <b>desarrollo</b> (dos o tres ideas con ejemplos) y un <b>final</b> (resumen y «gracias por escuchar»). Prepara una tarjeta con palabras clave, no lo leas todo.</p>
<div class="box tip"><b>Truco</b> Respira hondo antes de empezar y busca con la mirada una cara amiga.</div>'''),
    ],
    reel='l3p-t2-hablar', sim=('exposicion', 'Planifica tu exposición', 'Elige un tema y cuántos minutos tienes. Verás un guion con el tiempo de cada parte.'),
    ejemplos=[
        dict(t='Ordenar', enun='Ordena para contar una excursión: «al final volvimos en autobús», «primero visitamos el Teatro Romano», «después comimos en el puerto».',
             sol='<p>Fíjate en las palabras de orden.</p><p class="sol-ok">Primero visitamos el Teatro Romano, después comimos en el puerto y al final volvimos en autobús.</p>'),
        dict(t='Respeto', enun='En un debate, un compañero opina distinto que tú. ¿Cómo empiezas tu respuesta?',
             sol='<p>Con respeto.</p><p class="sol-ok">«Entiendo lo que dices, pero yo pienso que…»</p>'),
        dict(t='Exposición', enun='Prepara el inicio de una exposición sobre tu animal favorito.',
             sol='<p>Saludo y tema.</p><p class="sol-ok">«Buenos días. Hoy os voy a hablar del caballito de mar, que vive en el Mar Menor.»</p>'),
    ],
    test=[
        dict(q='Para hablar en clase…', o=[
            ('levanto la mano y espero mi turno', True, 'Así todos se oyen.'),
            ('grito más que nadie', False, 'No.'),
            ('interrumpo', False, 'No.'),
            ('hablo de espaldas', False, 'No.')]),
        dict(q='¿Qué palabra ordena un relato?', o=[
            ('después', True, 'Indica orden.'),
            ('azul', False, 'No.'),
            ('mesa', False, 'No.'),
            ('rápido', False, 'No.')]),
        dict(q='La última parte de una exposición es…', o=[
            ('el final con un resumen', True, 'Y dar las gracias.'),
            ('el saludo', False, 'Es el inicio.'),
            ('el título', False, 'No.'),
            ('las preguntas del profesor', False, 'No es una parte tuya.')]),
        dict(q='Escuchar bien es…', o=[
            ('mirar a quien habla y atender', True, 'Escucha activa.'),
            ('pensar en otra cosa', False, 'No.'),
            ('jugar con el lápiz', False, 'No.'),
            ('hablar a la vez', False, 'No.')]),
    ],
    trucos=['Primero, después, al final.', 'Tarjeta con palabras clave, no un texto entero.'],
    errores=['Leer la exposición sin mirar al público.', 'Hablar muy deprisa.', 'Interrumpir.'],
    videos=[('y8gc0I75J3U', 'Técnicas para hablar en público', 'Teacher Kerly Pabón')],
    mas=r'''<p>Graba con permiso de tu familia un audio contando un cuento y escúchate: ¿se entiende bien?</p>''',
)
