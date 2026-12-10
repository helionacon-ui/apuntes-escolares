from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Emisor', ['quien envía', 'el mensaje'], AC), ('Mensaje', ['lo que', 'se cuenta'], C3), ('Receptor', ['quien lo', 'recibe'], C6)], label='Elementos de la comunicación', bw=120, gap=30, h=78, size=14)
    rows = [('Castellano', 'en toda España', AC), ('Catalán / valenciano', 'Cataluña, C. Valenciana, Baleares', C2), ('Gallego', 'Galicia', C3), ('Euskera', 'País Vasco y Navarra', C4)]
    f2 = tabla(rows, x2=180, size=15, label='Lenguas de España')
    return [('Comunicarse', f1, 'Nos comunicamos con palabras, pero también con gestos, dibujos y señales.'),
            ('Muchas lenguas', f2, 'En tu clase quizá se hablen también árabe, rumano, inglés o chino: ¡todas valen!')]


T = dict(
    n=1, id='comunicacion', titulo='La comunicación y las lenguas', bloque='Comunicación', saberes=['A1', 'B1'],
    objetivo='Reconocer los elementos de la comunicación, distinguir la comunicación oral y escrita, verbal y no verbal, adaptar la forma de hablar a cada situación y valorar las lenguas de España y de la clase.',
    flash=[
        'Emisor, mensaje y receptor.',
        'Comunicación oral (hablando) y escrita.',
        'Verbal (palabras) y no verbal (gestos, señales, dibujos).',
        'No hablamos igual a un amigo que a la directora.',
        'En España se hablan varias lenguas; todas merecen respeto.',
    ],
    cero=[
        'Cuando tu abuela te llama por teléfono, ella es la emisora y tú el receptor.',
        'Un semáforo en rojo comunica «para» sin palabras.',
        'En Murcia decimos «acho» con amigos, pero no en una carta a la alcaldesa.',
    ],
    fondo=[
        ('Cómo nos comunicamos', r'''<p>En toda comunicación hay un <b>emisor</b> (quien envía el mensaje), un <b>receptor</b> (quien lo recibe) y un <b>mensaje</b> (lo que se cuenta). La comunicación puede ser <b>oral</b> (hablando) o <b>escrita</b>, y <b>verbal</b> (con palabras) o <b>no verbal</b> (gestos, señales, dibujos, emoticonos).</p>'''),
        ('Formal e informal', r'''<p>Con la familia y los amigos usamos un lenguaje <b>informal</b>: «¡Hola! ¿Qué tal?». Con personas que no conocemos o en situaciones serias usamos un lenguaje <b>formal</b>: «Buenos días, ¿podría ayudarme?». Saber elegir es parte de hablar bien.</p>'''),
        ('Las lenguas', r'''<p>En España, el <b>castellano</b> es la lengua oficial de todo el país, y el <b>catalán</b> (valenciano en la Comunidad Valenciana), el <b>gallego</b> y el <b>euskera</b> son también oficiales en sus comunidades. En la Región de Murcia hablamos castellano con palabras propias, como «pésoles» (guisantes) o «bajoca» (judía verde).</p>
<div class="box tip"><b>Idea</b> Pregunta a tus compañeros cómo se dice «hola» en las lenguas de sus familias.</div>'''),
    ],
    reel='l3p-t1-comunicacion', sim=('registro', '¿Formal o informal?', 'Elige una situación y mira qué mensaje es el más adecuado y por qué.'),
    ejemplos=[
        dict(t='Elementos', enun='La maestra explica un problema a la clase. ¿Quién es el emisor y quién el receptor?',
             sol='<p>Quien habla y quien escucha.</p><p class="sol-ok">La maestra es la emisora; la clase, la receptora.</p>'),
        dict(t='No verbal', enun='Escribe dos ejemplos de comunicación no verbal.',
             sol='<p>Sin palabras.</p><p class="sol-ok">Un pulgar hacia arriba y una señal de tráfico.</p>'),
        dict(t='Formal', enun='Cambia a formal: «¡Eh, tú! ¿Dónde está el baño?»',
             sol='<p>Saludo y petición educada.</p><p class="sol-ok">«Perdone, ¿podría decirme dónde está el baño?»</p>'),
    ],
    test=[
        dict(q='Quien recibe el mensaje es el…', o=[
            ('receptor', True, 'Recibe.'),
            ('emisor', False, 'Envía.'),
            ('mensaje', False, 'Es lo que se cuenta.'),
            ('canal', False, 'Es el medio.')]),
        dict(q='Un guiño es comunicación…', o=[
            ('no verbal', True, 'Sin palabras.'),
            ('escrita', False, 'No.'),
            ('formal', False, 'No.'),
            ('oral', False, 'No se habla.')]),
        dict(q='¿Qué lengua es oficial en Galicia además del castellano?', o=[
            ('el gallego', True, 'Cooficial.'),
            ('el euskera', False, 'Es del País Vasco y Navarra.'),
            ('el inglés', False, 'No es oficial.'),
            ('el francés', False, 'No.')]),
        dict(q='Para pedir algo a una persona desconocida usamos un lenguaje…', o=[
            ('formal', True, 'Educado y cuidado.'),
            ('informal', False, 'Para amigos.'),
            ('vulgar', False, 'Nunca.'),
            ('secreto', False, 'No.')]),
    ],
    trucos=['Emisor «emite», receptor «recibe».', 'Por favor, gracias, perdone: las palabras formales básicas.'],
    errores=['Reírse de cómo habla otra persona.', 'Hablar igual en todas las situaciones.', 'Pensar que solo comunicamos con palabras.'],
    videos=[('mDMD5mP807Q', 'La comunicación: emisor, receptor, mensaje, canal y código', 'Smile and Learn - Español')],
    mas=r'''<p>Haz con tu familia una lista de palabras murcianas que usáis en casa y averigua cómo se dicen en el castellano general.</p>''',
)
