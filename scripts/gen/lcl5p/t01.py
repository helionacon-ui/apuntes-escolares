from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Emisor', ['quien habla', 'o escribe'], AC), ('Mensaje', ['lo que', 'se dice'], C2), ('Receptor', ['quien escucha', 'o lee'], C4)],
               label='Elementos de la comunicación', bw=120, gap=40, h=80, size=14)
    rows = [('Castellano', 'oficial en toda España', AC), ('Catalán / valenciano', 'Cataluña, C. Valenciana, Baleares', C2), ('Gallego', 'Galicia', C3), ('Euskera', 'País Vasco y Navarra', C4), ('Otras', 'aranés, asturiano, aragonés…', C5)]
    f2 = tabla(rows, x2=190, size=14, label='Lenguas de España')
    return [('¿Quién dice qué a quién?', f1, 'También importan el canal (voz, papel, pantalla), el código (la lengua) y la situación.'),
            ('Un país con varias lenguas', f2, 'Todas las lenguas son igual de valiosas. Ninguna es «mejor» que otra.')]


T = dict(
    n=1, id='comunicacion', titulo='La comunicación y las lenguas', bloque='Comunicación', saberes=['A1', 'B1'],
    objetivo='Reconocer los elementos de la comunicación, adaptar la forma de hablar a cada situación (formal o informal) y conocer las lenguas de España y la forma de hablar de la Región de Murcia.',
    flash=[
        'Emisor, receptor, mensaje, canal, código y situación.',
        'Registro formal: con desconocidos, profes, escritos oficiales.',
        'Registro informal: con amigos y familia.',
        'En España hay varias lenguas oficiales además del castellano.',
        'Ningún acento es mejor que otro.',
    ],
    cero=[
        'No hablas igual con tu mejor amiga que con la directora del colegio.',
        'En Murcia mucha gente dice «acho» o «pijo»: son rasgos del habla de la zona, en registro informal.',
        'Un emoji también comunica.',
    ],
    fondo=[
        ('Los elementos de la comunicación', r'''<p>Siempre que nos comunicamos hay:</p>
<ul><li><b>Emisor</b>: quien envía el mensaje.</li><li><b>Receptor</b>: quien lo recibe.</li><li><b>Mensaje</b>: lo que se dice.</li><li><b>Canal</b>: por dónde viaja (el aire, el papel, una pantalla).</li><li><b>Código</b>: el sistema de signos (una lengua, las señales de tráfico).</li><li><b>Situación</b>: dónde y cuándo ocurre.</li></ul>'''),
        ('Formal o informal', r'''<p>Según con quién hablamos, cambiamos las palabras. Es el <b>registro</b>.</p>
<ul><li><b>Informal</b>: «¿Me pasas el boli?».</li><li><b>Formal</b>: «¿Podría prestarme un bolígrafo, por favor?».</li></ul>
<div class="box key"><b>Idea clave</b> Hablar bien es saber elegir el registro adecuado a cada situación.</div>'''),
        ('Las lenguas de España', r'''<p>El <b>castellano</b> o <b>español</b> es oficial en toda España y lo hablan más de 500 millones de personas en el mundo. Además, el <b>catalán</b> (llamado valenciano en la Comunidad Valenciana), el <b>gallego</b> y el <b>euskera</b> son oficiales en sus comunidades.</p>
<p>Conocer otras lenguas nos ayuda a entender a más personas.</p>'''),
        ('El habla de la Región de Murcia', r'''<p>En la Región de Murcia se habla castellano con rasgos propios: se pierde la <b>-s</b> final y se abre la vocal (<i>lo' niño'</i>), se usan diminutivos en <b>-ico</b> (<i>chiquico</i>) y palabras de la huerta como <i>bajoca</i> (judía verde) o <i>pésoles</i> (guisantes). El <b>panocho</b> es el habla tradicional de la huerta de Murcia.</p>
<div class="box trap"><b>Cuidado</b> Reírse del acento de alguien es un prejuicio. Todas las formas de hablar merecen respeto.</div>'''),
    ],
    reel='l5p-t1-comunicacion', sim=('registro', '¿Formal o informal?', 'Elige una situación y mira qué mensaje es el más adecuado y por qué.'),
    ejemplos=[
        dict(t='Elementos', enun='Tu abuela te manda un audio por el móvil: «Ven a comer el domingo». Señala emisor, receptor y canal.',
             sol='<p>Quien habla es la abuela; quien escucha, tú; el mensaje viaja por el móvil.</p><p class="sol-ok">Emisor: abuela. Receptor: tú. Canal: el móvil (audio).</p>'),
        dict(t='Registro', enun='Cambia a registro formal: «Oye, ¿a qué hora abrís?».',
             sol='<p>Usa cortesía y «usted».</p><p class="sol-ok">«Buenos días, ¿podría decirme a qué hora abren?».</p>'),
        dict(t='Lenguas', enun='¿En qué lengua dirías «Bon dia» en Mallorca?',
             sol='<p>En las Islas Baleares es oficial el catalán.</p><p class="sol-ok">En catalán.</p>'),
    ],
    test=[
        dict(q='En una carta al alcalde usarías un registro…', o=[
            ('formal', True, 'Es una persona a la que no tratas a diario y es un escrito oficial.'),
            ('informal', False, 'Es para amigos y familia.'),
            ('vulgar', False, 'Nunca es adecuado.'),
            ('da igual', False, 'El registro sí importa.')]),
        dict(q='En una conversación por teléfono, el canal es…', o=[
            ('la línea telefónica', True, 'Por ahí viaja el mensaje.'),
            ('la lengua española', False, 'Ese es el código.'),
            ('quien llama', False, 'Ese es el emisor.'),
            ('lo que se dice', False, 'Ese es el mensaje.')]),
        dict(q='¿Cuál NO es una lengua oficial en alguna comunidad de España?', o=[
            ('el inglés', True, 'Se estudia, pero no es oficial en España.'),
            ('el gallego', False, 'Es oficial en Galicia.'),
            ('el euskera', False, 'Es oficial en el País Vasco y parte de Navarra.'),
            ('el catalán', False, 'Es oficial en Cataluña, Baleares y la C. Valenciana.')]),
        dict(q='«Bajoca» es una palabra típica de…', o=[
            ('la Región de Murcia', True, 'Significa judía verde.'),
            ('Galicia', False, 'No.'),
            ('Canarias', False, 'No.'),
            ('el inglés', False, 'No.')]),
    ],
    trucos=['Pregúntate siempre: ¿a quién hablo y dónde estoy?', 'En un escrito formal, empieza con un saludo y termina con una despedida.'],
    errores=['Escribir a un profesor como a un amigo por chat.', 'Confundir el canal con el código.', 'Pensar que hay acentos mejores que otros.'],
    videos=[('mDMD5mP807Q', 'La comunicación: emisor, receptor, mensaje, canal y código', 'Smile and Learn - Español')],
    mas=r'''<p>Pregunta en casa palabras de la huerta o del campo que usaban tus abuelos y haz un pequeño diccionario de clase. En ESO estudiarás las variedades del español con más detalle.</p>''',
)
