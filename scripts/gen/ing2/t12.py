from svgs import *
from ._fig import tabla


def figs():
    partes = [('Subject:', 'Application for the summer volunteer programme', MU),
              ('Dear Ms Collins,', 'saludo formal + coma (o «Dear Sir or Madam,»)', AC),
              ('Párrafo 1', 'motivo del correo: I am writing to…', C6),
              ('Párrafo 2', 'detalles: experiencia, problema, datos', C3),
              ('Párrafo 3', 'petición o preguntas: I would be grateful if…', C5),
              ('Cierre', 'I look forward to hearing from you.', C4),
              ('Despedida', 'Yours sincerely, + nombre y apellido', AC)]
    b = ''
    for k, (n, e, c) in enumerate(partes):
        y = 8 + k * 30
        b += f'<rect x="8" y="{y}" width="404" height="26" rx="6" fill="{c}" opacity=".1" stroke="{c}"/>' + txt(16, y + 18, n, c, 12.5, 'start', True) + txt(404, y + 18, e, FG, 11.5, 'end')
    f1 = svg(420, 222, b, 'Estructura de un correo formal')
    rows = [('Dear Sir or Madam,', '→ Yours faithfully, (no sabes el nombre)', AC), ('Dear Mr / Ms + apellido,', '→ Yours sincerely, (sabes el nombre)', C6),
            ('Hi Ana! / Dear Ana,', '→ Best wishes, / Love, (informal)', C5), ("I'm writing 'cause…", '→ I am writing because / regarding…', C4),
            ('Can you tell me…?', '→ Could you tell me…?', C3), ('Thanks a lot!', '→ Thank you in advance for your help.', MU)]
    f2 = tabla(rows, x2=180, size=12, label='Saludos, despedidas y equivalencias entre registro informal y formal')
    return [('Partes del correo formal', f1, 'Saludo, motivo, desarrollo, petición, cierre y despedida: cada parte en su párrafo.'),
            ('Del informal al formal', f2, 'El saludo decide la despedida. Las preguntas formales son indirectas y corteses.')]


