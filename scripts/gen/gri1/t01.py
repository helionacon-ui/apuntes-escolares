from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['Mayús.', 'Minús.', 'Nombre', 'Suena']
    filas = [('1', ['Α', 'α', 'alfa', 'a']), ('2', ['Β', 'β', 'beta', 'b']), ('3', ['Γ', 'γ', 'gamma', 'g (ga, gue)']), ('4', ['Δ', 'δ', 'delta', 'd']),
             ('5', ['Ε', 'ε', 'épsilon', 'e breve']), ('6', ['Ζ', 'ζ', 'dseta', 'ds']), ('7', ['Η', 'η', 'eta', 'e larga']), ('8', ['Θ', 'θ', 'theta', 'th (z)']),
             ('9', ['Ι', 'ι', 'iota', 'i']), ('10', ['Κ', 'κ', 'kappa', 'k']), ('11', ['Λ', 'λ', 'lambda', 'l']), ('12', ['Μ', 'μ', 'my', 'm'])]
    filas2 = [('13', ['Ν', 'ν', 'ny', 'n']), ('14', ['Ξ', 'ξ', 'xi', 'ks']), ('15', ['Ο', 'ο', 'ómicron', 'o breve']), ('16', ['Π', 'π', 'pi', 'p']),
              ('17', ['Ρ', 'ρ', 'rho', 'r']), ('18', ['Σ', 'σ, ς', 'sigma', 's']), ('19', ['Τ', 'τ', 'tau', 't']), ('20', ['Υ', 'υ', 'ípsilon', 'ü francesa']),
              ('21', ['Φ', 'φ', 'fi', 'f']), ('22', ['Χ', 'χ', 'ji', 'j']), ('23', ['Ψ', 'ψ', 'psi', 'ps']), ('24', ['Ω', 'ω', 'omega', 'o larga'])]
    f1 = rejilla(cab, filas + filas2, w0=34, cw=92, rh=19, size=11.5, label='El alfabeto griego')
    rows = [('Espíritu áspero ῾', 'sobre vocal inicial: se aspira como h (ἡμέρα, hemera)', AC), ('Espíritu suave ᾿', 'sobre vocal inicial: no suena (ἀγορά)', C2),
            ('Acentos', 'agudo ´, grave `, circunflejo ῀: marcan la sílaba tónica', C3), ('Iota suscrita', 'ᾳ, ῃ, ῳ: una iota pequeña debajo; no se pronuncia', C4),
            ('Punto alto ·', 'equivale a nuestro punto y coma o dos puntos', C5), ('Punto y coma ;', '¡es la interrogación! (τίς; = ¿quién?)', C6)]
    f2 = tabla(rows, x2=150, size=12, label='Signos ortográficos')
    return [('El alfabeto griego', f1, 'Veinticuatro letras. La sigma tiene dos minúsculas: σ dentro de palabra y ς al final.'),
            ('Signos ortográficos', f2, 'Los espíritus y los acentos los añadieron los gramáticos de Alejandría para ayudar a leer.')]


