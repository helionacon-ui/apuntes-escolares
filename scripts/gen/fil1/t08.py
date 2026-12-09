from svgs import *
from ._fig import tabla


def figs():
    rows = [('Ética de la virtud (Aristóteles)', 'buscar la felicidad (eudaimonía) con virtudes: término medio', AC), ('Hedonismo (Epicuro)', 'placer sereno y ausencia de dolor', C2),
            ('Utilitarismo (Bentham, Mill)', 'la mayor felicidad para el mayor número', C3), ('Deontología (Kant)', 'actuar por deber: imperativo categórico', C4), ('Ética del discurso (Habermas)', 'normas que todos aceptarían en un diálogo libre', C6)]
    f1 = tabla(rows, x2=220, size=12.5, label='Grandes teorías éticas')
    rows = [('Moral', 'normas y costumbres de un grupo', AC), ('Ética', 'reflexión filosófica sobre la moral', C2), ('Heteronomía', 'la norma viene de fuera', C3), ('Autonomía', 'me doy la norma a mí mismo con la razón', C4),
            ('Relativismo', 'lo bueno depende de cada cultura', C5), ('Universalismo', 'hay valores válidos para todos', C6)]
    f2 = tabla(rows, x2=120, size=12.5, label='Conceptos básicos')
    return [('Teorías', f1, 'Consecuencias (utilitarismo), deber (Kant) o carácter (virtud).'),
            ('Conceptos', f2, 'Kohlberg: desarrollo moral de la heteronomía a la autonomía.')]


T = dict(
    n=8, id='etica', titulo='Ética: el problema moral y sus teorías', bloque='Acción y creación', saberes=['C1'],
    objetivo='Distinguir ética y moral, comparar las teorías éticas de la virtud, el utilitarismo y la deontología kantiana, y aplicarlas a dilemas morales.',
    flash=[
        'Moral: normas vividas; ética: reflexión sobre ellas.',
        'Aristóteles: la virtud es el término medio entre dos vicios.',
        'Utilitarismo: lo correcto maximiza la felicidad total.',
        'Kant: obra solo según la máxima que puedas querer como ley universal; trata a las personas como fines.',
        'Relativismo frente a universalismo moral.',
    ],
    cero=[
        'Cada día tomamos decisiones morales: decir la verdad, ayudar, compartir.',
        'La ética pregunta por qué algo está bien o mal.',
        'Hay teorías que miran las consecuencias y otras que miran el deber.',
    ],
    fondo=[
        ('Ética y moral', r'''<p>La <b>moral</b> es el conjunto de normas que regulan la conducta en un grupo; la <b>ética</b> reflexiona sobre ellas y busca justificarlas. Una persona es <b>autónoma</b> cuando sigue normas que comprende y acepta racionalmente, y <b>heterónoma</b> cuando obedece por miedo o premio. El debate entre <b>relativismo</b> (cada cultura tiene su moral) y <b>universalismo</b> (hay mínimos para todos, como los derechos humanos) es central hoy.</p>'''),
        ('Ética de la virtud', r'''<p>Para <b>Aristóteles</b>, todos buscamos la felicidad (<i>eudaimonía</i>), que consiste en vivir de acuerdo con la razón. Las <b>virtudes</b> son hábitos que se adquieren practicando, y consisten en un <b>término medio</b>: la valentía está entre la cobardía y la temeridad. La prudencia ayuda a encontrar ese medio en cada situación.</p>'''),
        ('Utilitarismo', r'''<p><b>Bentham</b> y <b>Mill</b> sostienen que una acción es correcta si produce la mayor felicidad para el mayor número de personas. Es una ética de las <b>consecuencias</b>. Mill distingue placeres superiores (intelectuales) e inferiores. Críticas: podría justificar sacrificar a un inocente si beneficia a muchos.</p>'''),
        ('Deontología kantiana', r'''<p>Para <b>Kant</b>, una acción es moral si se hace por <b>deber</b>, no por interés. El <b>imperativo categórico</b> manda sin condiciones: «obra solo según aquella máxima que puedas querer que se convierta en ley universal» y «trata a la humanidad, en ti y en los demás, siempre como un fin y nunca solo como un medio». Mentir es incorrecto porque si todos mintieran nadie confiaría en nadie.</p>
<div class="box trap"><b>Cuidado</b> El utilitarismo no es egoísmo: cuenta la felicidad de todos por igual, no la propia.</div>'''),
    ],
    reel='fi1-t8-etica', sim=('tranvia', 'El dilema del tranvía', 'Elige qué hacer en cada versión del dilema y verás qué respondería cada teoría ética y por qué.'),
    ejemplos=[
        dict(t='Término medio', enun='¿Cuál es el término medio entre la tacañería y el derroche? ¿Y entre la timidez y la desvergüenza?',
             sol=r'''<p class="sol-ok">La generosidad; la modestia o vergüenza adecuada.</p>'''),
        dict(t='Aplicar Kant', enun='¿Es lícito prometer devolver un dinero sabiendo que no lo harás, si lo necesitas mucho?',
             sol=r'''<p>Universalizada, la máxima «prometer en falso cuando me convenga» destruiría la institución de la promesa. Además, usa al otro solo como medio.</p><p class="sol-ok">No: viola ambas formulaciones del imperativo categórico.</p>'''),
        dict(t='Aplicar el utilitarismo', enun='Un hospital puede gastar un presupuesto en un tratamiento carísimo para un paciente o en vacunas para mil niños. ¿Qué diría un utilitarista?',
             sol=r'''<p>Elegiría lo que produzca más bienestar total: probablemente las vacunas. La objeción es que el paciente individual también tiene derechos.</p><p class="sol-ok">Maximizar el bien total; tensión con los derechos individuales.</p>'''),
    ],
    test=[
        dict(q='La ética que se fija en las consecuencias es…', o=[('el utilitarismo', True, 'Mayor felicidad.'), ('la kantiana', False, 'Deber.'), ('la de la virtud', False, 'Carácter.'), ('el relativismo', False, 'No.')]),
        dict(q='Para Aristóteles, la valentía es…', o=[('el término medio entre cobardía y temeridad', True, 'Virtud.'), ('un extremo', False, 'No.'), ('innata', False, 'Se adquiere.'), ('un placer', False, 'No.')]),
        dict(q='«Trata a la humanidad siempre como un fin» es de…', o=[('Kant', True, 'Imperativo categórico.'), ('Mill', False, 'No.'), ('Epicuro', False, 'No.'), ('Aristóteles', False, 'No.')]),
        dict(q='Una persona heterónoma actúa…', o=[('por normas impuestas desde fuera', True, 'Premio o castigo.'), ('por convicción racional propia', False, 'Autónoma.'), ('sin normas', False, 'No.'), ('por deber kantiano', False, 'Autónoma.')]),
    ],
    trucos=['Tres preguntas: ¿qué consecuencias?, ¿qué deber?, ¿qué haría una persona virtuosa?', 'Usa ejemplos cotidianos.', 'Expón también una crítica a cada teoría.'],
    errores=['Confundir utilitarismo con egoísmo.', 'Pensar que Kant permite mentir para salvar a alguien sin discusión.', 'Confundir ética y moral.'],
    videos=[('KN-dMt8nUc8','El dilema del tranvía','La Travesía')],
    mas=r'''<p>Busca el experimento «Moral Machine» del MIT, que plantea dilemas a coches autónomos. ¿Qué teoría ética usas tú al responder?</p>''',
)
