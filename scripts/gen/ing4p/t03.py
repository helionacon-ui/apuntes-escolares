from svgs import *
from ._fig import tabla


def figs():
    rows = [('pencil', 'lápiz', AC), ('rubber', 'goma', C2), ('ruler', 'regla', C3), ('pencil case', 'estuche', C4), ('schoolbag', 'mochila', C5), ('board', 'pizarra', C6)]
    f1 = tabla(rows, x2=130, size=15, label='In my classroom')
    rows2 = [('in', 'dentro de', AC), ('on', 'encima de', C2), ('under', 'debajo de', C3), ('next to', 'al lado de', C4), ('behind', 'detrás de', C6)]
    f2 = tabla(rows2, x2=110, size=15, label='Where is it?')
    return [('School things', f1, '«Rubber» en inglés británico; en EE. UU., «eraser».'),
            ('Prepositions', f2, 'The pen is in the pencil case.')]


T = dict(
    n=3, id='classroom', titulo='My classroom', bloque='Daily life', saberes=['A3', 'A4', 'A5', 'A1'],
    objetivo='Nombrar el material y los espacios del colegio, entender instrucciones de clase y decir dónde están las cosas con in, on, under, next to y behind.',
    flash=[
        'pencil, rubber, ruler, book, schoolbag.',
        'Where is my pencil? — It’s in the pencil case.',
        'in, on, under, next to, behind.',
        'Open your books! Sit down, please!',
        'Can I go to the toilet, please?',
    ],
    cero=[
        'Tu maestra dice «Stand up» y os levantáis.',
        'Si no entiendes, pregunta: «Can you repeat, please?».',
        'This is my desk; that is the board.',
    ],
    fondo=[
        ('School things', r'''<p><i>pencil, pen, rubber, ruler, sharpener, scissors, glue, book, notebook, schoolbag, desk, chair, board</i>. Para preguntar qué es: <i>What’s this? — It’s a ruler.</i></p>'''),
        ('Where is it?', r'''<p>Con las preposiciones decimos dónde están las cosas: <i>The book is <b>on</b> the desk. The ball is <b>under</b> the chair. The bin is <b>next to</b> the door.</i></p>'''),
        ('Classroom language', r'''<p>Instrucciones: <i>Listen! Look! Open your books. Close the door. Sit down. Stand up. Be quiet, please.</i> Para pedir: <i>Can I borrow your rubber, please? — Here you are.</i></p>
<div class="box tip"><b>Truco</b> Pega en tu mesa etiquetas en inglés durante una semana.</div>'''),
    ],
    reel='i4p-t3-classroom', sim=('prep', 'Where is it?', 'Lee la frase y elige la preposición correcta: in, on, under, next to o behind.'),
    ejemplos=[
        dict(t='What’s this?', enun='Answer: What’s this? ✏️',
             sol='<p>It’s a…</p><p class="sol-ok">It’s a pencil.</p>'),
        dict(t='Where?', enun='Translate: «La mochila está debajo de la silla».',
             sol='<p>Debajo = under.</p><p class="sol-ok">The schoolbag is under the chair.</p>'),
        dict(t='Asking', enun='Ask for a ruler politely.',
             sol='<p>Can I… please?</p><p class="sol-ok">Can I borrow your ruler, please?</p>'),
    ],
    test=[
        dict(q='«Goma de borrar» is…', o=[
            ('rubber', True, 'O eraser.'),
            ('ruler', False, 'Es regla.'),
            ('glue', False, 'Es pegamento.'),
            ('pen', False, 'Es bolígrafo.')]),
        dict(q='The book is ___ the desk. (encima)', o=[
            ('on', True, 'Encima.'),
            ('in', False, 'Dentro.'),
            ('under', False, 'Debajo.'),
            ('behind', False, 'Detrás.')]),
        dict(q='«Sit down» means…', o=[
            ('siéntate', True, 'Sit = sentarse.'),
            ('levántate', False, 'Es stand up.'),
            ('escucha', False, 'Es listen.'),
            ('abre', False, 'Es open.')]),
        dict(q='What’s this? — ___ a ruler.', o=[
            ('It’s', True, 'It is.'),
            ('He’s', False, 'Para cosas, it.'),
            ('They’re', False, 'Es singular.'),
            ('I’m', False, 'No.')]),
    ],
    trucos=['On = encima; in = dentro.', 'Please y thank you en cada petición.'],
    errores=['Confundir ruler (regla) y rubber (goma).', 'Decir *in the table para «encima de la mesa».', 'Olvidar «please».'],
    videos=[('m4ri3ciWEak', 'School objects: English song', 'Il Burbero Maestro Nicola')],
    mas=r'''<p>Esconde un objeto en tu cuarto y da pistas en inglés: «It’s under the bed!».</p>''',
)
