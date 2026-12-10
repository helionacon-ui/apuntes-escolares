from svgs import *
from ._fig import tabla


def figs():
    rows = [('Entonación', 'Tu viens ce soir ? (oral, informal)', AC), ('Est-ce que', 'Est-ce que tu viens ce soir ?', C2), ('Inversión', 'Viens-tu ce soir ? (formal)', C3),
            ('Con il / elle', 'Parle-t-il anglais ? (t entre vocales)', C4), ('Interrogativos', 'où, quand, comment, pourquoi, combien, qui, que', C5), ('quel', 'quel, quelle, quels, quelles + nombre', MU)]
    f1 = tabla(rows, x2=130, size=12.5, label='Tres maneras de preguntar')
    rows2 = [('qui', 'sujeto: le garçon qui parle', AC), ('que / qu’', 'COD: le film que j’ai vu', C2), ('où', 'lugar o tiempo: la ville où je vis, le jour où…', C3),
             ('dont', 'sustituye de: le livre dont je parle', C4)]
    f2 = tabla(rows2, x2=110, size=12.5, label='Pronombres relativos')
    return [('Preguntar', f1, 'Las tres formas significan lo mismo; cambia el registro.'),
            ('Unir frases', f2, 'qui va seguido de verbo; que, de sujeto + verbo.')]


T = dict(
    n=5, id='questions', titulo='Poser des questions et relier des phrases', bloque='Grammaire', saberes=['A4', 'A3', 'A6'],
    objetivo='Hacer preguntas con entonación, est-ce que e inversión, usar los interrogativos y quel, y unir frases con los relativos qui, que, où y dont.',
    flash=[
        'Tres preguntas: Tu viens ? / Est-ce que tu viens ? / Viens-tu ?',
        'Inversión con il/elle y verbo acabado en vocal: -t- (A-t-il… ?).',
        'Interrogativos: où, quand, comment, pourquoi (parce que), combien, qui, que / qu’est-ce que.',
        'quel concuerda con el nombre: quel âge, quelle heure, quels films, quelles chansons.',
        'Relativos: qui (sujeto), que (COD), où (lugar/tiempo), dont (de).',
    ],
    cero=[
        'En el habla diaria basta con subir la entonación al final.',
        'Est-ce que es un «comodín» que convierte cualquier frase en pregunta.',
        'qui o que: si después viene directamente un verbo, qui; si viene un sujeto, que.',
    ],
    fondo=[
        ('Preguntas totales y parciales', r'''<p>Para respuestas sí/no: <i>Est-ce que tu aimes le foot ?</i> Para pedir información, el interrogativo va al principio: <i><b>Où</b> est-ce que tu habites ? <b>Comment</b> tu t’appelles ? <b>Pourquoi</b> tu ris ? — <b>Parce que</b>…</i> «¿Qué?» es <b>qu’est-ce que</b> (o <b>que</b> con inversión): <i>Qu’est-ce que tu fais ? / Que fais-tu ?</i></p>'''),
        ('Quel y la inversión', r'''<p><b>quel</b> pregunta por un nombre y concuerda: <i>Quelle est ta matière préférée ? Quels sports pratiques-tu ?</i> En la <b>inversión</b>, el pronombre sujeto va detrás del verbo con guion: <i>Habitez-vous à Lorca ?</i> Si el verbo acaba en vocal y el sujeto es il/elle/on, se añade <b>-t-</b>: <i>Joue-t-elle au tennis ?</i></p>'''),
        ('Relativos', r'''<p>Unen dos frases sin repetir: <i>J’ai une amie. Elle habite à Cieza. → J’ai une amie <b>qui</b> habite à Cieza.</i> <i>C’est le parc. Je préfère ce parc. → C’est le parc <b>que</b> je préfère.</i> <i>Voici la plage <b>où</b> nous allons en juillet.</i> <i>C’est le prof <b>dont</b> je t’ai parlé</i> (parler de).</p>
<div class="box trap"><b>Cuidado</b> que se apostrofa ante vocal (qu’il), pero qui nunca: l’ami qui arrive.</div>'''),
    ],
    reel='f2-t5-questions', sim=('questions', 'Fabrique ta question', 'Elige una frase y un tipo de pregunta: el simulador construye la versión con entonación, est-ce que o inversión.'),
    ejemplos=[
        dict(t='Tres registros', enun='Transforme «Vous parlez espagnol» en question de trois façons.',
             sol='<p>Entonación, est-ce que, inversión.</p><p class="sol-ok">Vous parlez espagnol ? · Est-ce que vous parlez espagnol ? · Parlez-vous espagnol ?</p>'),
        dict(t='Quel', enun='Complète : «___ heure est-il ?» — «___ sont tes chanteurs préférés ?»',
             sol='<p>heure es femenino singular; chanteurs, masculino plural.</p><p class="sol-ok">Quelle / Quels.</p>'),
        dict(t='Relativos', enun='Une : «C’est un village. Mes grands-parents sont nés dans ce village.»',
             sol='<p>Lugar → où.</p><p class="sol-ok">C’est le village où mes grands-parents sont nés.</p>'),
    ],
    test=[
        dict(q='___ tu fais ce week-end ?', o=[
            ('Qu’est-ce que', True, '«¿Qué haces?» con est-ce que.'),
            ('Quel', False, 'quel va con un nombre.'),
            ('Qui', False, 'qui pregunta por personas.'),
            ('Quoi est-ce que', False, 'No existe así.')]),
        dict(q='Inversión correcta:', o=[
            ('A-t-il un chien ?', True, 'Se añade -t- entre vocales.'),
            ('A-il un chien ?', False, 'Falta la -t-.'),
            ('Il-a un chien ?', False, 'Orden incorrecto.'),
            ('Est-il a un chien ?', False, 'Mezcla dos verbos.')]),
        dict(q='Le livre ___ je lis est passionnant.', o=[
            ('que', True, 'COD: le sigue un sujeto (je).'),
            ('qui', False, 'Le sigue un sujeto, no un verbo.'),
            ('où', False, 'No es lugar.'),
            ('dont', False, 'lire no lleva de.')]),
        dict(q='La fille ___ chante est ma cousine.', o=[
            ('qui', True, 'Sujeto del verbo chante.'),
            ('que', False, 'Le sigue directamente un verbo.'),
            ('dont', False, 'chanter no lleva de.'),
            ('quelle', False, 'Es interrogativo.')]),
    ],
    trucos=['Pregunta informal: sube la voz. Formal: inversión.', 'Verbo detrás → qui. Sujeto detrás → que.', 'quel siempre al lado de un nombre o de être.'],
    errores=['*Quoi tu fais ? (en escrito) → Qu’est-ce que tu fais ?', '*Qu’il arrive (relativo sujeto) → qui arrive.', '*A-il → A-t-il.'],
    videos=[('75DrykbLFK4', 'Cómo hacer preguntas en francés (parte 1)', 'Aprenda Francés con Pascal')],
    mas=r'''<p>Prepara diez preguntas para entrevistar a un estudiante francés que visita tu instituto: usa al menos tres formas de preguntar y cinco interrogativos distintos.</p>''',
)
