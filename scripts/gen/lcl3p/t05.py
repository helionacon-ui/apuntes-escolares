from svgs import *
from ._fig import tabla


def figs():
    rows = [('Fecha y lugar', 'Cartagena, 3 de mayo', AC), ('Saludo', 'Querida abuela:', C2), ('Cuerpo', 'lo que quiero contar', C3), ('Despedida', 'Un abrazo muy fuerte,', C4), ('Firma', 'Lucía', C6)]
    f1 = tabla(rows, x2=130, size=15, label='Partes de una carta')
    rows2 = [('¿Qué?', 'lo que ha pasado', AC), ('¿Quién?', 'las personas', C2), ('¿Dónde?', 'el lugar', C3), ('¿Cuándo?', 'el día y la hora', C4), ('¿Por qué?', 'la causa', C6)]
    f2 = tabla(rows2, x2=110, size=15, label='Las preguntas de la noticia')
    return [('La carta', f1, 'Un correo electrónico tiene las mismas partes, más el asunto.'),
            ('La noticia', f2, 'El titular resume la noticia en pocas palabras.')]


T = dict(
    n=5, id='carta-noticia', titulo='Cartas, correos y noticias', bloque='Comunicación', saberes=['B5'],
    objetivo='Reconocer y escribir cartas y correos electrónicos con sus partes, entender la estructura de una noticia y usar internet con seguridad y con ayuda de un adulto.',
    flash=[
        'Carta: fecha, saludo, cuerpo, despedida y firma.',
        'Correo electrónico: destinatario, asunto y mensaje.',
        'Noticia: titular, entradilla y cuerpo.',
        'La noticia responde a qué, quién, dónde, cuándo y por qué.',
        'En internet: nunca des datos personales.',
    ],
    cero=[
        'Una postal desde el Puerto de Mazarrón es una carta corta.',
        'El periódico del colegio cuenta las noticias de la clase.',
        'El asunto de un correo es como su título.',
    ],
    fondo=[
        ('La carta y el correo', r'''<p>Una <b>carta</b> tiene <b>lugar y fecha</b>, <b>saludo</b> («Querido tío:»), <b>cuerpo</b> (lo que quieres contar), <b>despedida</b> («Un beso,») y <b>firma</b>. En el sobre se escribe la dirección de quien la recibe. Un <b>correo electrónico</b> lleva además la dirección de destino y el <b>asunto</b>.</p>'''),
        ('La noticia', r'''<p>Una <b>noticia</b> informa de algo que ha pasado de verdad. Tiene un <b>titular</b> (corto y llamativo), una <b>entradilla</b> (lo más importante) y un <b>cuerpo</b> con los detalles. Responde a las preguntas <b>qué, quién, dónde, cuándo y por qué</b>.</p>'''),
        ('Internet con cuidado', r'''<p>Para buscar información o escribir correos, hazlo siempre <b>con un adulto</b>. No compartas tu nombre completo, tu dirección ni fotos. Si algo te hace sentir mal, cuéntalo en casa o al profesorado.</p>
<div class="box tip"><b>Truco</b> Antes de enviar un correo, léelo otra vez: una vez enviado, no se puede borrar.</div>'''),
    ],
    reel='l3p-t5-carta', sim=('noticia', 'Las preguntas de la noticia', 'Lee la noticia y encuentra qué, quién, dónde, cuándo y por qué.'),
    ejemplos=[
        dict(t='Carta', enun='Escribe el saludo y la despedida de una carta a tu prima.',
             sol='<p>Cariñosos, porque es familia.</p><p class="sol-ok">«Querida Marta:» … «Un abrazo muy fuerte, Pablo».</p>'),
        dict(t='Titular', enun='Inventa un titular: «Los alumnos de 3.º han plantado veinte pinos en el monte del colegio».',
             sol='<p>Corto y con lo importante.</p><p class="sol-ok">«Veinte pinos nuevos gracias a 3.º»</p>'),
        dict(t='Asunto', enun='¿Qué asunto pondrías a un correo para invitar a tu cumpleaños?',
             sol='<p>Breve y claro.</p><p class="sol-ok">«Invitación a mi cumpleaños»</p>'),
    ],
    test=[
        dict(q='¿Dónde se pone la fecha en una carta?', o=[
            ('arriba, al principio', True, 'Con el lugar.'),
            ('al final, tras la firma', False, 'No.'),
            ('en medio del cuerpo', False, 'No.'),
            ('no se pone', False, 'Sí se pone.')]),
        dict(q='El titular de una noticia es…', o=[
            ('una frase corta que la resume', True, 'Llama la atención.'),
            ('la firma del periodista', False, 'No.'),
            ('la última línea', False, 'No.'),
            ('una foto', False, 'No.')]),
        dict(q='En internet nunca debes…', o=[
            ('dar tu dirección a desconocidos', True, 'Es un dato personal.'),
            ('pedir ayuda a un adulto', False, 'Eso sí.'),
            ('leer con atención', False, 'Eso está bien.'),
            ('apagar el ordenador', False, 'No pasa nada.')]),
        dict(q='El asunto de un correo electrónico…', o=[
            ('dice de qué trata el mensaje', True, 'Como un título.'),
            ('es la firma', False, 'No.'),
            ('es la dirección', False, 'No.'),
            ('es el saludo', False, 'No.')]),
    ],
    trucos=['Carta: F-S-C-D-F (fecha, saludo, cuerpo, despedida, firma).', 'Noticia: qué, quién, dónde, cuándo, por qué.'],
    errores=['Olvidar la firma.', 'Escribir un correo sin asunto.', 'Creer todo lo que se lee en internet.'],
    videos=[('rhbXw28iHGg', 'La carta: características y elementos', 'Smile and Learn - Español')],
    mas=r'''<p>Escribe con tu familia una carta de papel a alguien que viva lejos y llévala a Correos.</p>''',
)
