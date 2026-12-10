from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Antes', ['título y', 'dibujos'], AC), ('Durante', ['leer despacio,', 'subrayar'], C3), ('Después', ['resumir', 'y opinar'], C6)], label='Tres momentos de la lectura', bw=120, gap=30, h=78, size=14)
    rows = [('Literal', 'la respuesta está en el texto', AC), ('Inferencia', 'hay que deducirla', C3), ('Opinión', 'la respuesta es tuya', C6)]
    f2 = tabla(rows, x2=120, size=15, label='Tipos de preguntas')
    return [('Leer bien', f1, 'Antes de leer, el título te da pistas de qué va el texto.'),
            ('Preguntas sobre un texto', f2, 'Para las preguntas literales, vuelve al texto y busca.')]


T = dict(
    n=3, id='comprension', titulo='Leer y comprender', bloque='Comunicación', saberes=['B3', 'C1'],
    objetivo='Leer en voz alta con fluidez y entonación, comprender textos sencillos, encontrar la idea principal, responder preguntas literales y de inferencia y opinar sobre lo leído.',
    flash=[
        'Antes de leer: mira el título y las imágenes.',
        'Durante: lee despacio y vuelve atrás si no entiendes.',
        'Después: di la idea principal con tus palabras.',
        'Preguntas literales, de inferencia y de opinión.',
        'Leer en voz alta: respeta los puntos y las comas.',
    ],
    cero=[
        'Si el título es «El faro de Cabo de Palos», ya sabes de qué tratará.',
        'Al llegar a una coma haces una pausa corta; al punto, más larga.',
        'Si no sabes una palabra, el resto de la frase te ayuda.',
    ],
    fondo=[
        ('Leer en voz alta', r'''<p>Leer bien en voz alta es leer con <b>fluidez</b> (sin trabarse), <b>entonación</b> (subir en las preguntas, dar fuerza en las exclamaciones) y respetando los <b>signos</b>: pausa corta en la coma y más larga en el punto.</p>'''),
        ('Comprender', r'''<p>La <b>idea principal</b> es lo más importante del texto; los detalles son <b>ideas secundarias</b>. Hay preguntas <b>literales</b> (la respuesta está escrita), de <b>inferencia</b> (hay que deducirla con pistas) y de <b>opinión</b> (qué piensas tú).</p>'''),
        ('El gusto por leer', r'''<p>Visita la biblioteca de tu colegio o de tu municipio: el carné de lector de las bibliotecas públicas es gratuito. Elige libros que te gusten y cuenta a tus amigos cuál te ha encantado.</p>
<div class="box tip"><b>Truco</b> Al terminar, intenta contar el texto en tres frases.</div>'''),
    ],
    reel='l3p-t3-leer', sim=('lectura', 'Lee y responde', 'Lee el texto y contesta: hay preguntas literales, de inferir y de vocabulario.'),
    ejemplos=[
        dict(t='Idea principal', enun='«Las abejas fabrican miel. También polinizan las flores, y sin ellas habría menos frutas.» ¿Cuál es la idea principal?',
             sol='<p>¿De qué habla todo el texto?</p><p class="sol-ok">Las abejas son muy útiles.</p>'),
        dict(t='Inferencia', enun='«Pedro cogió el paraguas y las botas de agua antes de salir.» ¿Qué tiempo hacía?',
             sol='<p>No lo dice, pero hay pistas.</p><p class="sol-ok">Llovía o iba a llover.</p>'),
        dict(t='Opinión', enun='¿Te gustaría ser farero? Responde con una razón.',
             sol='<p>No hay respuesta única.</p><p class="sol-ok">Por ejemplo: «Sí, porque me gusta el mar y ayudaría a los barcos».</p>'),
    ],
    test=[
        dict(q='La idea principal es…', o=[
            ('lo más importante del texto', True, 'Lo demás son detalles.'),
            ('la primera palabra', False, 'No.'),
            ('el título siempre', False, 'No siempre.'),
            ('un detalle', False, 'No.')]),
        dict(q='En una coma hacemos…', o=[
            ('una pausa corta', True, 'En el punto, más larga.'),
            ('una pausa larga', False, 'Eso es el punto.'),
            ('una pregunta', False, 'No.'),
            ('nada', False, 'Sí se hace pausa.')]),
        dict(q='Una pregunta de inferencia…', o=[
            ('se responde deduciendo con pistas', True, 'No está escrita tal cual.'),
            ('está copiada del texto', False, 'Esa es literal.'),
            ('no tiene respuesta', False, 'Sí la tiene.'),
            ('solo pide tu opinión', False, 'Esa es de opinión.')]),
        dict(q='Antes de leer conviene…', o=[
            ('mirar el título y las imágenes', True, 'Dan pistas.'),
            ('cerrar los ojos', False, 'No.'),
            ('leer el final', False, 'No.'),
            ('nada', False, 'Ayuda prepararse.')]),
    ],
    trucos=['Cuéntalo en tres frases: si puedes, lo has entendido.', 'Subraya a lápiz lo importante.'],
    errores=['Leer muy deprisa sin entender.', 'No respetar los signos al leer en voz alta.', 'Responder sin volver al texto.'],
    videos=[('SBIyxR8pBNc', 'Comprensión lectora para niños', 'La BiBlioTHeKa')],
    mas=r'''<p>Hazte con tu familia el carné de la biblioteca pública de tu municipio y elige un libro cada quince días.</p>''',
)
