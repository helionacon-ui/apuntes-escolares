from svgs import *
from ._fig import tabla, frase


def figs():
    rows = [('Sinónimos', 'increase → rise · difficult → hard', AC), ('Cambio de categoría', 'they decided → their decision', C3),
            ('Activa ↔ pasiva', 'people use it → it is used', C6), ('Negar lo contrario', 'expensive → not cheap', C5),
            ('Otro conector', 'because → as a result of', C4), ('Reordenar', 'empieza por otra parte de la frase', MU)]
    f1 = tabla(rows, x2=170, label='Seis técnicas para parafrasear')
    b = arrow_defs()
    b += txt(10, 22, 'Texto', MU, 12, 'start', True)
    b += frase(10, 44, [('Tourists ', None, False), ('have stopped visiting', C4, True), (' the beach ', None, False), ('because', C3, True), (' the water', None, False)], 13.5)
    b += frase(10, 62, [('is ', None, False), ('dirty', C6, True), ('.', None, False)], 13.5)
    b += line(30, 72, 30, 98, MU, 1.5, arrow=True)
    b += txt(10, 118, 'Tu frase (10–15 palabras)', MU, 12, 'start', True)
    b += frase(10, 140, [('The ', None, False), ('poor quality', C6, True), (' of the water ', None, False), ('has led', C3, True), (' visitors', None, False)], 13.5)
    b += frase(10, 158, [('to ', None, False), ('stay away from', C4, True), (' the beach.', None, False)], 13.5)
    b += txt(410, 190, 'colores: misma idea, otras palabras', MU, 11, 'end')
    f2 = svg(420, 200, b, 'Ejemplo de paráfrasis con las partes equivalentes en color')
    return [('Caja de herramientas', f1, 'Combina dos o tres técnicas en cada frase: con una sola, la paráfrasis queda demasiado cerca del original.'),
            ('Una paráfrasis paso a paso', f2, 'Se conserva el significado y cambian las palabras y la estructura.')]


