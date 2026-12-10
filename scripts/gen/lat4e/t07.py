from svgs import *
from ._fig import rejilla


def figs():
    f1 = rejilla(['Imperfecto', 'Futuro', 'Perfecto'], [('1.ª sg', ['ama-ba-m', 'ama-b-o', 'amav-i']), ('2.ª sg', ['ama-ba-s', 'ama-bi-s', 'amav-isti']), ('3.ª sg', ['ama-ba-t', 'ama-bi-t', 'amav-it']),
                                                         ('1.ª pl', ['ama-ba-mus', 'ama-bi-mus', 'amav-imus']), ('2.ª pl', ['ama-ba-tis', 'ama-bi-tis', 'amav-istis']), ('3.ª pl', ['ama-ba-nt', 'ama-bu-nt', 'amav-erunt'])],
                 w0=60, cw=110, rh=26, size=12.5, label='Tiempos de amo (indicativo activo)')
    f2 = rejilla(['1.ª persona', '2.ª persona', 'Anafórico'], [('N sg', ['ego', 'tu', 'is, ea, id']), ('Ac sg', ['me', 'te', 'eum, eam, id']), ('G sg', ['mei', 'tui', 'eius']),
                                                               ('D sg', ['mihi', 'tibi', 'ei']), ('N pl', ['nos', 'vos', 'ei, eae, ea'])],
                 w0=60, cw=110, rh=26, size=12.5, label='Pronombres personales')
    return [('Más tiempos', f1, 'Imperfecto con -ba-, futuro con -b- (1.ª y 2.ª), perfecto sobre el tema de perfecto.'),
            ('Pronombres', f2, 'Is, ea, id sirve de pronombre de 3.ª persona.')]


