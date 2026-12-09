from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['Griego', 'Nombre', 'Latín', 'Castellano']
    filas = [('θ', ['θέατρον', 'theta', 'th', 't: teatro']), ('φ', ['φιλοσοφία', 'fi', 'ph', 'f: filosofía']), ('χ', ['χορός', 'ji', 'ch', 'c, qu: coro']),
             ('ψ', ['ψυχή', 'psi', 'ps', 'ps, s: psique']), ('υ', ['μῦθος', 'ípsilon', 'y', 'i: mito']), ('ου', ['Μοῦσα', '—', 'u', 'u: musa']),
             ('αι', ['σφαῖρα', '—', 'ae', 'e: esfera']), ('ῥ', ['ῥυθμός', 'rho', 'rh', 'r: ritmo']), ('῾', ['ἱστορία', 'espíritu áspero', 'h', 'h o nada: historia'])]
    f1 = rejilla(cab, filas, w0=40, cw=102, size=11.5, label='Transcripción del griego')
    rows = [('1. Lee', 'todo el texto y las notas: título, nombres propios', AC), ('2. Verbos', 'localiza los verbos personales y los participios', C2),
            ('3. Separa', 'oraciones por la puntuación y los nexos (καί, δέ, ὅτι)', C3), ('4. Sujeto', 'nominativo que concuerda con el verbo; ojo al artículo', C4),
            ('5. Complementos', 'casos y preposiciones; el artículo marca el caso', C5), ('6. Traduce', 'en castellano natural y revisa', C6)]
    f2 = tabla(rows, x2=140, size=12, label='Método de traducción')
    return [('Del griego al castellano', f1, 'Las palabras griegas llegaron casi siempre a través del latín: por eso φ se escribe ph en latín y f en castellano.'),
            ('Método de traducción', f2, 'El artículo es tu mejor amigo: dice el caso, el género y el número del nombre que acompaña.')]


