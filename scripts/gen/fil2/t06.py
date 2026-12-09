from svgs import *
from ._fig import tabla


def figs():
    W, H = 440, 250
    b = arrow_defs()
    niveles = [(30, 'Duda de los sentidos', 'a veces engañan', MU), (75, 'Argumento del sueño', 'no distingo vigilia y sueño', C4),
               (120, 'Genio maligno', 'hasta las matemáticas', C5), (175, 'COGITO: pienso, luego existo', 'primera verdad clara y distinta', AC)]
    for y, a, e, c in niveles:
        b += f'<rect x="40" y="{y-18}" width="{W-80}" height="36" rx="8" fill="{c}" opacity=".12"/>' + txt(W / 2, y - 2, a, c, 12.5, 'middle', True) + txt(W / 2, y + 13, e, FG, 10.5, 'middle')
    b += line(W / 2, 140, W / 2, 152, AC, 2, arrow=True)
    b += txt(W / 2, 222, 'Después: Dios (idea de infinito) → garantiza el mundo (res extensa)', C6, 11, 'middle', True)
    b += txt(W / 2, 242, 'La duda es metódica: se usa para encontrar una certeza', MU, 10.5, 'middle')
    f1 = svg(W, H, b, 'Los grados de la duda metódica de Descartes hasta el cogito')
    rows = [('Res cogitans', 'pensamiento: libre, inextensa', AC),
            ('Res infinita', 'Dios: perfecto, garantía de verdad', C6),
            ('Res extensa', 'materia: extensión, movimiento, mecánica', C4)]
    f2 = tabla(rows, x2=120, size=12, label='Las tres sustancias de Descartes')
    return [('La duda metódica', f1, 'Descartes duda de todo lo que admite la menor duda para encontrar algo absolutamente cierto.'),
            ('Tres sustancias', f2, 'El cuerpo es una máquina; el alma, pensamiento. Su unión será un problema para los cartesianos.')]