T = dict(
    n=1, id='alfabeto', titulo='El alfabeto griego y la escritura', bloque='Lengua', saberes=['A1'],
    objetivo='Leer y escribir con soltura el alfabeto griego, pronunciar las palabras según la pronunciación escolar, reconocer espíritus, acentos y signos de puntuación y conocer el origen de la escritura alfabética.',
    flash=[
        '24 letras: 7 vocales (α, ε, η, ι, ο, υ, ω) y 17 consonantes.',
        'ε y ο son breves; η y ω, largas; α, ι, υ pueden ser breves o largas.',
        'Espíritu áspero ( ῾ ) = h; espíritu suave ( ᾿ ) = nada. Toda vocal inicial lleva uno.',
        'γ ante γ, κ, ξ, χ suena n: ἄγγελος = ánguelos.',
        'El punto y coma griego ( ; ) es el signo de interrogación.',
    ],
    cero=[
        'El griego usa otro alfabeto, pero muchas letras se parecen a las nuestras.',
        'Muchas letras las conoces de las matemáticas y la física: π, Σ, Δ, λ, Ω.',
        'Leer bien es el primer paso: luego todo va más rápido.',
    ],
    fondo=[
        ('De los fenicios a los griegos', r'''<p>Los griegos tomaron la escritura de los <b>fenicios</b> hacia el siglo VIII a. C. El alfabeto fenicio solo tenía consonantes; los griegos aprovecharon algunos signos que no necesitaban para escribir <b>vocales</b>, y así crearon el primer alfabeto completo. Hubo variantes locales hasta que en Atenas se adoptó oficialmente el alfabeto <b>jonio</b> en el 403 a. C.; es el que usamos hoy para estudiar griego clásico. Antes, en época micénica (siglos XV-XII a. C.), se había escrito griego con otro sistema, la escritura silábica <b>lineal B</b>, que descifró Michael Ventris en 1952. Del alfabeto griego salieron el etrusco y el latino (el nuestro) y también el cirílico.</p>'''),
        ('Vocales, diptongos y consonantes', r'''<p>Hay siete vocales: <b>ε, ο</b> siempre breves; <b>η, ω</b> siempre largas; <b>α, ι, υ</b> pueden ser breves o largas. La <b>υ</b> sonaba como la ü francesa; en las palabras que pasaron al latín se escribe <i>y</i>. Los diptongos más frecuentes son αι, ει, οι, υι, αυ, ευ, ου (que se pronuncia <b>u</b>). Entre las consonantes, hay tres <b>dobles</b>: ζ (ds), ξ (ks) y ψ (ps). Las <b>aspiradas</b> θ, φ, χ se pronuncian en la escuela como z, f y j. La <b>γ</b> suena siempre suave (γε = gue) y ante otra gutural se pronuncia como n: ἄγκυρα = ánkira.</p>
<div class="box trap"><b>Cuidado</b> η no es una n, ν no es una v, ρ no es una p y χ no es una x. Son los «falsos amigos» del alfabeto.</div>'''),
        ('Espíritus, acentos y puntuación', r'''<p>Toda palabra que empieza por vocal o diptongo lleva un <b>espíritu</b>: el <b>áspero</b> ( ῾ ) indica una aspiración, como una h (ὁ = ho, «el»); el <b>suave</b> ( ᾿ ) indica que no hay aspiración. La ρ inicial lleva siempre áspero (ῥ). Si la palabra empieza por mayúscula, el espíritu se escribe delante: Ὅμηρος (Homero). En diptongos, va sobre la segunda vocal: εὖ, αὐτός. Hay tres <b>acentos</b>: agudo, grave (un agudo en final de palabra cuando sigue otra) y circunflejo (solo sobre vocal larga o diptongo). La <b>iota suscrita</b> (ᾳ, ῃ, ῳ) es una iota que ya no se pronunciaba y se escribe debajo. En la puntuación, la coma y el punto son como los nuestros, el <b>punto alto</b> ( · ) equivale a punto y coma, y el <b>punto y coma</b> ( ; ) es la interrogación.</p>'''),
        ('Cómo leer en voz alta', r'''<p>En clase se usa la <b>pronunciación erasmiana</b>, una convención: cada letra suena siempre igual, se respeta el acento escrito y se marca la h del espíritu áspero. El griego moderno pronuncia de otra manera (η, ι, υ suenan i; β suena v), porque la lengua ha seguido evolucionando durante tres mil años. Para leer bien, separa por sílabas, busca el acento y lee despacio las consonantes dobles: ψυχή = psi-jé; ξένος = ksé-nos; ζῷον = dsó-on.</p>'''),
    ],
    reel='gri1-t1-alfabeto', sim=('letras', 'Lee el alfabeto', 'Te muestro una letra o una palabra griega: elige su nombre, su sonido o su transcripción. Empieza fácil y sube de nivel.'),
    ejemplos=[
        dict(t='Leer en voz alta', enun=r'''<p>Lee y transcribe: <b>φιλοσοφία, ψυχή, θέατρον, ἡμέρα</b>.</p>''',
             sol=r'''<p><b>philosophía</b> (fi-lo-so-fí-a), <b>psyché</b> (psi-jé), <b>théatron</b> (zé-a-tron), <b>hēméra</b> (he-mé-ra: el espíritu áspero es la h). Fíjate: θ, φ, χ se transcriben th, ph, ch.</p>'''),
        dict(t='Escribir en griego', enun=r'''<p>Escribe en griego: <i>ánthropos</i> (ser humano), <i>lógos</i> (palabra), <i>kósmos</i> (orden, mundo).</p>''',
             sol=r'''<p><b>ἄνθρωπος</b> (alfa con espíritu suave y acento agudo; θ para th; ω porque la o es larga), <b>λόγος</b>, <b>κόσμος</b>. La sigma final se escribe ς.</p>'''),
        dict(t='Puntuación', enun=r'''<p>¿Qué tipo de frase es <i>τίς ἦλθεν;</i>?</p>''',
             sol=r'''<p>Una <b>pregunta</b>: el signo ; equivale a nuestro «?». Se traduce «¿Quién vino?». τίς con acento es interrogativo.</p>'''),
    ],
    test=[
        dict(q='¿Cuántas letras tiene el alfabeto griego clásico?', o=[
            ('24', True, 'Siete vocales y diecisiete consonantes.'),
            ('27', False, 'Es el número del abecedario español.'),
            ('22', False, 'Es el fenicio.'),
            ('26', False, 'Es el inglés.')]),
        dict(q='El espíritu áspero indica…', o=[
            ('Una aspiración, como una h', True, 'ὁ = ho.'),
            ('Que la vocal es larga', False, 'No.'),
            ('El acento', False, 'No.'),
            ('Una pregunta', False, 'No.')]),
        dict(q='La letra η se pronuncia…', o=[
            ('e larga', True, 'Es la eta.'),
            ('n', False, 'Falso amigo: la n es ν.'),
            ('i', False, 'En griego moderno sí; en el escolar, no.'),
            ('h', False, 'No.')]),
        dict(q='En griego, ; es…', o=[
            ('El signo de interrogación', True, 'τίς; = ¿quién?'),
            ('Punto y coma', False, 'Eso es el punto alto.'),
            ('Exclamación', False, 'No.'),
            ('Coma', False, 'No.')]),
        dict(q='La sigma al final de palabra se escribe…', o=[
            ('ς', True, 'λόγος.'),
            ('σ', False, 'Esa va dentro de la palabra.'),
            ('Σ', False, 'Es la mayúscula.'),
            ('ζ', False, 'Es la dseta.')]),
    ],
    trucos=['Aprende el alfabeto en grupos de cuatro y cántalo: alfa, beta, gamma, delta…', 'Escribe palabras que ya conoces (π, Σ, Ω, Δ en ciencias) para practicar.', 'Antes de leer una palabra, busca el espíritu y el acento.'],
    errores=['Leer η como n y ν como v.', 'Olvidar el espíritu en las palabras que empiezan por vocal.', 'Confundir ; con punto y coma.'],
    videos=[('G2YB70Ygvg0', 'Griego antiguo desde cero: alfabeto, dialectos, espíritus', 'Paco Álvarez philologus'), ('OG8Z7-tRfYM', 'El alfabeto griego II: las vocales', 'Clásicamente actual')],
    mas=r'''<p>Busca en tu libro de matemáticas o física todas las letras griegas que aparecen y escribe su nombre. Después intenta escribir tu nombre con letras griegas: ¿qué sonidos no tienen una letra exacta?</p>''',
)
