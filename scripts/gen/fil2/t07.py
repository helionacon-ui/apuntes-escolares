from svgs import *
from ._fig import tabla


def figs():
    W, H = 440, 220
    b = arrow_defs()
    b += f'<rect x="20" y="20" width="180" height="70" rx="10" fill="{AC}" opacity=".12"/>' + txt(110, 48, 'IMPRESIONES', AC, 13, 'middle', True) + txt(110, 70, 'vivas: veo, siento', FG, 11, 'middle')
    b += f'<rect x="240" y="20" width="180" height="70" rx="10" fill="{C4}" opacity=".12"/>' + txt(330, 48, 'IDEAS', C4, 13, 'middle', True) + txt(330, 70, 'copias débiles', FG, 11, 'middle')
    b += line(200, 55, 238, 55, FG, 2, arrow=True)
    b += txt(W / 2, 122, 'Principio de copia: toda idea procede de una impresión', C6, 11.5, 'middle', True)
    b += txt(W / 2, 148, '¿Impresión de causa necesaria? No: solo sucesión y costumbre', MU, 11, 'middle')
    b += txt(W / 2, 170, '¿Impresión de sustancia, de yo, de Dios? No', MU, 11, 'middle')
    b += txt(W / 2, 200, 'Resultado: escepticismo moderado', C5, 12, 'middle', True)
    f1 = svg(W, H, b, 'Esquema de la teoría del conocimiento de Hume')
    rows = [('Relaciones de ideas', 'a priori, necesarias: 2 + 2 = 4', AC),
            ('Cuestiones de hecho', 'a posteriori, contingentes: el sol saldrá', C4),
            ('Causalidad', 'conexión necesaria no observada', C5),
            ('Moral', 'sentimiento de aprobación, no razón', C6)]
    f2 = tabla(rows, x2=170, size=11.5, label='Tipos de conocimiento y moral en Hume')
    return [('Impresiones e ideas', f1, 'Hume aplica de forma radical el empirismo: lo que no viene de una impresión no tiene contenido.'),
            ('Lo que podemos saber', f2, 'Solo las relaciones de ideas son necesarias. Los hechos se basan en la costumbre.')]