T = dict(
    n=12, id='formal', titulo='Writing: formal emails, letters of application and complaint', bloque='Writing', saberes=['A7', 'A3', 'A8', 'C1'],
    objetivo='Escribir correos y cartas formales (solicitud, queja, petición de información) de 150–175 palabras con la estructura, las fórmulas y el registro adecuados.',
    flash=[
        'Dear Sir or Madam → Yours faithfully. Dear Mr/Ms + apellido → Yours sincerely.',
        'Párrafo 1: I am writing to apply for / complain about / enquire about…',
        'Preguntas indirectas: Could you tell me whether…? I would be grateful if you could…',
        'Sin contracciones, sin exclamaciones, sin abreviaturas.',
        'Cubre todos los puntos que pide el enunciado: cada uno se puntúa.',
    ],
    cero=[
        'Un correo formal se escribe a alguien que no conoces o a una institución: una empresa, un ayuntamiento, la coordinadora de un programa.',
        'Tiene una estructura fija y unas fórmulas que se repiten. Si las aprendes, la mitad del correo ya está hecha.',
        'Lee el enunciado y numera los puntos que tienes que tratar (por ejemplo: interés, experiencia, cualidades, preguntas). Comprueba al final que están todos.',
    ],
    fondo=[
        ('Un correo de solicitud modelo', r'''<blockquote class="texto"><p>Dear Ms Collins,</p>
<p>I am writing to apply for a place on the summer volunteer programme teaching English to children, which I saw advertised on your website.</p>
<p>I am an eighteen-year-old student from Cartagena and I am particularly interested in this programme because I would like to become a primary school teacher. Last year I helped at a summer camp in my town, where I organised games and reading activities for groups of ten children. I consider myself patient, responsible and creative, and I have a B2 level of English, which would allow me to communicate easily with the children and the other volunteers.</p>
<p>I would be grateful if you could give me some further information. Could you tell me whether accommodation is provided and how long the programme lasts? I would also like to know if volunteers have to pay for their travel.</p>
<p>Thank you for considering my application. I look forward to hearing from you.</p>
<p>Yours sincerely,<br>Lucía Martínez</p></blockquote><p class="muted">Ejemplo de elaboración propia: 154 palabras en el cuerpo (de «I am writing» a «hearing from you»).</p>'''),
        ('Correo de queja', r'''<p>Estructura: 1) motivo (<i>I am writing to complain about the poor service I received…</i>); 2) qué pasó, con datos (fecha, producto, número de pedido); 3) consecuencias; 4) qué pides (<i>I would like a full refund / a replacement</i>). Tono firme pero educado: <i>I was disappointed to find that…</i>, no <i>Your shop is terrible!</i></p>'''),
        ('Fórmulas útiles', r'''<table class="tabla"><tr><th>Función</th><th>Fórmula</th></tr>
<tr><td>Motivo</td><td>I am writing with regard to… / in response to your advertisement…</td></tr>
<tr><td>Pedir</td><td>I would be grateful if you could… / I would appreciate it if…</td></tr>
<tr><td>Preguntar</td><td>Could you let me know whether…? / I would like to know…</td></tr>
<tr><td>Adjuntar</td><td>Please find attached my CV.</td></tr>
<tr><td>Cerrar</td><td>I look forward to hearing from you. / Thank you for your attention.</td></tr></table>
<div class="box trap"><b>Cuidado</b> <i>I look forward to <b>hearing</b></i>, con -ing: <i>to</i> es preposición.</div>'''),
    ],
    reel='i-t12-formal', sim=('formal', 'Formal email checker', 'Pega o escribe tu correo: el simulador comprueba que el saludo y la despedida casan, busca contracciones y expresiones informales y cuenta las palabras.'),
    ejemplos=[
        dict(t='Saludo y despedida', enun=r'''<p>You are writing to the customer service department of an online shop and you don't know anyone's name. How do you start and finish?</p>''',
             sol=r'''<p><i>Dear Sir or Madam,</i> … <i>Yours faithfully,</i> + tu nombre completo. Si conocieras el nombre: <i>Dear Mr Pérez,</i> … <i>Yours sincerely,</i></p>'''),
        dict(t='Pregunta indirecta', enun=r'''<p>Make it formal: <i>«How much does the course cost? When does it start?»</i></p>''',
             sol=r'''<p><i>Could you tell me <b>how much the course costs</b> and <b>when it starts</b>?</i> En la pregunta indirecta el orden es afirmativo y desaparece <i>does</i>.</p>'''),
        dict(t='Queja', enun=r'''<p>Write the first paragraph of a complaint about a bus company: the bus from Murcia to Cartagena was two hours late.</p>''',
             sol=r'''<p><i>Dear Sir or Madam, I am writing to complain about the service I received on 12 March, when the 9:00 bus from Murcia to Cartagena arrived two hours late. As a result, I missed an important exam.</i> Motivo, datos concretos y consecuencia.</p>'''),
    ],
    test=[
        dict(q='«Dear Sir or Madam,» se cierra con…', o=[
            ('Yours faithfully,', True, 'Cuando no sabes el nombre.'),
            ('Yours sincerely,', False, 'Cuando sabes el nombre.'),
            ('Love,', False, 'Informal.'),
            ('See you!', False, 'Muy informal.')]),
        dict(q='¿Qué frase es la más adecuada para pedir información formalmente?', o=[
            ('I would be grateful if you could send me more details.', True, 'Fórmula cortés y formal.'),
            ('Send me more details.', False, 'Imperativo: demasiado directo.'),
            ('Can u send me more info?', False, 'Abreviaturas de chat.'),
            ('I want more details now!', False, 'Descortés.')]),
        dict(q='«I look forward to ___ from you.»', o=[
            ('hearing', True, 'Preposición + -ing.'),
            ('hear', False, 'To es preposición.'),
            ('heard', False, 'No.'),
            ('be hearing', False, 'No.')]),
        dict(q='¿Qué NO debe aparecer en un correo formal?', o=[
            ("Contracciones como I'm o can't", True, 'Se escriben completas: I am, cannot.'),
            ('Un saludo', False, 'Es obligatorio.'),
            ('Párrafos', False, 'Son necesarios.'),
            ('Una despedida', False, 'Es obligatoria.')]),
    ],
    trucos=['Numera los puntos del enunciado y táchalos al tratarlos.', 'Saludo con nombre → sincerely; sin nombre → faithfully.', 'Preguntas siempre indirectas: Could you tell me whether…?'],
    errores=['«Dear Sir or Madam … Yours sincerely».', 'Preguntas directas o con orden de pregunta en la indirecta.', 'Olvidar alguno de los puntos que pide el enunciado.'],
    videos=[('lhf97H1goCE', 'Cómo escribir un email o carta formal en inglés', 'Amigos Ingleses'),
            ('TB4JJ-RBrkg', 'Formal letter of application', 'Inglés Para Perezosos')],
    mas=r'''<p>Cuando escribas a una institución de verdad (el instituto, el ayuntamiento, una universidad) usa esta misma estructura. Es la habilidad del examen que más vas a usar fuera de él.</p>''',
)
