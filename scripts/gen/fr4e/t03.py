from svgs import *
from ._fig import tabla


def figs():
    rows = [('Raíz', 'nous parlons → parl-, nous finissons → finiss-', AC), ('je / tu', '-ais: je parlais, tu finissais', C2), ('il / elle / on', '-ait: il faisait', C3),
            ('nous / vous', '-ions, -iez: nous allions, vous aviez', C4), ('ils / elles', '-aient: ils étaient', C5), ('Única excepción', 'être → ét-: j’étais', MU)]
    f1 = tabla(rows, x2=150, size=12.5, label='Formación del imparfait')
    w, b = 440, ''
    b += line(20, 70, w - 20, 70, FG, 2, dash=False)
    b += f'<rect x="40" y="52" width="360" height="36" rx="6" fill="{C2}" opacity=".18"/>' + txt(220, 108, 'imparfait: il pleuvait (fondo, duración)', C2, 12.5)
    b += f'<circle cx="250" cy="70" r="9" fill="{AC}"/>' + txt(250, 40, 'passé composé: le téléphone a sonné', AC, 12.5)
    f2 = svg(w, 124, b, 'Imparfait y passé composé en una línea de tiempo')
    return [('Formar el imparfait', f1, 'Se parte de la forma de nous en presente y se cambian las terminaciones. Solo être es irregular.'),
            ('Fondo y acción', f2, 'El imparfait pinta el decorado; el passé composé cuenta lo que pasa de golpe.')]


T = dict(
    n=3, id='imparfait', titulo='L’imparfait et le récit au passé', bloque='Grammaire', saberes=['A4', 'A3', 'A7'],
    objetivo='Formar el imparfait, usarlo para describir y hablar de hábitos pasados, y combinarlo con el passé composé al contar una historia.',
    flash=[
        'imparfait = raíz de nous (presente) + -ais, -ais, -ait, -ions, -iez, -aient.',
        'être es el único irregular: j’étais, nous étions.',
        'Usos: descripción en pasado, hábitos («antes…»), acción en curso interrumpida.',
        'passé composé: acciones puntuales que hacen avanzar la historia.',
        'quand + passé composé interrumpe; pendant que + imparfait da el fondo.',
    ],
    cero=[
        'El imparfait se parece al pretérito imperfecto: «cuando era pequeño jugaba» = quand j’étais petit, je jouais.',
        'Si en español usarías «-aba / -ía», piensa en imparfait.',
        'Si usarías «-é / -ó» (una vez, terminado), piensa en passé composé.',
    ],
    fondo=[
        ('Formación', r'''<p>Toma la forma de <b>nous</b> en presente, quita -ons y añade las terminaciones: <i>nous faisons → je faisais; nous prenons → tu prenais; nous avons → il avait</i>. Los verbos en -cer y -ger conservan el sonido: <i>je mangeais, il commençait</i>. El único irregular es <b>être</b>: <i>j’étais, tu étais, il était, nous étions, vous étiez, ils étaient</i>.</p>'''),
        ('Cuándo usarlo', r'''<p>Para <b>describir</b> en pasado (personas, lugares, tiempo, sentimientos): <i>Il faisait beau, la mer était calme</i>. Para <b>hábitos</b>: <i>Quand j’étais petite, j’allais chaque été à La Manga</i>. Para una acción <b>en curso</b> que otra interrumpe: <i>Je regardais la télé quand mon frère est entré</i>.</p>'''),
        ('Contar una historia', r'''<p>Un relato mezcla los dos tiempos: el imparfait da el contexto y el passé composé los hechos. <i>C’<b>était</b> un samedi d’août. Nous <b>marchions</b> dans le port de Carthagène quand nous <b>avons vu</b> un dauphin. Tout le monde <b>a crié</b>.</i> Los conectores ayudan: <i>d’abord, puis, ensuite, soudain, finalement</i>.</p>
<div class="box trap"><b>Cuidado</b> No traduzcas palabra por palabra: «estuve dos horas» (duración cerrada) es j’ai été / je suis resté deux heures, no imparfait.</div>'''),
    ],
    reel='f4-t3-imparfait', sim=('recit', 'Raconte l’histoire', 'Completa la historia: en cada hueco elige imparfait o passé composé y lee por qué.'),
    ejemplos=[
        dict(t='Formar', enun='Donne l’imparfait : «nous (finir)», «je (être)», «ils (avoir)».',
             sol='<p>finir: nous finissons → finiss-. être es irregular. avoir: nous avons → av-.</p><p class="sol-ok">nous finissions · j’étais · ils avaient.</p>'),
        dict(t='Hábito', enun='Traduce : «Cuando tenía diez años, jugaba al fútbol todos los sábados».',
             sol='<p>Descripción y hábito → imparfait.</p><p class="sol-ok">Quand j’avais dix ans, je jouais au foot tous les samedis.</p>'),
        dict(t='Interrupción', enun='Complète : «Je ___ (dormir) quand le téléphone ___ (sonner).»',
             sol='<p>Acción en curso → imparfait; interrupción puntual → passé composé.</p><p class="sol-ok">dormais / a sonné.</p>'),
    ],
    test=[
        dict(q='Imparfait de «nous (aller)»:', o=[
            ('nous allions', True, 'nous allons → all- + -ions.'),
            ('nous allons', False, 'Es presente.'),
            ('nous sommes allés', False, 'Es passé composé.'),
            ('nous irons', False, 'Es futuro.')]),
        dict(q='Quand j’étais petit, je ___ peur du noir.', o=[
            ('avais', True, 'Estado habitual en el pasado.'),
            ('ai eu', False, 'No es un hecho puntual.'),
            ('aurai', False, 'Es futuro.'),
            ('suis', False, 'Es presente y con el verbo equivocado.')]),
        dict(q='Soudain, quelqu’un ___ à la porte.', o=[
            ('a frappé', True, '«soudain» marca una acción puntual.'),
            ('frappait', False, 'soudain pide passé composé.'),
            ('frappe', False, 'Es presente.'),
            ('frappera', False, 'Es futuro.')]),
        dict(q='Il ___ beau et nous étions contents.', o=[
            ('faisait', True, 'Descripción del tiempo → imparfait.'),
            ('a fait', False, 'Es descripción, no hecho.'),
            ('fait', False, 'Es presente.'),
            ('fera', False, 'Es futuro.')]),
    ],
    trucos=['Imparfait = decorado; passé composé = acción.', 'Las terminaciones -ais, -ait, -aient suenan igual.', 'Usa soudain, tout à coup, un jour para lanzar la acción.'],
    errores=['*nous étons → nous étions.', 'Contar toda la historia en imparfait: nada avanza.', '*je mangais → je mangeais.'],
    videos=[('giKe4YBCHxY', "L'imparfait: cómo y cuándo usarlo", 'Francés Versión Beta')],
    mas=r'''<p>Escribe un relato de 80 palabras que empiece por «C’était une nuit d’été à Carthagène…». Subraya los verbos en imparfait en un color y los de passé composé en otro.</p>''',
)