T = dict(
    n=7, id='hume', titulo='Hume: empirismo, causalidad y emotivismo moral', bloque='Filosofía moderna', saberes=['B2', 'D1'],
    objetivo='Explicar el empirismo de Hume: impresiones e ideas, relaciones de ideas y cuestiones de hecho, la crítica a la causalidad y a la sustancia, y su ética basada en el sentimiento.',
    flash=[
        'Empirismo: todo conocimiento procede de la experiencia. Contenidos de la mente: impresiones (vivas) e ideas (copias).',
        'Relaciones de ideas (lógica, matemáticas: necesarias) y cuestiones de hecho (contingentes, se basan en la experiencia).',
        'Causalidad: no vemos la conexión necesaria; solo conjunción constante. La esperamos por costumbre o hábito.',
        'Crítica a la sustancia: el mundo exterior, el yo (haz de percepciones) y Dios no se pueden demostrar.',
        'Ética: la razón es esclava de las pasiones; la moral nace del sentimiento (simpatía, utilidad). Falacia naturalista: del «es» no se sigue el «debe».',
    ],
    cero=[
        '¿Has visto alguna vez una causa? Ves que una bola golpea a otra y que la segunda se mueve. Pero la «fuerza» que las conecta no la ves.',
        'David Hume tomó en serio la idea de que todo lo que sabemos viene de los sentidos, y llegó a conclusiones incómodas.',
        'No podemos estar seguros de que mañana salga el sol: lo creemos por costumbre. Y la moral no se demuestra: se siente.',
    ],
    fondo=[
        ('Contexto', r'''<p>David Hume (1711-1776), escocés, historiador y figura de la <b>Ilustración escocesa</b> junto a Adam Smith. Continúa el <b>empirismo</b> británico de Locke y Berkeley y lo lleva hasta sus últimas consecuencias. Obras: <i>Tratado de la naturaleza humana</i> (1739-1740), <i>Investigación sobre el entendimiento humano</i> (1748), <i>Investigación sobre los principios de la moral</i> (1751), <i>Diálogos sobre la religión natural</i>. Quiso aplicar el método experimental de Newton al estudio del ser humano.</p>'''),
        ('Conocimiento', r'''<p>Los contenidos de la mente son <b>percepciones</b>: <b>impresiones</b> (sensaciones y sentimientos, vivas) e <b>ideas</b> (copias débiles de las impresiones). Según el <b>principio de copia</b>, toda idea simple procede de una impresión: para saber si una idea tiene sentido, hay que buscar su impresión. Las ideas se asocian por <b>semejanza</b>, <b>contigüidad</b> y <b>causa-efecto</b>. Hay dos tipos de conocimiento: <b>relaciones de ideas</b> (matemáticas y lógica: verdaderas por su forma, negarlas es contradictorio) y <b>cuestiones de hecho</b> (lo contrario siempre es posible: que el sol no salga mañana). Todo razonamiento sobre hechos se basa en la <b>causalidad</b>. Pero en la experiencia solo vemos <b>contigüidad</b>, <b>prioridad</b> y <b>conjunción constante</b>; la <b>conexión necesaria</b> no se percibe. La esperamos por <b>costumbre</b>: es una creencia útil, no un conocimiento demostrado. Así cae también la idea de <b>sustancia</b>: no tenemos impresión del mundo exterior más allá de nuestras percepciones, ni de un <b>yo</b> permanente (el yo es un «haz de percepciones»), ni de <b>Dios</b>. Hume no niega su existencia, pero sí que la razón pueda demostrarla: <b>escepticismo moderado</b>, compensado por la naturaleza, que nos hace vivir creyendo.</p>'''),
        ('Ética y política', r'''<p>La <b>razón</b> solo sirve para conocer hechos y relaciones; no puede mover a actuar. «La razón es, y solo debe ser, esclava de las pasiones». Las distinciones morales no proceden de la razón, sino del <b>sentimiento</b>: llamamos virtuoso a lo que despierta en nosotros un sentimiento de aprobación, gracias a la <b>simpatía</b>, que nos hace sentir con los demás, y a la <b>utilidad</b> social (antecedente del utilitarismo). Esta postura se llama <b>emotivismo</b>. Hume advierte que muchos moralistas pasan de proposiciones con «es» a proposiciones con «debe» sin justificarlo: es la <b>guillotina de Hume</b>, origen de lo que después se llamó falacia naturalista. La <b>justicia</b> es una virtud artificial, nacida por convención para proteger la propiedad en una situación de recursos escasos y generosidad limitada. Critica el contrato social: los gobiernos se mantienen por la costumbre y la utilidad.</p>
<div class="box trap"><b>Cuidado</b> Hume no dice que no haya causas: dice que no podemos conocer la conexión necesaria; creemos en ella por hábito.</div>'''),
    ],
    reel='f-t7-hume', sim=('impresiones', 'Rastreador de impresiones', 'Escribe o elige una idea (caballo, unicornio, causa, yo, Dios) y el simulador busca de qué impresiones procede según el principio de copia de Hume.'),
    ejemplos=[
        dict(t='Analiza', enun=r'''<p>Explica la crítica de Hume a la causalidad con un ejemplo.</p>''',
             sol=r'''<p>Cada mañana, al pulsar el interruptor, se enciende la luz. Percibo que pulsar va antes (<b>prioridad</b>), que están juntos (<b>contigüidad</b>) y que siempre ha pasado (<b>conjunción constante</b>). Pero no percibo que tenga que pasar necesariamente. Si mañana se va la luz, no hay contradicción lógica. Mi certeza es <b>costumbre</b>. Consecuencia: la ciencia de hechos es probable, no necesaria.</p>'''),
        dict(t='Relaciona', enun=r'''<p>Relaciona la crítica de Hume con la respuesta de Kant.</p>''',
             sol=r'''<p>Kant reconoce que Hume le despertó del «sueño dogmático». Acepta que el conocimiento empieza con la experiencia, pero sostiene que no todo procede de ella: la causalidad es una <b>categoría</b> a priori del entendimiento. Por eso los juicios científicos pueden ser universales y necesarios (<b>juicios sintéticos a priori</b>), aunque solo de los fenómenos. Kant salva la ciencia, pero acepta con Hume que la metafísica no es conocimiento.</p>'''),
        dict(t='Disertación', enun=r'''<p>¿Es la moral cuestión de razón o de sentimientos?</p>''',
             sol=r'''<p>Esquema: <b>Hume</b>: sentimientos (simpatía, utilidad); la razón no mueve. <b>Kant</b>: razón; el deber vale aunque no me apetezca. <b>Ejemplo</b>: ayudar tras la DANA de Valencia o tras las inundaciones en el Campo de Cartagena: muchos voluntarios actúan por compasión, pero también por un sentido del deber. <b>Conclusión</b>: el sentimiento nos mueve y la razón nos permite universalizar y corregir los prejuicios.</p>'''),
    ],
    test=[
        dict(q='El principio de copia sostiene que…', o=[
            ('Toda idea procede de una impresión', True, 'Criterio de significado.'),
            ('Las ideas son innatas', False, 'Eso es racionalismo.'),
            ('Las cosas copian a las Ideas', False, 'Eso es Platón.'),
            ('El mundo es una copia de Dios', False, 'No.')]),
        dict(q='Para Hume, creemos en la conexión causal por…', o=[
            ('Costumbre o hábito', True, 'Tras la conjunción constante.'),
            ('Demostración lógica', False, 'Negarla no es contradictorio.'),
            ('Una categoría a priori', False, 'Eso es Kant.'),
            ('Revelación', False, 'No.')]),
        dict(q='«2 + 2 = 4» es para Hume…', o=[
            ('Una relación de ideas', True, 'Necesaria, a priori.'),
            ('Una cuestión de hecho', False, 'No depende de la experiencia.'),
            ('Una impresión', False, 'No.'),
            ('Un sentimiento', False, 'No.')]),
        dict(q='Para Hume, el yo es…', o=[
            ('Un haz de percepciones', True, 'No hay impresión de un yo permanente.'),
            ('Una sustancia pensante', False, 'Descartes.'),
            ('Un alma inmortal', False, 'No puede demostrarse.'),
            ('El sujeto trascendental', False, 'Kant.')]),
    ],
    trucos=['Hume = impresión. Ante cualquier idea, pregunta: ¿de qué impresión viene?', 'Pareja de relación: Descartes (racionalismo) y Kant (síntesis).', 'Emotivismo y utilidad: base para relacionar con el utilitarismo.'],
    errores=['Decir que Hume niega que exista el mundo: lo que niega es que se pueda demostrar.', 'Confundir relaciones de ideas con cuestiones de hecho.', 'Pensar que el emotivismo significa «hago lo que me apetece».'],
    videos=[('2ONKTVhktA4', 'Hume: teoría del conocimiento', 'Titi CLB'), ('Vw9oi5P58XE', 'Hume: emotivismo moral', 'Titi CLB')],
    mas=r'''<p>La <a href="https://plato.stanford.edu/entries/hume/" rel="noopener" target="_blank">Stanford Encyclopedia of Philosophy</a> tiene una entrada muy completa sobre Hume, en inglés: buena práctica para el examen de inglés.</p>''',
)
