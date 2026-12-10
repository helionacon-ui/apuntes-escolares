from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['parler', 'finir', 'être', 'avoir'],
                 [('je', ['parle', 'finis', 'suis', 'ai']), ('tu', ['parles', 'finis', 'es', 'as']), ('il / elle / on', ['parle', 'finit', 'est', 'a']),
                  ('nous', ['parlons', 'finissons', 'sommes', 'avons']), ('vous', ['parlez', 'finissez', 'êtes', 'avez']), ('ils / elles', ['parlent', 'finissent', 'sont', 'ont'])],
                 w0=110, cw=86, rh=26, size=12.5, label='Presente de parler, finir, être y avoir')
    rows = [('ne … pas', 'no: Je ne parle pas allemand.', AC), ('ne … plus', 'ya no: Il ne fume plus.', C2), ('ne … jamais', 'nunca: Elle ne mange jamais de viande.', C3),
            ('ne … rien', 'nada: Je ne vois rien.', C4), ('ne … personne', 'nadie: Il n’y a personne.', C5), ('n’ + vocal', 'Je n’aime pas le froid.', MU)]
    f2 = tabla(rows, x2=140, size=12.5, label='La negación')
    return [('El presente', f1, 'Los verbos en -er son los más frecuentes: las terminaciones -e, -es, -e, -ent no se pronuncian.'),
            ('Negar', f2, 'La negación rodea al verbo: ne delante y pas (o plus, jamais, rien…) detrás.')]


T = dict(
    n=1, id='present', titulo='Le présent et la négation', bloque='Grammaire', saberes=['A4', 'A3'],
    objetivo='Conjugar en presente los verbos en -er, -ir y los irregulares más usados (être, avoir, aller, faire), y formar frases negativas con ne… pas, plus, jamais y rien.',
    flash=[
        'Verbos en -er: -e, -es, -e, -ons, -ez, -ent. Solo -ons y -ez suenan.',
        'Verbos en -ir tipo finir: -is, -is, -it, -issons, -issez, -issent.',
        'Irregulares clave: être (suis, es, est…), avoir (ai, as, a…), aller (vais, vas, va…), faire (fais, fait, faisons…).',
        'Negación: ne + verbo + pas. Ante vocal, ne → n’.',
        'on = nosotros en el habla diaria, con verbo en 3.ª persona: on va au cinéma.',
    ],
    cero=[
        'En francés el sujeto es obligatorio: «hablo» es je parle, nunca solo parle.',
        'Muchas terminaciones se escriben pero no se oyen: je parle, tu parles e ils parlent suenan igual.',
        'je se apostrofa ante vocal o h muda: j’aime, j’habite.',
    ],
    fondo=[
        ('Los tres grupos', r'''<p>El <b>primer grupo</b> son los verbos en <b>-er</b> (casi todos regulares): <i>j’habite à Cartagena, nous regardons la mer</i>. El <b>segundo grupo</b>, en <b>-ir</b> con <b>-iss-</b> en plural: <i>nous finissons, ils choisissent</i>. El <b>tercer grupo</b> reúne los irregulares: <i>être, avoir, aller, faire, prendre, venir, pouvoir, vouloir, devoir, savoir</i>. Conviene aprenderlos de memoria porque son los más usados.</p>'''),
        ('Pequeños cambios ortográficos', r'''<p>Algunos verbos en -er cambian para mantener el sonido: <i>manger → nous mangeons</i> (la e mantiene el sonido suave de la g), <i>commencer → nous commençons</i> (ç ante o). Otros cambian la vocal o doblan consonante: <i>acheter → j’achète, appeler → j’appelle, préférer → je préfère</i>.</p>'''),
        ('La negación', r'''<p>Se coloca <b>ne</b> delante del verbo y <b>pas</b> detrás: <i>Je ne suis pas de Murcia, je suis de Lorca</i>. Con otras palabras: <i>ne… plus</i> (ya no), <i>ne… jamais</i> (nunca), <i>ne… rien</i> (nada), <i>ne… personne</i> (nadie). Tras la negación, un, une, des y du, de la pasan a <b>de</b>: <i>J’ai un chien → Je n’ai pas de chien</i>.</p>
<div class="box trap"><b>Cuidado</b> En la conversación informal se oye «je sais pas», sin ne; en un examen escrito, pon siempre ne.</div>'''),
    ],
    reel='f4-t1-present', sim=('conjugue', 'Conjugueur', 'Elige un verbo, una persona y un tiempo: verás la forma conjugada, si es regular y un ejemplo.'),
    ejemplos=[
        dict(t='Conjugar', enun='Complète : «Nous ___ (habiter) près du port et nous ___ (finir) les cours à 14 h 30.»',
             sol='<p>habiter es del primer grupo: nous + -ons. finir es del segundo: nous + -issons.</p><p class="sol-ok">habitons / finissons.</p>'),
        dict(t='Irregulares', enun='Complète : «Mes parents ___ (aller) au marché de Santa Florentina et moi, je ___ (faire) mes devoirs.»',
             sol='<p>aller: ils vont. faire: je fais.</p><p class="sol-ok">vont / fais.</p>'),
        dict(t='Negar', enun='Mets à la forme négative : «J’ai des frères.» y «Elle aime le basket.»',
             sol='<p>Tras la negación, des → de; le se mantiene porque es artículo definido.</p><p class="sol-ok">Je n’ai pas de frères. / Elle n’aime pas le basket.</p>'),
    ],
    test=[
        dict(q='Vous ___ français ?', o=[
            ('parlez', True, 'vous → -ez.'),
            ('parlons', False, 'Es la forma de nous.'),
            ('parles', False, 'Es la forma de tu.'),
            ('parlent', False, 'Es la forma de ils.')]),
        dict(q='Ils ___ quinze ans.', o=[
            ('ont', True, 'La edad se dice con avoir: ils ont.'),
            ('sont', False, 'En francés la edad va con avoir, no con être.'),
            ('font', False, 'faire no expresa la edad.'),
            ('vont', False, 'aller no expresa la edad.')]),
        dict(q='Forma negativa de «Je mange de la viande»:', o=[
            ('Je ne mange pas de viande.', True, 'de la → de tras la negación.'),
            ('Je ne mange pas de la viande.', False, 'Tras pas, el partitivo pasa a de.'),
            ('Je mange ne pas de viande.', False, 'ne va delante del verbo.'),
            ('Je pas mange de viande.', False, 'Falta ne y el orden es incorrecto.')]),
        dict(q='Nous ___ (manger) à la cantine.', o=[
            ('mangeons', True, 'Se añade e para conservar el sonido suave de la g.'),
            ('mangons', False, 'Falta la e.'),
            ('mangez', False, 'Es la forma de vous.'),
            ('mange', False, 'Es la forma de je o il.')]),
    ],
    trucos=['Aprende los irregulares como una canción: je suis, tu es, il est…', 'La edad, el hambre y el frío van con avoir: j’ai 15 ans, j’ai faim, j’ai froid.', 'Lee en voz alta: así recordarás qué letras no suenan.'],
    errores=['*Je suis 15 ans → J’ai 15 ans.', 'Olvidar ne: *Je parle pas.', '*Je ai → J’ai.'],
    videos=[('sk38oHcD6gs', 'La negación en francés: el uso de ne... pas', 'Lección Francés Fácil')],
    mas=r'''<p>Escribe diez frases sobre tu rutina en presente y cinco sobre lo que no haces nunca (ne… jamais). Léelas en voz alta y grábate para comprobar la pronunciación.</p>''',
)
