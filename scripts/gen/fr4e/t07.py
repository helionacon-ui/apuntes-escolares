from svgs import *
from ._fig import tabla


def figs():
    rows = [('COD', 'me, te, le, la, nous, vous, les', AC), ('Ejemplo COD', 'Tu vois Léa ? → Oui, je la vois.', AC), ('COI (à + persona)', 'me, te, lui, nous, vous, leur', C2),
            ('Ejemplo COI', 'Tu parles à Léa ? → Oui, je lui parle.', C2), ('y', 'lugar: Tu vas à Murcie ? → J’y vais.', C3), ('en', 'de + cosa / cantidad: Tu veux du pain ? → J’en veux.', C4)]
    f1 = tabla(rows, x2=150, size=12.5, label='Pronombres complemento')
    w, b = 440, ''
    b += txt(220, 26, 'Je ne le lui donne pas.', FG, 18, 'middle', True)
    seq = [('ne', MU), ('me/te/nous/vous', C5), ('le/la/les', AC), ('lui/leur', C2), ('y', C3), ('en', C4), ('verbo', FG), ('pas', MU)]
    x = 8
    for t, c in seq:
        ww = 18 + len(t) * 7.2
        b += f'<rect x="{x}" y="50" width="{ww}" height="26" rx="5" fill="{c}" opacity=".18"/>' + txt(x + ww / 2, 68, t, c, 12, 'middle', True)
        x += ww + 4
    f2 = svg(max(w, x + 8), 92, b, 'Orden de los pronombres')
    return [('Qué sustituye cada uno', f1, 'COD sin preposición; COI con à + persona; y para lugares; en para cosas con de o cantidades.'),
            ('El orden', f2, 'Todos van delante del verbo conjugado (o del infinitivo), dentro de la negación.')]


T = dict(
    n=7, id='pronoms', titulo='Les pronoms COD, COI, y et en', bloque='Grammaire', saberes=['A4', 'A6'],
    objetivo='Sustituir complementos por pronombres (le, la, les, lui, leur, y, en), colocarlos delante del verbo y evitar repeticiones en un texto.',
    flash=[
        'COD: le, la, l’, les → J’achète le pain → Je l’achète.',
        'COI (à + persona): lui, leur → Je parle à mes parents → Je leur parle.',
        'y sustituye un lugar (à, en, chez…): J’y vais.',
        'en sustituye de + cosa o una cantidad: J’en ai deux.',
        'Posición: delante del verbo; en el imperativo afirmativo, detrás con guion (Mange-le !).',
    ],
    cero=[
        'Es como en español «lo veo», «le hablo», pero en francés no se pegan al final del infinitivo: je vais le voir.',
        'Primero pregúntate: ¿hay preposición? Sin preposición → COD; con à + persona → COI.',
        'en no tiene equivalente directo en español: «¿Tienes hermanos? Sí, tengo dos» = Oui, j’en ai deux.',
    ],
    fondo=[
        ('COD y COI', r'''<p>El <b>COD</b> va sin preposición: <i>Tu regardes <b>le match</b> ? Oui, je <b>le</b> regarde.</i> El <b>COI</b> va con à + persona: <i>Tu écris <b>à ta grand-mère</b> ? Oui, je <b>lui</b> écris.</i> Verbos con COI frecuentes: <i>parler à, téléphoner à, écrire à, répondre à, donner à, demander à</i>.</p>'''),
        ('y y en', r'''<p><b>y</b> sustituye un lugar: <i>Tu vas <b>à la piscine</b> ? Oui, j’<b>y</b> vais lundi.</i> <b>en</b> sustituye un complemento con de o un partitivo: <i>Tu manges <b>des fruits</b> ? Oui, j’<b>en</b> mange.</i> Con números se repite la cantidad: <i>Combien de frères as-tu ? J’<b>en</b> ai <b>deux</b>.</i> Tu viens <b>de la plage</b> ? Oui, j’<b>en</b> viens.</p>'''),
        ('Dónde se colocan', r'''<p>Delante del verbo conjugado: <i>Je <b>la</b> connais</i>. Con negación, dentro: <i>Je ne <b>la</b> connais pas</i>. Con un infinitivo, delante del infinitivo: <i>Je vais <b>la</b> voir</i>. En tiempos compuestos, delante del auxiliar: <i>Je <b>l’</b>ai vue</i> (y el participio concuerda con un COD que va delante). En el imperativo afirmativo, detrás: <i>Prends-<b>le</b> ! Donne-<b>moi</b> ça !</i></p>
<div class="box trap"><b>Cuidado</b> leur pronombre (a ellos) no lleva s: je leur parle. Solo el posesivo leurs lleva s: leurs amis.</div>'''),
    ],
    reel='f4-t7-pronoms', sim=('pronoms', 'Remplace par un pronom', 'Elige una frase: el simulador marca el complemento, decide qué pronombre le corresponde y lo coloca paso a paso.'),
    ejemplos=[
        dict(t='COD', enun='Remplace : «Je regarde les photos de Carthagène.»',
             sol='<p>les photos: COD plural → les.</p><p class="sol-ok">Je les regarde.</p>'),
        dict(t='COI', enun='Remplace : «Elle téléphone à ses amies.»',
             sol='<p>à + personas en plural → leur.</p><p class="sol-ok">Elle leur téléphone.</p>'),
        dict(t='y / en', enun='Réponds avec y ou en : «Tu vas au stade Cartagonova ?» — «Tu as des cousins ?» (trois)',
             sol='<p>Lugar → y. Cantidad → en + número.</p><p class="sol-ok">Oui, j’y vais. / Oui, j’en ai trois.</p>'),
    ],
    test=[
        dict(q='Tu connais Paul ? — Oui, je ___ connais.', o=[
            ('le', True, 'COD masculino singular.'),
            ('lui', False, 'connaître lleva COD.'),
            ('la', False, 'Paul es masculino.'),
            ('en', False, 'No es una cantidad.')]),
        dict(q='Tu parles à ton prof ? — Oui, je ___ parle.', o=[
            ('lui', True, 'parler à + persona → lui.'),
            ('le', False, 'Hay preposición à: COI.'),
            ('y', False, 'y no sustituye a personas.'),
            ('leur', False, 'Es singular.')]),
        dict(q='Tu veux de l’eau ? — Oui, j’___ veux.', o=[
            ('en', True, 'Partitivo → en.'),
            ('y', False, 'y es para lugares.'),
            ('la', False, 'Con partitivo se usa en.'),
            ('lui', False, 'No es una persona.')]),
        dict(q='Je vais ___ voir demain (a ella).', o=[
            ('la', True, 'Delante del infinitivo.'),
            ('lui', False, 'voir lleva COD.'),
            ('elle', False, 'Es pronombre tónico.'),
            ('les', False, 'Es singular.')]),
    ],
    trucos=['¿à + persona? lui/leur. ¿à + lugar? y.', 'Con cantidades, en + número.', 'Lee la frase entera: el pronombre siempre va antes del verbo que lo lleva.'],
    errores=['*Je vais voir-la → Je vais la voir.', '*Je leurs parle → Je leur parle.', '*Je le parle (a él) → Je lui parle.'],
    videos=[('NPS4hnCHv-4', "Les pronoms compléments d'objet direct et indirect (COD et COI)", 'Parlez-vous FRENCH : Cours de français')],
    mas=r'''<p>Coge un texto tuyo anterior y busca repeticiones. Sustitúyelas por pronombres y compara cuál suena más natural.</p>''',
)
