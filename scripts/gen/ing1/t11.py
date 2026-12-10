from svgs import *
from ._fig import tabla


def figs():
    rows = [('Verb + -ing', 'enjoy, avoid, mind, finish, suggest, keep, can’t stand', AC), ('Verb + to', 'want, decide, hope, plan, promise, refuse, manage', C2),
            ('Ambos, distinto sentido', 'remember, forget, stop, try', C4), ('Preposición + -ing', 'interested in learning, good at swimming', C3), ('Sujeto', 'Swimming is good for you.', C6)]
    f1 = tabla(rows, w=600, x2=150, size=12.5, label='Gerundio o infinitivo')
    rows = [('Adición', 'moreover, furthermore, in addition, besides', AC), ('Contraste', 'however, although, despite, whereas, nevertheless', C4), ('Causa', 'because, since, as, due to', C2),
            ('Consecuencia', 'so, therefore, as a result, consequently', C3), ('Finalidad', 'to, in order to, so that', C5), ('Phrasal verbs', 'look after, give up, find out, run out of, put off', C6)]
    f2 = tabla(rows, w=600, x2=120, size=12.5, label='Conectores y phrasal verbs frecuentes')
    return [('Gerundio e infinitivo', f1, 'Remember to call (no lo olvides) ≠ remember calling (recuerdo haberlo hecho).'),
            ('Conectores', f2, 'Despite y due to van seguidos de sustantivo o -ing.')]


T = dict(
    n=11, id='useofenglish', titulo='Use of English: gerunds, infinitives, linkers and phrasal verbs', bloque='Use of English', saberes=['A4', 'A6', 'A5'],
    objetivo='Elegir gerundio o infinitivo tras verbos, adjetivos y preposiciones, usar conectores de adición, contraste, causa, consecuencia y finalidad, y reconocer los phrasal verbs más frecuentes.',
    flash=[
        'enjoy / avoid / mind / finish + -ing; want / decide / hope / manage + to.',
        'Tras preposición, siempre -ing: before leaving, interested in reading.',
        'stop to do (parar para) ≠ stop doing (dejar de).',
        'although + oración; despite / in spite of + sustantivo o -ing.',
        'Phrasal verbs: give up (dejar), look forward to (tener ganas de), find out (descubrir).',
    ],
    cero=[
        'Algunos verbos van seguidos de -ing y otros de to + verbo: hay que aprenderlos.',
        'Los conectores unen ideas y dan coherencia.',
        'Un phrasal verb es un verbo con partícula que cambia el significado: look (mirar) / look after (cuidar).',
    ],
    fondo=[
        ('Gerundio', r'''<p>Tras verbos como <i>enjoy, avoid, mind, finish, keep, practise, suggest, can't stand</i>: <i>I enjoy <b>reading</b>.</i> Tras preposiciones: <i>She's good <b>at drawing</b>. Thanks <b>for coming</b>. I'm looking forward <b>to seeing</b> you</i> (aquí <i>to</i> es preposición). Como sujeto: <i><b>Recycling</b> is essential.</i></p>'''),
        ('Infinitivo', r'''<p>Tras <i>want, would like, decide, hope, plan, promise, refuse, manage, afford, offer</i>: <i>We decided <b>to go</b> to Águilas.</i> Tras adjetivos: <i>It's easy <b>to understand</b>.</i> Para expresar finalidad: <i>I went to the market <b>to buy</b> fruit.</i> Tras <i>make</i> y <i>let</i>, infinitivo sin to: <i>They made me <b>wait</b>.</i></p>'''),
        ('Conectores', r'''<p>Adición: <i>moreover, in addition</i>. Contraste: <i><b>Although</b> it was raining, we went out / <b>Despite</b> the rain, we went out / <b>However</b>, …</i>. Causa: <i>because of / due to + sustantivo</i>. Consecuencia: <i>therefore, as a result</i>. Finalidad: <i>in order to, so that</i>. En las redacciones, variarlos mejora mucho la nota.</p>'''),
        ('Phrasal verbs', r'''<p>Aprende los más frecuentes con un ejemplo: <i>get up, wake up, look after, look for, give up, turn on/off, put off (aplazar), find out, run out of, get on with (llevarse bien), take up (empezar un hobby), set up (montar)</i>. Muchos son separables: <i>turn the light off / turn it off</i>.</p>
<div class="box trap"><b>Cuidado</b> <i>Despite of</i> no existe: <i>despite</i> o <i>in spite of</i>.</div>'''),
    ],
    reel='i1-t11-useofenglish', sim=('cloze', 'Gap-fill trainer', 'Rellena los huecos del texto con la palabra adecuada y comprueba: verás la explicación de cada respuesta.'),
    ejemplos=[
        dict(t='Gerundio o infinitivo', enun='Complete: «I can’t afford ___ (buy) a new phone, so I’ll avoid ___ (spend) money this month.»',
             sol=r'''<p class="sol-ok">to buy · spending.</p>'''),
        dict(t='Remember', enun='Explain the difference: «Remember to lock the door» / «I remember locking the door».',
             sol=r'''<p class="sol-ok">to lock: no te olvides (acción futura). locking: recuerdo haberlo hecho (pasado).</p>'''),
        dict(t='Conectores', enun='Rewrite with despite: «Although she was tired, she finished the race.»',
             sol=r'''<p class="sol-ok">Despite being tired, she finished the race. / Despite her tiredness, …</p>'''),
    ],
    test=[
        dict(q='«I’m looking forward to ___ you.»', o=[('seeing', True, 'To es preposición.'), ('see', False, 'No.'), ('saw', False, 'No.'), ('be seeing', False, 'No.')]),
        dict(q='«She managed ___ the exam.»', o=[('to pass', True, 'Manage + to.'), ('passing', False, 'No.'), ('pass', False, 'No.'), ('passed', False, 'No.')]),
        dict(q='«___ the traffic, we arrived on time.»', o=[('Despite', True, '+ sustantivo.'), ('Although', False, '+ oración.'), ('However', False, 'No va así.'), ('Despite of', False, 'No existe.')]),
        dict(q='«My grandmother looks ___ my little brother after school.»', o=[('after', True, 'Cuidar.'), ('for', False, 'Buscar.'), ('up', False, 'Buscar en diccionario.'), ('out', False, 'Tener cuidado.')]),
    ],
    trucos=['Haz dos listas: verbos + -ing y verbos + to.', 'Preposición → -ing siempre.', 'Although + sujeto y verbo; despite + sustantivo.'],
    errores=['«Despite of».', '«I’m looking forward to see you».', '«Suggest to do».'],
    videos=[('D4QJ_irvoyw', 'Gerund (-ing) or infinitive (to)', 'JForrest English')],
    mas=r'''<p>Elige diez phrasal verbs de esta guía y escribe una pequeña historia que los use todos.</p>''',
)
