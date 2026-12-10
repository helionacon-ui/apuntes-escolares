from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['Pregunta', 'Criterio'],
                 [('Aristóteles', ['¿qué me hace feliz?', 'virtud, término medio']), ('Epicuro', ['¿qué da placer?', 'placeres moderados']),
                  ('Kant', ['¿es mi deber?', 'tratar a todos con dignidad']), ('Utilitarismo', ['¿qué consecuencias?', 'mayor bien para más']),
                  ('Ética del cuidado', ['¿quién lo necesita?', 'atender a los vulnerables'])],
                 w0=120, cw=150, rh=30, size=12, label='Teorías éticas en una tabla')
    rows = [('Norma moral', 'la impone la propia conciencia', AC), ('Norma jurídica', 'la impone el Estado con sanciones', C2), ('Norma social', 'cortesía, costumbres; la sanción es el rechazo', C3),
            ('Heteronomía', 'obedecer por miedo o premio', C4), ('Autonomía', 'actuar por convicción propia', C6), ('Valor', 'lo que consideramos digno de aprecio', C5)]
    f2 = tabla(rows, x2=130, size=12.5, label='Normas y autonomía')
    return [('Cinco maneras de pensar el bien', f1, 'Cada teoría pone el foco en algo distinto: felicidad, placer, deber, consecuencias o cuidado.'),
            ('Tipos de normas', f2, 'Crecer moralmente es pasar de la heteronomía a la autonomía.')]


T = dict(
    n=3, id='juicio-moral', titulo='Normas, valores y teorías éticas', bloque='Autoconocimiento y autonomía moral', saberes=['A3'],
    objetivo='Distinguir normas morales, jurídicas y sociales, explicar el paso de la heteronomía a la autonomía moral y aplicar las principales teorías éticas a casos concretos.',
    flash=[
        'Valores: justicia, libertad, solidaridad, honestidad, respeto…',
        'Normas morales, jurídicas y sociales.',
        'Heteronomía (me lo mandan) → autonomía (lo decido yo con razones).',
        'Aristóteles: virtud y felicidad; Kant: deber y dignidad; utilitarismo: consecuencias.',
        'Ética del cuidado: atender a quien es vulnerable.',
    ],
    cero=[
        'Hay normas que cumples por miedo al castigo y otras porque crees en ellas.',
        'Los valores guían nuestras decisiones.',
        'Los filósofos han propuesto distintas brújulas morales.',
    ],
    fondo=[
        ('Valores y normas', r'''<p>Los <b>valores</b> son cualidades que apreciamos (justicia, amistad, salud). Las <b>normas</b> concretan qué hacer. Las <b>normas morales</b> nos obligan desde la conciencia; las <b>jurídicas</b> las dicta el Estado y su incumplimiento tiene sanción; las <b>sociales</b> (saludar, guardar turno) se sancionan con el rechazo del grupo.</p>'''),
        ('Heteronomía y autonomía', r'''<p>Un niño pequeño cumple las normas por miedo al castigo o para recibir un premio (<b>heteronomía</b>). Al madurar, aprendemos a actuar por convicción, porque entendemos las razones (<b>autonomía</b>). El psicólogo Lawrence Kohlberg describió este desarrollo moral por etapas.</p>'''),
        ('Teorías éticas', r'''<p><b>Aristóteles</b>: el fin de la vida es la felicidad, que se alcanza con la <b>virtud</b>, el término medio entre dos extremos (valentía entre cobardía y temeridad). <b>Epicuro</b>: buscar placeres sencillos y evitar el dolor. <b>Kant</b>: actuar por <b>deber</b> y tratar siempre a las personas como fines. El <b>utilitarismo</b> (Bentham, Mill): la acción buena es la que produce más bienestar para más personas. La <b>ética del cuidado</b> (Carol Gilligan) subraya la atención a quien nos necesita.</p>
<div class="box trap"><b>Cuidado</b> Utilitarismo no significa «lo que me es útil a mí», sino el bienestar del mayor número.</div>'''),
    ],
    reel='val3-t3-teorias', sim=('teorias', '¿Qué teoría habla?', 'Lee cada razonamiento y decide qué teoría ética lo inspira.'),
    ejemplos=[
        dict(t='Normas', enun='Clasifica: no copiar en un examen, no saltarse un semáforo, ceder el asiento a una persona mayor.',
             sol='<p>¿Quién sanciona?</p><p class="sol-ok">No copiar: moral (y norma del centro). Semáforo: jurídica. Ceder el asiento: social y moral.</p>'),
        dict(t='Término medio', enun='Según Aristóteles, ¿cuál es el término medio entre la tacañería y el derroche?',
             sol='<p>Busca la virtud entre dos vicios.</p><p class="sol-ok">La generosidad.</p>'),
        dict(t='Aplicar', enun='¿Qué diría un utilitarista y qué diría Kant sobre mentir para no herir a un amigo?',
             sol='<p>Consecuencias frente a deber.</p><p class="sol-ok">El utilitarista miraría si la mentira produce más bienestar; Kant diría que mentir no se puede universalizar y que es contrario al deber.</p>'),
    ],
    test=[
        dict(q='Actuar por miedo al castigo es…', o=[
            ('heteronomía', True, 'La norma viene de fuera.'),
            ('autonomía', False, 'Es al revés.'),
            ('utilitarismo', False, 'No.'),
            ('virtud', False, 'No.')]),
        dict(q='Para Aristóteles, la virtud es…', o=[
            ('el término medio entre dos extremos', True, 'Como la valentía.'),
            ('obedecer la ley', False, 'No.'),
            ('el máximo placer', False, 'No.'),
            ('el deber', False, 'Eso es Kant.')]),
        dict(q='El utilitarismo valora una acción por…', o=[
            ('sus consecuencias para el bienestar general', True, 'Mayor bien para el mayor número.'),
            ('la intención', False, 'Eso se acerca a Kant.'),
            ('la tradición', False, 'No.'),
            ('lo que me conviene a mí', False, 'No.')]),
        dict(q='Una norma jurídica se caracteriza por…', o=[
            ('tener una sanción del Estado', True, 'Multas, penas…'),
            ('nacer de la conciencia', False, 'Eso es la moral.'),
            ('ser una costumbre', False, 'Social.'),
            ('ser opcional', False, 'No.')]),
    ],
    trucos=['Aristóteles = felicidad; Kant = deber; Mill = consecuencias.', 'Hetero = otro; auto = uno mismo.', 'Norma moral: el juez es tu conciencia.'],
    errores=['Confundir utilitarismo con egoísmo.', 'Pensar que la virtud es un extremo.', 'Creer que todas las normas tienen sanción legal.'],
    videos=[('SgJG3PAOwRg', 'El utilitarismo (Historia de la Ética, 2.º-3.º ESO)', 'Santiago Sánchez-Migallón')],
    mas=r'''<p>Busca una noticia reciente con un problema ético (por ejemplo, sobre inteligencia artificial) y analízala desde dos teorías distintas. ¿Llegan a la misma conclusión?</p>''',
)