T = dict(
    n=1, id='alfabeto', titulo='Alfabeto, transcripción y método de traducción', bloque='Lengua', saberes=['A1', 'A4'],
    objetivo='Leer con soltura el alfabeto griego, conocer los signos (espíritus, acentos, iota suscrita), transcribir palabras al latín y al castellano y aplicar un método ordenado de traducción con diccionario.',
    flash=[
        '24 letras; 7 vocales (α, ε, η, ι, ο, υ, ω): η y ω son largas; ε y ο, breves.',
        'Espíritu áspero (῾) = h aspirada: ἱστορία > historia. El suave (᾿) no suena.',
        'Iota suscrita: ᾳ, ῃ, ῳ (casi siempre dativo singular).',
        'Transcripción: θ > th > t; φ > ph > f; χ > ch > c/qu; υ > y > i; αι > ae > e; οι > oe > e; ου > u; γγ > ng.',
        'Para traducir: verbo, sujeto en nominativo, artículo para saber el caso de cada nombre.',
    ],
    cero=[
        'El griego se escribe con otro alfabeto, pero muchas letras se parecen a las nuestras: α a, β b, δ d, κ k, μ m.',
        'Tiene artículo (ὁ, ἡ, τό), como el castellano, y casos, como el latín (pero sin ablativo).',
        'El castellano está lleno de palabras griegas: teléfono, democracia, biología, teatro… y hasta el nombre del Museo del Teatro Romano de Cartagena tiene dos helenismos.',
    ],
    fondo=[
        ('El alfabeto y su pronunciación', r'''<p>El alfabeto griego tiene <b>24 letras</b>: α β γ δ ε ζ η θ ι κ λ μ ν ξ ο π ρ σ/ς τ υ φ χ ψ ω. La sigma tiene dos formas: σ dentro de palabra y ς al final (λόγος). Hay letras dobles: <b>ζ</b> (zd), <b>ξ</b> (ks), <b>ψ</b> (ps). Las aspiradas <b>θ, φ, χ</b> se pronuncian hoy como <i>z</i> española, <i>f</i> y <i>j</i>. La <b>γ</b> ante γ, κ, χ, ξ suena <i>n</i>: ἄγγελος, «ángelos», de donde «ángel». Las vocales pueden ser breves (ε, ο), largas (η, ω) o de cantidad variable (α, ι, υ). Diptongos: αι, ει, οι, υι, αυ, ευ, ου.</p>'''),
        ('Signos ortográficos', r'''<p>Toda palabra que empieza por vocal o por ρ lleva <b>espíritu</b>: el <b>suave</b> (ἀ) no se pronuncia; el <b>áspero</b> (ἁ) es una aspiración que pasa al latín como <i>h</i> (ἥρως > <i>heros</i> > héroe). Hay tres <b>acentos</b>: agudo (ά), grave (ὰ, que sustituye al agudo de la última sílaba ante otra palabra) y circunflejo (ᾶ, sobre vocal larga o diptongo). La <b>iota suscrita</b> (ᾳ, ῃ, ῳ) es una ι que ya no se pronunciaba y se escribe debajo: aparece sobre todo en el dativo singular (τῷ λόγῳ). Puntuación: el punto alto (·) equivale a nuestros dos puntos o punto y coma, y el signo «;» es la <b>interrogación</b>.</p>'''),
        ('La transcripción', r'''<p>Los helenismos entraron en castellano casi siempre a través del <b>latín</b>, que los adaptó con reglas fijas: κ > c (κύκλος > ciclo); θ > th > t (θεός, «teo-»); φ > ph > f (φωνή > fonía); χ > ch > c o qu (χρόνος > crono; χημεία > química); υ > y > i (κύκλος); αι > ae > e (Αἰσχύλος > Esquilo); οι > oe > e (φοῖνιξ > fénix); ει > i (εἰκών > icono); ου > u (Μοῦσα > musa); espíritu áspero > h (ὕδωρ > hidro-), aunque a veces se pierde. La terminación -ος pasa a -us en latín y a -o en castellano (Ὅμηρος > Homerus > Homero).</p>'''),
        ('Cómo traducir con diccionario', r'''<p>El diccionario enuncia los <b>sustantivos</b> con el nominativo, el genitivo y el artículo (λόγος, -ου, ὁ: 2.ª declinación, masculino) y los <b>verbos</b> en 1.ª persona del presente de indicativo (λύω). Para buscar una forma conjugada hay que quitar el aumento (ἔλυσε > λυ-) y las desinencias. Método: 1) lee el texto y las notas; 2) localiza los verbos personales (y los participios e infinitivos); 3) separa las oraciones por la puntuación y los nexos; 4) busca el sujeto (nominativo que concuerda con el verbo); 5) identifica los complementos ayudándote del <b>artículo</b>, que lleva marcado el caso; 6) traduce y revisa que el castellano suene natural.</p>
<div class="box trap"><b>Cuidado</b> Las partículas μέν… δέ no se traducen siempre: indican contraste («por un lado… por otro», o simplemente una coma).</div>'''),
    ],
    reel='g-t1-alfabeto', sim=('alfabeto', 'Transcribe del griego', 'Elige una palabra griega y descubre, letra a letra, cómo pasó al latín y al castellano.'),
    ejemplos=[
        dict(t='Transcripción', enun=r'''<p>Transcribe y explica: φιλοσοφία, ψυχή, Αἰσχύλος.</p>''',
             sol=r'''<p><b>φιλοσοφία</b> > lat. <i>philosophia</i> > filosofía (φ > ph > f). <b>ψυχή</b> > <i>psyche</i> > psique (ψ > ps; υ > y > i; χ > ch > qu). <b>Αἰσχύλος</b> > <i>Aeschylus</i> > Esquilo (αι > ae > e; χ > ch > qu; υ > y > i; -ος > -us > -o).</p>'''),
        dict(t='Leer signos', enun=r'''<p>¿Qué indican los signos de ὁ, τῷ y τί;?</p>''',
             sol=r'''<p><b>ὁ</b>: espíritu áspero, se aspira («ho»); es el artículo masculino. <b>τῷ</b>: circunflejo e iota suscrita: dativo singular del artículo. <b>τί;</b>: acento agudo (interrogativo «¿qué?») y signo de interrogación griego (;).</p>'''),
        dict(t='Primera frase', enun=r'''<p>Traduce: ὁ ποιητὴς τοὺς θεοὺς ᾄδει.</p>''',
             sol=r'''<p>Verbo: ᾄδει, 3.ª persona del singular del presente de ᾄδω, «cantar». Sujeto: ὁ ποιητής (nominativo, el artículo ὁ lo indica). CD: τοὺς θεούς (acusativo plural, lo marca τούς). «El poeta canta a los dioses».</p>'''),
    ],
    test=[
        dict(q='¿Qué letra se transcribe ph en latín?', o=[
            ('φ', True, 'φιλοσοφία > philosophia.'),
            ('ψ', False, 'ps.'),
            ('θ', False, 'th.'),
            ('χ', False, 'ch.')]),
        dict(q='El espíritu áspero equivale a…', o=[
            ('Una h aspirada', True, 'ἱστορία > historia.'),
            ('Un acento', False, 'No.'),
            ('Una vocal larga', False, 'No.'),
            ('Una sigma final', False, 'No.')]),
        dict(q='El signo «;» en un texto griego es…', o=[
            ('Una interrogación', True, '¿?'),
            ('Un punto y coma', False, 'El punto alto (·) hace esa función.'),
            ('Un final de párrafo', False, 'No.'),
            ('Una exclamación', False, 'No.')]),
        dict(q='αι pasa al castellano como…', o=[
            ('e', True, 'Αἰσχύλος > Esquilo.'),
            ('ai', False, 'Solo en préstamos modernos.'),
            ('i', False, 'Es ει.'),
            ('a', False, 'No.')]),
    ],
    trucos=['La iota suscrita casi siempre señala un dativo singular.', 'Busca primero el artículo: te da caso, género y número de su nombre.', 'Si una palabra empieza por ἐ- y es verbo, puede ser el aumento: quítalo para buscarla.'],
    errores=['Confundir η (eta) con n y ν (ny) con v.', 'Leer ρ como p y ω como w.', 'Olvidar que ; es interrogación.'],
    videos=[('G2YB70Ygvg0', 'Griego antiguo desde cero: alfabeto, dialectos, espíritus', 'Paco Álvarez philologus')],
    mas=r'''<p>Practica la lectura con los textos bilingües de Esopo y Homero del <a href="https://www.perseus.tufts.edu/hopper/" rel="noopener" target="_blank">Perseus Digital Library</a>, que permite pulsar cada palabra para ver su análisis.</p>''',
)