T = dict(
    n=6, id='descartes', titulo='Descartes: método, duda y cogito', bloque='Filosofía moderna', saberes=['B1', 'D1'],
    objetivo='Explicar el racionalismo de Descartes: las reglas del método, la duda metódica, el cogito, el criterio de evidencia, la demostración de Dios y del mundo, y el dualismo de sustancias.',
    flash=[
        'Racionalismo: la razón es la fuente del conocimiento verdadero; hay ideas innatas. Modelo: las matemáticas.',
        'Método: evidencia, análisis, síntesis y enumeración (Discurso del método, 1637).',
        'Duda metódica: sentidos → sueño → genio maligno. Primera verdad: pienso, luego existo (cogito).',
        'Criterio de verdad: claridad y distinción. Ideas adventicias, facticias e innatas.',
        'Dios garantiza la verdad; existen tres sustancias: pensante, infinita y extensa (dualismo, mecanicismo).',
    ],
    cero=[
        'En el siglo XVII la ciencia de Galileo había hundido la física de Aristóteles. ¿Cómo estar seguros de algo?',
        'Descartes decidió dudar de todo, incluso de que tuviera cuerpo, hasta dar con algo indudable: mientras dudo, pienso, y si pienso, existo.',
        'Desde esa certeza reconstruyó el conocimiento con un método inspirado en las matemáticas.',
    ],
    fondo=[
        ('Contexto', r'''<p>René Descartes (1596-1650), francés, formado por los jesuitas, soldado y viajero, vivió en Holanda y murió en Suecia. Es el padre de la <b>filosofía moderna</b>: el punto de partida ya no es el ser (como en griegos y medievales) sino el <b>sujeto</b> que conoce. Le preocupaba la crisis de certezas tras la <b>revolución científica</b>, el escepticismo renacentista y las guerras de religión. Obras: <i>Discurso del método</i> (1637), <i>Meditaciones metafísicas</i> (1641), <i>Principios de filosofía</i>, <i>Las pasiones del alma</i>. Inventó la geometría analítica.</p>'''),
        ('Método, duda y cogito', r'''<p>La razón es una y la misma en todos (el «buen sentido»); los errores vienen de no usarla con <b>método</b>. Sus reglas son: <b>evidencia</b> (no admitir nada que no se presente clara y distintamente), <b>análisis</b> (dividir las dificultades), <b>síntesis</b> (ordenar de lo simple a lo complejo) y <b>enumeración</b> (revisar que nada se omita). Las operaciones de la razón son la <b>intuición</b> y la <b>deducción</b>. Para aplicar la primera regla usa la <b>duda metódica</b>: duda de los sentidos, que a veces engañan; de la existencia del mundo, porque no puede distinguir con certeza la vigilia del <b>sueño</b>; y hasta de las matemáticas, imaginando un <b>genio maligno</b> que lo engañe siempre. Pero si dudo, pienso, y si pienso, existo: <b>cogito, ergo sum</b>. Esta verdad es el modelo de cualquier otra, y de ella saca el <b>criterio de certeza</b>: es verdadero lo que percibo con <b>claridad y distinción</b>. El yo se descubre como <b>cosa que piensa</b> (res cogitans).</p>'''),
        ('Dios, mundo y dualismo', r'''<p>Descartes distingue ideas <b>adventicias</b> (parecen venir de fuera: el sol), <b>facticias</b> (las construyo: un centauro) e <b>innatas</b> (pensamiento, existencia, infinito). La idea de <b>infinito</b> no puede proceder de mí, que soy finito: su causa debe ser un ser infinito, <b>Dios</b>. También usa el argumento ontológico: un ser perfecto debe existir. Como Dios es perfecto, no puede engañarme: es el <b>garante</b> del criterio de verdad, y por eso puedo confiar en que el mundo existe. Hay tres <b>sustancias</b>: pensante (atributo: pensamiento), extensa (atributo: extensión) e infinita (Dios). El mundo material se explica de forma <b>mecanicista</b>: los animales y el cuerpo humano son máquinas. El ser humano es la unión de dos sustancias distintas (<b>dualismo antropológico</b>), que interactúan en la glándula pineal, una solución que ya le pareció débil a sus contemporáneos. La libertad pertenece al alma; la moral provisional del Discurso pide obedecer las leyes, ser firme en las decisiones y dominarse a uno mismo más que a la fortuna.</p>
<div class="box trap"><b>Cuidado</b> La duda de Descartes no es escéptica: es un método para llegar a la certeza.</div>'''),
    ],
    reel='f-t6-descartes', sim=('duda', 'Máquina de la duda', 'Pon a prueba creencias (que el sol sale, que 2 + 3 = 5, que tengo manos, que pienso) frente a cada nivel de la duda y observa cuál resiste.'),
    ejemplos=[
        dict(t='Analiza', enun=r'''<p>¿Por qué el cogito resiste incluso al genio maligno?</p>''',
             sol=r'''<p>Porque para que el genio me engañe yo tengo que existir y pensar. Cuanto más dudo o me engaño, más confirmo que soy algo que piensa. Es una verdad que se capta por <b>intuición</b>, no por deducción, y es la primera evidencia clara y distinta.</p>'''),
        dict(t='Relaciona', enun=r'''<p>Relaciona la teoría del conocimiento de Descartes con la de Hume.</p>''',
             sol=r'''<p><b>Descartes</b> (racionalismo): el conocimiento verdadero procede de la razón; hay ideas innatas (Dios, sustancia, infinito); se puede alcanzar certeza sobre Dios, el yo y el mundo. <b>Hume</b> (empirismo): todas las ideas son copia de impresiones; no hay ideas innatas; la idea de sustancia (también la del yo) no corresponde a ninguna impresión, y por eso no podemos afirmar con certeza que exista. Hume llega a un escepticismo moderado sobre lo que Descartes creía demostrado.</p>'''),
        dict(t='Disertación', enun=r'''<p>¿Podemos fiarnos de los sentidos?</p>''',
             sol=r'''<p>Esquema: <b>Descartes</b> desconfía (ilusiones ópticas, sueños) y confía en la razón. <b>Hume</b> sostiene que sin sentidos no tendríamos ninguna idea. <b>Ejemplo actual</b>: las imágenes generadas por inteligencia artificial nos engañan a la vista; la ciencia combina observación con instrumentos y razonamiento. <b>Conclusión</b>: los sentidos son necesarios pero insuficientes; la verdad exige contrastar y razonar (Kant: síntesis de ambos).</p>'''),
    ],
    test=[
        dict(q='El criterio de verdad de Descartes es…', o=[
            ('La claridad y la distinción', True, 'Lo que se presenta evidente.'),
            ('La experiencia sensible', False, 'Empirismo.'),
            ('La utilidad', False, 'No.'),
            ('La autoridad de la Iglesia', False, 'No.')]),
        dict(q='¿Qué duda alcanza incluso a las matemáticas?', o=[
            ('El genio maligno', True, 'Duda hiperbólica.'),
            ('La de los sentidos', False, 'Solo afecta a lo percibido.'),
            ('El sueño', False, 'Afecta a la existencia del mundo.'),
            ('Ninguna', False, 'No.')]),
        dict(q='La idea de infinito es, para Descartes…', o=[
            ('Innata, puesta por Dios', True, 'Prueba de la existencia de Dios.'),
            ('Adventicia', False, 'No viene de los sentidos.'),
            ('Facticia', False, 'Yo no puedo crearla.'),
            ('Copia de una impresión', False, 'Eso diría Hume.')]),
        dict(q='La res extensa se caracteriza por…', o=[
            ('La extensión y el movimiento mecánico', True, 'Mecanicismo.'),
            ('El pensamiento', False, 'Eso es res cogitans.'),
            ('La perfección', False, 'Dios.'),
            ('La libertad', False, 'Pertenece al alma.')]),
    ],
    trucos=['Orden del sistema: duda → cogito → criterio → Dios → mundo.', 'Cuatro reglas: E-A-S-E (evidencia, análisis, síntesis, enumeración).', 'Descartes y Hume son la pareja clásica de relación en la PAU.'],
    errores=['Decir que Descartes es escéptico.', 'Poner el cogito como deducción («todo lo que piensa existe…»): es intuición.', 'Olvidar que Dios es la garantía de la existencia del mundo.'],
    videos=[('lHNo13bvn80', 'Descartes (más fácil de lo que piensas)', 'Titi CLB')],
    mas=r'''<p>Busca el <i>Discurso del método</i> en la <a href="https://www.cervantesvirtual.com/" rel="noopener" target="_blank">Biblioteca Virtual Miguel de Cervantes</a>: es corto y sus partes II y IV son las más preguntadas.</p>''',
)