T = dict(
    n=2, id='paraphrase', titulo='In your own words: paraphrase and sentence completion', bloque='Reading', saberes=['A1', 'A2', 'C2'],
    objetivo='Completar frases sobre el texto con tus propias palabras (unas 10–15 palabras), conservando el significado y sin copiar fragmentos.',
    flash=[
        'La pregunta 2 de la PAU da el comienzo de una frase y pide completarla «in your own words».',
        'Copiar tres o más palabras seguidas del texto suele contar como copia y resta.',
        'Técnicas: sinónimos, cambio de categoría (verbo → sustantivo), activa ↔ pasiva, otro conector, negar lo contrario.',
        'Primero entiende la idea; después ciérrala y escríbela sin mirar.',
        'La frase completa debe ser gramatical y concordar con el comienzo que te dan.',
    ],
    cero=[
        'Parafrasear es decir lo mismo con otras palabras. Lo haces a diario: cuando cuentas a un amigo lo que ha dicho el profesor, no lo repites palabra por palabra.',
        'En el examen demuestra que has entendido el texto y que tienes vocabulario propio.',
        'Conserva las palabras técnicas que no tienen sinónimo (por ejemplo, <i>Mar Menor</i>, <i>smartphone</i>, <i>CO₂</i>): lo que cambias es el resto.',
    ],
    fondo=[
        ('El método «cierra y escribe»', r'''<ol><li>Lee el comienzo de la frase y localiza en el texto la idea que la continúa.</li><li>Explícatela en español, en una línea.</li><li>Tapa el texto y escribe la idea en inglés con tus palabras.</li><li>Compara: si hay tres palabras seguidas iguales, cambia una de ellas o la estructura.</li></ol>'''),
        ('Cambios de categoría útiles', r'''<table class="tabla"><tr><th>Texto</th><th>Paráfrasis</th></tr>
<tr><td>prices <b>increased</b> sharply</td><td>there was a sharp <b>increase</b> in prices</td></tr>
<tr><td>it is <b>impossible</b> to park</td><td>you <b>cannot</b> park</td></tr>
<tr><td>they <b>failed</b> to agree</td><td>there was no <b>agreement</b></td></tr>
<tr><td>the town is <b>popular</b> with tourists</td><td>a lot of tourists <b>like</b> the town</td></tr></table>'''),
        ('Que encaje con el comienzo', r'''<p>Si te dan <i>«According to the writer, the main reason why…»</i>, la frase debe seguir con sujeto y verbo: <i>«…young people move abroad is the lack of well-paid jobs at home.»</i> No empieces una frase nueva ni repitas el comienzo.</p>
<div class="box trap"><b>Cuidado</b> Una paráfrasis con un error de significado vale menos que una frase sencilla correcta. Sencillo y exacto gana.</div>'''),
    ],
    reel='i-t2-paraphrase', sim=('paraphrase', 'Paraphrase checker', 'Escribe tu versión de la frase original. El simulador cuenta las palabras y marca en rojo las secuencias de tres o más palabras copiadas del texto.'),
    ejemplos=[
        dict(t='Sinónimos y categoría', enun=r'''<p>Text: <i>«The number of cyclists in Murcia has doubled since the new bike lanes were built.»</i></p><p>Complete: <b>Since the bike lanes were built, …</b></p>''',
             sol=r'''<p>…<i>twice as many people ride bicycles in the city as before.</i> (12 palabras). <i>Doubled</i> → <i>twice as many</i>; <i>cyclists</i> → <i>people ride bicycles</i>.</p>'''),
        dict(t='Pasiva y negación', enun=r'''<p>Text: <i>«Many restaurants in Cartagena do not accept cash any more.»</i></p><p>Complete: <b>In a lot of restaurants in Cartagena, …</b></p>''',
             sol=r'''<p>…<i>customers can only pay by card nowadays.</i> Se dice lo mismo desde el punto de vista del cliente: <i>do not accept cash</i> → <i>can only pay by card</i>; <i>any more</i> → <i>nowadays</i>.</p>'''),
        dict(t='Causa', enun=r'''<p>Text: <i>«Because summers are getting hotter, farmers in the Campo de Cartagena are using less water-demanding crops.»</i></p><p>Complete: <b>The rise in temperatures …</b></p>''',
             sol=r'''<p>…<i>has made local farmers choose plants that need less irrigation.</i> La causa pasa a ser el sujeto (<i>because</i> → <i>has made</i>), y <i>water-demanding crops</i> se explica con otras palabras.</p>'''),
    ],
    test=[
        dict(q='¿Qué paráfrasis de «Prices rose dramatically» es mejor?', o=[
            ('There was a huge increase in prices.', True, 'Cambia verbo por sustantivo y adverbio por adjetivo.'),
            ('Prices rose dramatically fast.', False, 'Copia la frase y añade un error.'),
            ('Prices rose a lot dramatically.', False, 'Copia y no es gramatical.'),
            ('Prices went down quickly.', False, 'Cambia el significado.')]),
        dict(q='¿Qué se puede copiar del texto sin problema?', o=[
            ('Nombres propios y términos sin sinónimo', True, 'Mar Menor, smartphone, CO₂…'),
            ('Frases enteras si son cortas', False, 'Cuenta como copia.'),
            ('Cualquier cosa entre comillas', False, 'En esta pregunta no se cita.'),
            ('Nada, ni siquiera nombres propios', False, 'Los nombres propios se mantienen.')]),
        dict(q='«It is impossible to find a flat» →', o=[
            ('You can hardly find anywhere to live.', True, 'Otra estructura y otras palabras, mismo sentido.'),
            ('It is impossible to find a flat easily.', False, 'Es casi una copia.'),
            ('Finding a flat is possible.', False, 'Dice lo contrario.'),
            ('Flats are impossible.', False, 'Cambia el sentido.')]),
        dict(q='La extensión que suele pedirse para completar cada frase es…', o=[
            ('Unas 10–15 palabras', True, 'Suficiente para una idea completa.'),
            ('Una palabra', False, 'Eso es la pregunta de vocabulario.'),
            ('150 palabras', False, 'Eso es la redacción.'),
            ('Lo que quieras', False, 'Hay una extensión orientativa.')]),
    ],
    trucos=['Explícate la idea en español antes de escribirla en inglés.', 'Combina dos técnicas: sinónimo + cambio de estructura.', 'Cuenta las palabras: entre 10 y 15 suele bastar.'],
    errores=['Cambiar solo una palabra y copiar el resto.', 'Usar sinónimos de diccionario que no encajan en el contexto.', 'Repetir el comienzo que ya te dan.'],
    videos=[('1tHPaccRqRc', 'How to write a good essay: paraphrasing', 'Organic English With Charlie'),
            ('DMfok8cQXHo', 'Paraphrasing techniques', 'Keys to Literacy')],
    mas=r'''<p>Practica la mediación: lee una noticia en inglés y cuéntasela a alguien en dos frases sin mirarla. Es la misma destreza que pide la pregunta 2.</p>''',
)
