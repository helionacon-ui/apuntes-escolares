from svgs import *
from ._fig import tabla


def figs():
    rows = [('I / You / We / They', 'play · watch · go', AC), ('He / She / It', 'plays · watches · goes', C4), ('Negativa', 'I don’t play · She doesn’t play', C2), ('Pregunta', 'Do you play? · Does he play?', C3)]
    f1 = tabla(rows, x2=170, size=14.5, label='Present simple')
    rows2 = [('get up', 'levantarse', AC), ('have breakfast', 'desayunar', C2), ('go to school', 'ir al cole', C3), ('have lunch', 'comer', C4), ('do homework', 'hacer los deberes', C5), ('go to bed', 'acostarse', C6)]
    f2 = tabla(rows2, x2=160, size=15, label='Daily routine')
    return [('Routines and habits', f1, 'Con he, she, it el verbo lleva -s: She gets up at 8.'),
            ('My day', f2, 'Ordena tu día con first, then, after that, finally.')]


T = dict(
    n=3, id='routine', titulo='My school and my day', bloque='Daily life', saberes=['A4', 'A3', 'A5'],
    objetivo='Hablar de la rutina diaria y del colegio con el presente simple, añadir la -s de la tercera persona y nombrar asignaturas y objetos de clase.',
    flash=[
        'I get up at 8. She gets up at 7.',
        'don’t / doesn’t para negar.',
        'Do you…? Does she…? para preguntar.',
        'Subjects: Maths, English, Science, Art, PE, Music.',
        'Classroom: pencil case, rubber, ruler, sharpener.',
    ],
    cero=[
        'El presente simple sirve para lo que haces siempre o a menudo.',
        'Con he, she e it el verbo cambia: play → plays.',
        'PE es Physical Education: Educación Física.',
    ],
    fondo=[
        ('Present simple', r'''<p>Usamos el presente simple para rutinas: <i>I go to school by bus. My sister walks to school.</i></p>
<p>Tercera persona (he, she, it): normalmente <b>+s</b> (<i>plays, reads</i>); <b>+es</b> si acaba en -sh, -ch, -o, -x (<i>watches, goes</i>); consonante + y → <b>-ies</b> (<i>study → studies</i>). <i>Have</i> → <b>has</b>.</p>'''),
        ('Negatives and questions', r'''<p>Negativa: <i>I <b>don’t</b> like Maths. He <b>doesn’t</b> like Maths</i> (sin -s en el verbo).</p>
<p>Pregunta: <i><b>Do</b> you have lunch at school? — Yes, I do. <b>Does</b> she play the piano? — No, she doesn’t.</i></p>
<div class="box trap"><b>Cuidado</b> Con doesn’t, el verbo no lleva -s: *She doesn’t plays.</div>'''),
        ('My school day', r'''<p><i>I get up at half past seven. First, I have breakfast. Then, I go to school. My favourite subject is Science. After school, I do my homework. Finally, I go to bed at ten.</i></p>'''),
    ],
    reel='i5p-t3-routine', sim=('routine', 'He, she, it: +s', 'Elige el verbo y el sujeto y mira cómo cambia la forma del presente simple.'),
    ejemplos=[
        dict(t='-s', enun='Complete: «My dad (work) in the port of Cartagena».',
             sol='<p>My dad = he → +s.</p><p class="sol-ok">works.</p>'),
        dict(t='Negativa', enun='Make it negative: «Ana watches TV in the morning».',
             sol='<p>doesn’t + verbo sin -s.</p><p class="sol-ok">Ana doesn’t watch TV in the morning.</p>'),
        dict(t='Pregunta', enun='Ask your friend if he plays football.',
             sol='<p>Do + you + verbo.</p><p class="sol-ok">Do you play football?</p>'),
    ],
    test=[
        dict(q='She ___ to school by bike.', o=[
            ('goes', True, 'go → goes (acaba en -o).'),
            ('go', False, 'Con she lleva -es.'),
            ('gos', False, 'Se escribe goes.'),
            ('going', False, 'No es presente simple.')]),
        dict(q='___ you like Science?', o=[
            ('Do', True, 'Do + you.'),
            ('Does', False, 'Does es para he/she/it.'),
            ('Are', False, 'No con like.'),
            ('Is', False, 'No.')]),
        dict(q='He ___ like carrots.', o=[
            ('doesn’t', True, 'he → doesn’t.'),
            ('don’t', False, 'Con he es doesn’t.'),
            ('isn’t', False, 'No con like.'),
            ('not', False, 'Falta el auxiliar.')]),
        dict(q='«Goma de borrar» is…', o=[
            ('rubber', True, 'En inglés americano, eraser.'),
            ('ruler', False, 'Es regla.'),
            ('sharpener', False, 'Es sacapuntas.'),
            ('pencil', False, 'Es lápiz.')]),
    ],
    trucos=['He, she, it: ¡la «s» se queda con ellos!', 'Usa first, then, after that y finally para ordenar.'],
    errores=['Olvidar la -s: *She play.', 'Poner -s después de doesn’t.', 'Usar «are» en preguntas con like.'],
    videos=[('iP85R3ZNw7I', 'My school day and daily routine', 'This Story English')],
    mas=r'''<p>Escribe tu horario de clase en inglés y cuélgalo en tu habitación. En ESO aprenderás los adverbios de frecuencia y el presente continuo con más detalle.</p>''',
)
