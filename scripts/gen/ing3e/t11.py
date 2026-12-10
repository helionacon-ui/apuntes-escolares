from svgs import *
from ._fig import tabla


def figs():
    rows = [('-er / -or', 'persona: teach → teacher, act → actor', AC), ('-ness', 'nombre: happy → happiness', C2), ('-ful / -less', 'adjetivo: care → careful / careless', C3),
            ('un- / dis- / im-', 'contrario: happy → unhappy, possible → impossible', C4), ('-ly', 'adverbio: quick → quickly', C5), ('-tion', 'nombre: inform → information', C6)]
    f1 = tabla(rows, x2=125, size=12.5, label='Formación de palabras')
    rows2 = [('look for', 'buscar', AC), ('give up', 'rendirse, dejar', C2), ('find out', 'averiguar', C3), ('get on with', 'llevarse bien', C4),
             ('look forward to + -ing', 'tener ganas de', C5), ('enjoy / avoid + -ing', 'gerundio tras ciertos verbos', C6), ('want / decide + to', 'infinitivo', MU)]
    f2 = tabla(rows2, x2=165, size=12, label='Phrasal verbs, gerundio e infinitivo')
    return [('Prefijos y sufijos', f1, 'Conociendo los afijos multiplicas tu vocabulario.'),
            ('Verbos', f2, 'Algunos verbos piden -ing y otros to + infinitivo: apréndelos en parejas.')]


T = dict(
    n=11, id='vocabulary', titulo='Vocabulary: word formation, phrasal verbs, -ing and to', bloque='Vocabulary', saberes=['A5', 'B1'],
    objetivo='Formar palabras con prefijos y sufijos, usar phrasal verbs frecuentes, elegir entre gerundio e infinitivo y evitar los falsos amigos más comunes.',
    flash=[
        'Sufijos de nombre (-ness, -tion, -ment), adjetivo (-ful, -less, -able) y adverbio (-ly).',
        'Prefijos negativos: un-, dis-, im-, in-, ir-.',
        'Phrasal verbs: verbo + partícula con significado nuevo.',
        'enjoy, avoid, finish, mind + -ing; want, decide, hope, plan + to.',
        'Falsos amigos: actually (en realidad), sensible (sensato), carpet (alfombra).',
    ],
    cero=[
        'Muchas palabras inglesas se forman como en español: con piezas.',
        'Los phrasal verbs son verbos con una partícula que cambia su sentido.',
        'Y algunas palabras se parecen al español pero significan otra cosa.',
    ],
    fondo=[
        ('Formación de palabras', r'''<p>Con una raíz se forman familias: <i>employ, employer, employee, employment, unemployed</i>. Los sufijos indican la categoría: <i>-ness, -ity, -tion, -ment</i> (nombres); <i>-ful, -less, -ous, -able, -ive</i> (adjetivos); <i>-ly</i> (adverbios). Los prefijos cambian el significado: <i>un-, dis-, im-</i> (contrario), <i>re-</i> (otra vez), <i>over-</i> (demasiado).</p>'''),
        ('Phrasal verbs', r'''<p><i>Turn on/off</i> (encender/apagar), <i>pick up</i> (recoger), <i>look after</i> (cuidar), <i>run out of</i> (quedarse sin), <i>set off</i> (salir de viaje), <i>put off</i> (aplazar). Apréndelos en frases: <i>We ran out of water on the way up to the Morrón de Espuña</i>.</p>'''),
        ('-ing o to', r'''<p>Tras preposición, siempre <b>-ing</b>: <i>I’m good at drawing</i>. Verbos + -ing: <i>enjoy, mind, avoid, finish, suggest, can’t stand</i>. Verbos + to: <i>want, decide, hope, plan, promise, need, would like</i>. Con <i>like/love/hate</i> se pueden usar ambos. <i>Stop smoking</i> (dejar de) ≠ <i>stop to smoke</i> (parar para).</p>
<div class="box trap"><b>Cuidado</b> «Embarrassed» es avergonzado, no embarazada (pregnant).</div>'''),
    ],
    reel='i3-t11-vocabulary', sim=('wordbuilder', 'Word builder', 'Elige una raíz y un afijo: verás la palabra resultante, su categoría y un ejemplo.'),
    ejemplos=[
        dict(t='Word formation', enun='Complete with the correct form of CARE: «Be ___ when you cross the road. He’s very ___: he always loses things.»',
             sol='<p>Adjetivo positivo y negativo.</p><p class="sol-ok">careful / careless.</p>'),
        dict(t='Phrasal verb', enun='Replace with a phrasal verb: «Can you take care of my dog this weekend?»',
             sol='<p>take care of = look after.</p><p class="sol-ok">Can you look after my dog this weekend?</p>'),
        dict(t='-ing o to', enun='Complete: «I decided ___ (join) the swimming club because I enjoy ___ (swim).»',
             sol='<p>decide + to; enjoy + -ing.</p><p class="sol-ok">to join / swimming.</p>'),
    ],
    test=[
        dict(q='The opposite of «possible» is…', o=[
            ('impossible', True, 'Prefijo im- delante de p.'),
            ('unpossible', False, 'No existe.'),
            ('dispossible', False, 'No existe.'),
            ('inpossible', False, 'Ante p, im-.')]),
        dict(q='I’m looking forward to ___ you.', o=[
            ('seeing', True, '«to» es preposición aquí: -ing.'),
            ('see', False, 'Tras preposición, -ing.'),
            ('to see', False, 'No.'),
            ('saw', False, 'No.')]),
        dict(q='«Actually» means…', o=[
            ('en realidad', True, 'Falso amigo.'),
            ('actualmente', False, 'Eso es «currently» o «nowadays».'),
            ('activamente', False, 'No.'),
            ('exactamente', False, 'No.')]),
        dict(q='We ___ milk, so I went to the shop.', o=[
            ('ran out of', True, 'Quedarse sin.'),
            ('looked for', False, 'Es buscar.'),
            ('gave up', False, 'Es rendirse.'),
            ('set off', False, 'Es salir de viaje.')]),
    ],
    trucos=['Aprende las palabras en familias.', 'Guarda los phrasal verbs con una frase de ejemplo.', 'Haz una lista de falsos amigos y repásala.'],
    errores=['*I enjoy to swim.', 'Usar «actually» como «actualmente».', '*I’m good at draw.'],
    videos=[('D4QJ_irvoyw', 'Gerund (-ing) or infinitive (to)', 'JForrest English')],
    mas=r'''<p>Usa un diccionario monolingüe en línea gratuito para buscar la familia de una palabra (por ejemplo, <i>create</i>) y prepara un mapa mental con todas sus formas.</p>''',
)
