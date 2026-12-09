from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Plan', ['ideas y', 'vocabulario'], AC), ('Write', ['párrafos y', 'conectores'], C2), ('Check', ['tiempos, -s,', 'mayúsculas'], C5), ('Share', ['lee en voz', 'alta'], C6)],
               label='Writing in four steps', bw=104)
    rows = [('Saludo', 'Hi Sam, / Dear Sam,', AC), ('Apertura', 'How are you? Thanks for your email.', C2), ('Cuerpo', '2-3 párrafos: noticias, planes, preguntas', C3),
            ('Cierre', 'Write soon! / See you soon.', C4), ('Despedida', 'Love, / Best wishes, + nombre', C5), ('Conectores', 'and, but, because, so, also', C6)]
    f2 = tabla(rows, x2=110, size=12.5, label='An informal email')
    return [('Escribir paso a paso', f1, 'Revisa siempre la tercera persona, los pasados y las mayúsculas.'),
            ('El correo informal', f2, 'Usa contracciones y un tono cercano.')]


T = dict(
    n=12, id='writing', titulo='Reading and writing: descriptions, emails and messages', bloque='Skills', saberes=['A7', 'A1', 'A2', 'A6', 'B2', 'C2'],
    objetivo='Comprender textos breves buscando información concreta y escribir descripciones, correos informales y mensajes bien organizados con conectores básicos y revisión final.',
    flash=[
        'Leer: primero el sentido general, después los detalles.',
        'Escribir: planificar, redactar y revisar.',
        'Correo informal: saludo, apertura, cuerpo, cierre, despedida.',
        'Conectores: and, but, because, so, also, then.',
        'Descripción: de lo general a lo particular.',
    ],
    cero=[
        'Escribir bien es seguir unos pasos.',
        'Un texto corto y claro vale más que uno largo y desordenado.',
        'Revisar es parte de escribir.',
    ],
    fondo=[
        ('Leer con estrategia', r'''<p>Antes de leer, mira el título y las imágenes y predice el tema. Lee una vez para el <b>sentido general</b> (<i>skimming</i>) y otra buscando datos concretos (<i>scanning</i>): nombres, números, fechas. No te bloquees con las palabras que no conoces: deduce por el contexto y por los cognados. Subraya las palabras clave de las preguntas y búscalas en el texto.</p>'''),
        ('Describir', r'''<p>Para describir a una persona: aspecto físico (<i>She’s tall and she’s got curly hair</i>), carácter (<i>She’s friendly and funny</i>) y gustos (<i>She loves playing volleyball</i>). Para un lugar: dónde está, cómo es, qué hay y qué se puede hacer: <i>Cartagena is a port city in the south-east of Spain. It’s got a Roman Theatre and a big harbour. You can visit museums and walk along the port.</i></p>'''),
        ('El correo informal', r'''<p>Estructura: saludo (<i>Hi Emma,</i>), apertura (<i>Thanks for your email!</i>), cuerpo en párrafos (noticias, planes, preguntas), cierre (<i>Write back soon!</i>) y despedida (<i>Love, / Bye for now,</i>) con tu nombre. Usa <b>contracciones</b> y <b>conectores</b>: <i>and, but, because, so, also</i>. Antes de entregar, revisa: verbos, -s de tercera persona, mayúsculas y puntuación.</p>
<div class="box trap"><b>Cuidado</b> Nunca compartas en un correo o mensaje con desconocidos tu dirección, tu teléfono o tus contraseñas.</div>'''),
    ],
    reel='i1e-t12-writing', sim=('email', 'Email builder', 'Elige saludo, apertura, contenidos y despedida: verás tu correo montado y una lista de comprobación.'),
    ejemplos=[
        dict(t='Conectores', enun='Join with because, but or so: «I like the beach. I don’t like the sun.» «It was raining. We stayed at home.»',
             sol='<p>Contraste y consecuencia.</p><p class="sol-ok">I like the beach, but I don’t like the sun. It was raining, so we stayed at home.</p>'),
        dict(t='Correo', enun='Write the opening and closing of an email to a friend from Ireland.',
             sol='<p>Informal.</p><p class="sol-ok">Hi Ciara, How are you? Thanks for your photos! … Write soon! Love, Marta.</p>'),
        dict(t='Descripción', enun='Describe your best friend in three sentences.',
             sol='<p>Aspecto, carácter y gustos.</p><p class="sol-ok">He’s short and he’s got brown eyes. He’s very kind and a bit shy. He loves video games and football.</p>'),
    ],
    test=[
        dict(q='Which is a good way to start an informal email?', o=[
            ('Hi Tom,', True, 'Informal.'),
            ('Dear Sir or Madam,', False, 'Formal.'),
            ('Yours faithfully,', False, 'Es una despedida formal.'),
            ('Bye,', False, 'Despedida.')]),
        dict(q='I was tired, ___ I went to bed early.', o=[
            ('so', True, 'Consecuencia.'),
            ('but', False, 'Contraste.'),
            ('because', False, 'Causa.'),
            ('or', False, 'No.')]),
        dict(q='Scanning means…', o=[
            ('buscar información concreta en un texto', True, 'Datos, nombres, números.'),
            ('leer palabra por palabra traduciendo', False, 'No.'),
            ('leer el título', False, 'No.'),
            ('escribir un resumen', False, 'No.')]),
        dict(q='What should you NOT share with a stranger online?', o=[
            ('your address and passwords', True, 'Datos personales.'),
            ('your favourite film', False, 'No es un dato sensible.'),
            ('your opinion about a book', False, 'No es sensible.'),
            ('the weather', False, 'No.')]),
    ],
    trucos=['Plan → write → check.', 'Un párrafo, una idea.', 'Revisa: -s, pasados, mayúsculas.'],
    errores=['Escribir todo en un solo párrafo.', 'Traducir palabra por palabra.', 'Olvidar la despedida.'],
    videos=[],
    mas=r'''<p>Escribe un correo de 80-100 palabras a un estudiante de intercambio imaginario presentándole tu ciudad y proponiéndole tres planes para su visita.</p>''',
)
