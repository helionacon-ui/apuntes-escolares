from svgs import *
from ._fig import tabla


def figs():
    rows = [('Present simple', 'hábitos, hechos, horarios: The ferry leaves at 9.', AC), ('Present continuous', 'ahora, temporal, planes: I’m studying for a test.', C2),
            ('Present perfect', 'experiencia, resultado, hasta ahora: I’ve lost my keys.', C3), ('Pres. perf. continuous', 'duración hasta ahora: I’ve been waiting for 20 min.', C4)]
    f1 = tabla(rows, w=600, x2=150, size=12.5, label='Los cuatro presentes')
    rows = [('Estado', 'know, believe, want, like, own, need, seem', AC), ('Sentidos', 'smell, taste, sound (como estado)', C2), ('Cambian', 'think (opinar / pensar), have (tener / tomar)', C4),
            ('Adverbios', 'always, usually, often, sometimes, never: antes del verbo principal', C6)]
    f2 = tabla(rows, w=600, x2=110, size=12.5, label='Verbos de estado y adverbios de frecuencia')
    return [('Presentes', f1, 'Elige por el significado: hábito, acción en curso o conexión con el pasado.'),
            ('Estado y frecuencia', f2, 'Los verbos de estado no suelen ir en forma continua.')]


T = dict(
    n=1, id='present', titulo='Present tenses and the present perfect', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Usar el present simple y continuous, distinguir los verbos de estado y de acción, y emplear el present perfect simple y continuous con for, since, already, yet, just y ever.',
    flash=[
        'Present simple: rutinas, hechos generales, horarios. Third person: works, goes, studies.',
        'Present continuous: be + -ing para acciones en curso, temporales o planes fijados.',
        'Verbos de estado (know, want, like…) no suelen ir en continuous.',
        'Present perfect: have/has + participio; for (duración), since (inicio), already, yet, just, ever, never.',
        'Present perfect continuous: have been + -ing para enfatizar la duración.',
    ],
    cero=[
        '«Juego al fútbol los sábados» → I play; «Estoy jugando ahora» → I’m playing.',
        '«He perdido las llaves» se dice igual en inglés: I’ve lost my keys.',
        'Los adverbios de frecuencia van delante del verbo: I often go…',
    ],
    fondo=[
        ('Simple y continuous', r'''<p>El <b>present simple</b> describe lo habitual o permanente: <i>My parents <b>work</b> in Cartagena.</i> El <b>continuous</b>, lo que está pasando o es temporal: <i>This week I'<b>m working</b> in a summer camp.</i> También sirve para planes ya organizados: <i>We'<b>re meeting</b> at the Plaza de las Flores at six.</i> Ojo con la ortografía: <i>study → studies, watch → watches, swim → swimming, make → making</i>.</p>'''),
        ('Verbos de estado', r'''<p>Expresan estados, no acciones: pensamiento (<i>know, believe, understand</i>), emoción (<i>like, love, hate, want</i>), posesión (<i>have, own, belong</i>). Por eso: <i>I <b>don't understand</b></i>, no <i>I'm not understanding</i>. Algunos cambian de significado: <i>I <b>think</b> it's a good idea</i> (opino) / <i>I'<b>m thinking</b> about the trip</i> (estoy pensando).</p>'''),
        ('Present perfect', r'''<p>Conecta el pasado con el presente: experiencias (<i>Have you <b>ever been</b> to London?</i>), resultados (<i>She'<b>s broken</b> her leg</i>) y situaciones que continúan (<i>We've <b>lived</b> here <b>for</b> five years / <b>since</b> 2020</i>). <b>Already</b> en afirmativas, <b>yet</b> en negativas y preguntas al final, <b>just</b> para algo muy reciente.</p>'''),
        ('Present perfect continuous', r'''<p>Destaca la duración o la actividad: <i>I'<b>ve been studying</b> for three hours</i> (y estoy cansado). Compara: <i>I've <b>read</b> three chapters</i> (resultado, cuántos) / <i>I've <b>been reading</b> all afternoon</i> (actividad).</p>
<div class="box trap"><b>Cuidado</b> En español decimos «Vivo aquí desde 2020»; en inglés no vale el presente: <i>I've lived here since 2020.</i></div>'''),
    ],
    reel='i1-t1-present', sim=('tenses', 'Tense timeline', 'Elige un tiempo verbal: verás en la línea de tiempo cuándo ocurre la acción, su estructura y un ejemplo.'),
    ejemplos=[
        dict(t='Simple o continuous', enun='Complete: «Lucía usually ___ (walk) to school, but today she ___ (take) the bus because it ___ (rain).»',
             sol=r'''<p class="sol-ok">walks (hábito) · is taking (hoy, temporal) · is raining (ahora).</p>'''),
        dict(t='For o since', enun='Complete: «I’ve known Pablo ___ primary school» y «They’ve been married ___ twenty years».',
             sol=r'''<p class="sol-ok">since (punto de inicio) · for (duración).</p>'''),
        dict(t='Already, yet, just', enun='Rewrite with the word in brackets: «I have finished my project.» (already) / «Have you finished?» (yet)',
             sol=r'''<p class="sol-ok">I have already finished my project. · Have you finished yet?</p>'''),
    ],
    test=[
        dict(q='«Water ___ at 100 °C.»', o=[('boils', True, 'Hecho general.'), ('is boiling', False, 'No es temporal.'), ('has boiled', False, 'No.'), ('boil', False, 'Falta la -s.')]),
        dict(q='«I ___ what you mean.»', o=[('understand', True, 'Verbo de estado.'), ('am understanding', False, 'No suele ir en continuous.'), ('have understood', False, 'No es el sentido.'), ('understands', False, 'Persona.')]),
        dict(q='«She ___ in Murcia since 2018.»', o=[('has lived', True, 'since + present perfect.'), ('lives', False, 'Calco del español.'), ('lived', False, 'No.'), ('is living', False, 'No con since.')]),
        dict(q='«Have you ___ been to Ireland?»', o=[('ever', True, 'Experiencia.'), ('yet', False, 'Al final.'), ('already', False, 'No en esta posición de pregunta.'), ('since', False, 'No.')]),
    ],
    trucos=['Busca marcadores: now, at the moment → continuous; usually, every day → simple.', 'Since + punto; for + periodo.', 'Yet al final de la frase.'],
    errores=['Usar presente con since/for.', 'Poner verbos de estado en continuous.', 'Olvidar la -s de tercera persona.'],
    videos=[('jFAF-SrZDe4', 'Present perfect vs simple past, explicado en español', 'Teacher Cynthia')],
    mas=r'''<p>Escribe un párrafo sobre tu rutina y otro sobre lo que has hecho este curso (present perfect). Compara los marcadores que has usado en cada uno.</p>''',
)
