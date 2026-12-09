from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1888, 'Darío: Azul…', AC, 0), (1898, 'Pérdida de Cuba', C4, 1), (1902, 'Valle: Sonatas', AC, 2), (1911, 'Baroja: El árbol', C2, 0),
              (1912, 'Machado: Campos de Castilla', C2, 3), (1914, 'Unamuno: Niebla', C2, 1), (1920, 'Valle: Luces de bohemia', C5, 2)],
             1885, 1925, label='Modernismo y Generación del 98')
    rows = [('Modernismo', 'belleza, exotismo, musicalidad, renovación métrica', AC), ('98', 'España, paisaje castellano, angustia existencial', C2),
            ('Vanguardias', 'ruptura: ultraísmo, creacionismo, surrealismo', C5), ('Greguería', 'Ramón Gómez de la Serna: humor + metáfora', C6)]
    f2 = tabla(rows, x2=125, size=12.5, label='Corrientes de principios del siglo XX')
    return [('Cronología', f1, 'Modernismo y 98 conviven y comparten la insatisfacción con la sociedad de su tiempo.'),
            ('Corrientes', f2, 'Belleza y evasión, reflexión sobre España y ruptura vanguardista.')]


T = dict(
    n=10, id='modernismo-98', titulo='Modernismo, Generación del 98 y vanguardias', bloque='Educación literaria', saberes=['C3', 'C1'],
    objetivo='Reconocer los rasgos del Modernismo, la Generación del 98 y las vanguardias, conocer a sus autores principales e interpretar fragmentos de Rubén Darío, Machado, Unamuno, Baroja y Valle-Inclán.',
    flash=[
        'Modernismo: Rubén Darío; belleza, exotismo, musicalidad, sinestesias, alejandrinos.',
        'Generación del 98: Unamuno, Machado, Baroja, Azorín, Valle-Inclán; el «problema de España».',
        'Machado: Soledades (intimismo) y Campos de Castilla (paisaje y España).',
        'Valle-Inclán: de las Sonatas al esperpento (Luces de bohemia).',
        'Vanguardias: ultraísmo, creacionismo, surrealismo; greguerías de Ramón.',
    ],
    cero=[
        'Hacia 1900 los escritores buscan renovar una literatura que sienten gastada.',
        'Unos se refugian en la belleza (Modernismo); otros reflexionan sobre España (98).',
        'Las vanguardias rompen con todo y experimentan.',
    ],
    fondo=[
        ('Modernismo', r'''<p>Nace en Hispanoamérica con el nicaragüense <b>Rubén Darío</b> (<i>Azul…</i>, 1888; <i>Prosas profanas</i>; <i>Cantos de vida y esperanza</i>). Busca la belleza, lo exótico (Grecia, Versalles, Oriente), la musicalidad y la renovación métrica (alejandrino, dodecasílabo). Símbolos: el cisne, la princesa, el jardín. Detrás de esa belleza hay también melancolía y angustia.</p>'''),
        ('La Generación del 98', r'''<p>La pérdida de Cuba, Puerto Rico y Filipinas en 1898 provoca una crisis. Un grupo de escritores reflexiona sobre la identidad de España, su historia y su paisaje, con un estilo sobrio. <b>Unamuno</b> (<i>Niebla</i>, <i>San Manuel Bueno, mártir</i>) trata la fe y la existencia. <b>Antonio Machado</b> pasa del intimismo de <i>Soledades</i> al paisaje de Soria en <i>Campos de Castilla</i>. <b>Baroja</b> (<i>El árbol de la ciencia</i>) muestra el pesimismo de una generación. <b>Azorín</b> describe pueblos y el paso del tiempo. <b>Valle-Inclán</b> evoluciona del Modernismo al <b>esperpento</b>, que deforma la realidad para mostrar el absurdo de la España de su tiempo (<i>Luces de bohemia</i>).</p>'''),
        ('Novecentismo y vanguardias', r'''<p>Hacia 1914, los novecentistas (Ortega y Gasset, Juan Ramón Jiménez) buscan un arte intelectual y depurado. Las <b>vanguardias</b> (futurismo, cubismo, dadaísmo, surrealismo; en España, ultraísmo y creacionismo) rompen con la tradición: caligramas, imágenes sorprendentes, escritura automática. Ramón Gómez de la Serna inventa la <b>greguería</b>: metáfora + humor.</p>
<div class="box trap"><b>Cuidado</b> Valle-Inclán empieza como modernista y termina creando el esperpento: no lo encasilles en una sola etiqueta.</div>'''),
    ],
    reel='l4-t10-modernismo', sim=('noventayocho', 'Modernista o del 98', 'Clasifica rasgos y explora las fichas de autores y obras de principios del siglo XX.'),
    ejemplos=[
        dict(t='Rasgos', enun='Un poema habla de una princesa triste en un jardín con cisnes y usa palabras como «azur» y «marfil». ¿Qué movimiento?',
             sol='<p>Exotismo, belleza sensorial, léxico refinado.</p><p class="sol-ok">Modernismo.</p>'),
        dict(t='Temas del 98', enun='¿Por qué el paisaje de Castilla es tan importante para Machado y Azorín?',
             sol='<p>Lo ven como símbolo de la historia y del carácter de España; lo describen con sobriedad y emoción.</p><p class="sol-ok">El paisaje como reflejo de España y de su pasado.</p>'),
        dict(t='Esperpento', enun='¿Qué es el esperpento?',
             sol='<p>Una estética de Valle-Inclán que deforma la realidad, como un espejo cóncavo, para mostrar lo grotesco y trágico de la sociedad.</p><p class="sol-ok">Deformación grotesca con intención crítica.</p>'),
    ],
    test=[
        dict(q='El iniciador del Modernismo es…', o=[
            ('Rubén Darío', True, 'Azul… (1888).'),
            ('Antonio Machado', False, 'Pasó por el Modernismo, pero no lo inició.'),
            ('Unamuno', False, 'Es del 98.'),
            ('Bécquer', False, 'Es posromántico.')]),
        dict(q='El desencadenante de la reflexión del 98 fue…', o=[
            ('la pérdida de las últimas colonias', True, 'Cuba, Puerto Rico y Filipinas.'),
            ('la Guerra Civil', False, 'Es de 1936.'),
            ('la Revolución francesa', False, 'No.'),
            ('la llegada de la democracia', False, 'No.')]),
        dict(q='Campos de Castilla es de…', o=[
            ('Antonio Machado', True, '1912.'),
            ('Azorín', False, 'Escribió Castilla, en prosa.'),
            ('Baroja', False, 'Era novelista.'),
            ('Rubén Darío', False, 'No.')]),
        dict(q='La greguería es…', o=[
            ('humor + metáfora', True, 'Invento de Ramón Gómez de la Serna.'),
            ('un poema de catorce versos', False, 'Eso es el soneto.'),
            ('un drama esperpéntico', False, 'No.'),
            ('una novela breve', False, 'No.')]),
    ],
    trucos=['Modernismo = forma y belleza; 98 = contenido y España.', 'Asocia cada autor del 98 con un tema: Unamuno-fe, Machado-tiempo y paisaje, Baroja-pesimismo.', 'Inventa tus greguerías para entender la técnica.'],
    errores=['Pensar que Modernismo y 98 están enfrentados sin más.', 'Confundir «Castilla» (Azorín) y «Campos de Castilla» (Machado).', 'Olvidar que Darío es nicaragüense.'],
    videos=[('xhAvwm2tE7o', 'Modernismo y Generación del 98 (4.º ESO)', 'Toñi Periáñez')],
    mas=r'''<p>Machado murió en Collioure en 1939 y Unamuno en Salamanca en 1936. Busca qué ocurrió en sus últimos meses: te ayudará a entender cómo la historia atravesó a esta generación.</p>''',
)