T = dict(
    n=7, id='tiempos', titulo='Imperfecto, futuro, perfecto y pronombres', bloque='El texto latino', saberes=['A3', 'A4'],
    objetivo='Reconocer el pretérito imperfecto, el futuro y el pretérito perfecto de indicativo, usar el enunciado para encontrar el tema de perfecto y traducir los pronombres personales.',
    flash=[
        'Imperfecto: tema + -ba- + desinencia (amabam = amaba).',
        'Futuro 1.ª y 2.ª: -bo, -bis, -bit (amabo = amaré); 3.ª y 4.ª: -am, -es, -et (legam = leeré).',
        'Perfecto: tema de perfecto (amav-) + -i, -isti, -it, -imus, -istis, -erunt.',
        'Enunciado: amo, amas, amare, amavi (→ amav-), amatum.',
        'Pronombres: ego, tu, nos, vos; is, ea, id para la 3.ª persona.',
    ],
    cero=[
        'Hasta ahora, solo presente; ahora, pasado y futuro.',
        'Cada tiempo tiene una «marca» fácil de ver.',
        'El perfecto se busca en el enunciado del diccionario.',
    ],
    fondo=[
        ('Imperfecto y futuro', r'''<p>El <b>imperfecto</b> añade <b>-ba-</b>: <i>amabam</i> (amaba), <i>monebas</i> (aconsejabas), <i>legebat</i> (leía). Sum: <i>eram, eras, erat…</i> El <b>futuro</b> de la 1.ª y 2.ª añade <b>-b-</b>: <i>amabo</i> (amaré), <i>monebimus</i> (aconsejaremos); el de la 3.ª y 4.ª usa <b>-a-/-e-</b>: <i>legam, leges, leget</i> (leeré…). Sum: <i>ero, eris, erit…</i></p>'''),
        ('El perfecto', r'''<p>Expresa una acción acabada: «amé» o «he amado». Se forma con el <b>tema de perfecto</b>, que es la cuarta forma del enunciado sin la -i: <i>amavi</i> → <i>amav-</i>; <i>vidi</i> → <i>vid-</i>; <i>scripsi</i> → <i>scrips-</i>. Desinencias: <i>-i, -isti, -it, -imus, -istis, -erunt</i>. Sum: <i>fui, fuisti, fuit…</i> La famosa frase atribuida a César, <i>Veni, vidi, vici</i>, son tres perfectos: «llegué, vi, vencí».</p>'''),
        ('Pronombres personales', r'''<p><i>Ego</i> (yo), <i>tu</i> (tú), <i>nos</i> (nosotros), <i>vos</i> (vosotros) se declinan: <i>me</i> (a mí), <i>mihi</i> (para mí), <i>tecum</i> (contigo). Para la 3.ª persona se usa el anafórico <i>is, ea, id</i>: <i>eum video</i> (lo veo), <i>eius liber</i> (el libro de él, su libro).</p>
<div class="box trap"><b>Cuidado</b> En el perfecto, la -i final es desinencia: no la confundas con un genitivo de la segunda.</div>'''),
    ],
    reel='la4-t7-tiempos', sim=('perfecto', 'Tema de perfecto', 'A partir del enunciado de un verbo, encuentra el tema de perfecto y forma la persona pedida.'),
    ejemplos=[
        dict(t='Reconocer', enun='Analiza: laudabant, monebo, legit, audiverunt.',
             sol='<p><i>laudabant</i>: imperfecto, 3.ª pl. («alababan»). <i>monebo</i>: futuro, 1.ª sg. («aconsejaré»). <i>legit</i>: presente o perfecto, 3.ª sg. («lee» o «leyó»; el contexto decide). <i>audiverunt</i>: perfecto, 3.ª pl. («oyeron»).</p><p class="sol-ok">Busca la marca del tiempo.</p>'),
        dict(t='Enunciado', enun='Con «video, vides, videre, vidi, visum», forma el perfecto de 1.ª plural.',
             sol='<p>Tema <i>vid-</i> + <i>-imus</i> = <i>vidimus</i> («vimos»).</p><p class="sol-ok">vidimus.</p>'),
        dict(t='Pronombres', enun='Traduce: Mater mihi fabulam narrabat; ego eam audiebam.',
             sol='<p>«Mi madre me contaba una historia; yo la escuchaba.» <i>mihi</i>: dativo; <i>eam</i>: acusativo femenino (la historia).</p><p class="sol-ok">Dativo y acusativo.</p>'),
    ],
    test=[
        dict(q='La marca -ba- indica…', o=[
            ('pretérito imperfecto', True, 'Amabam.'),
            ('futuro', False, 'Es -b- con -o, -is, -it.'),
            ('perfecto', False, 'Tema de perfecto.'),
            ('presente', False, 'No.')]),
        dict(q='«Amabimus» significa…', o=[
            ('amaremos', True, 'Futuro 1.ª pl.'),
            ('amábamos', False, 'Sería amabamus.'),
            ('amamos', False, 'Presente.'),
            ('amáramos', False, 'Subjuntivo.')]),
        dict(q='El tema de perfecto se saca de…', o=[
            ('la 4.ª forma del enunciado', True, 'Amavi → amav-.'),
            ('el infinitivo', False, 'Da el tema de presente.'),
            ('el nominativo', False, 'Eso es en sustantivos.'),
            ('el supino', False, 'Sirve para otras formas.')]),
        dict(q='«Mihi» es…', o=[
            ('dativo de ego', True, 'A mí, para mí.'),
            ('acusativo de tu', False, 'Te.'),
            ('nominativo plural', False, 'Nos.'),
            ('genitivo de is', False, 'Eius.')]),
    ],
    trucos=['-ba- = pasado durativo.', 'Futuro: «bo, bis, bit» en 1.ª y 2.ª; «am, es, et» en 3.ª y 4.ª.', 'Perfecto: mira la 4.ª forma del enunciado.'],
    errores=['Confundir legam (futuro) con un acusativo.', 'Formar el perfecto con el tema de presente.', 'Traducir «eius» como reflexivo.'],
    videos=[('0XSmqDrl5bw', 'Pretérito perfecto de indicativo en latín', 'LAURA LAMATA')],
    mas=r'''<p>Cuenta en latín, con verbos en perfecto, lo que hiciste ayer: surrexi (me levanté), ambulavi (paseé), legi (leí)…</p>''',
)
