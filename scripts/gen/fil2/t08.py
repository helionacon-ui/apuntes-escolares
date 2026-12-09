from svgs import *
from ._fig import tabla


def figs():
    W, H = 440, 240
    b = arrow_defs()
    capas = [(30, 'Sensibilidad', 'formas a priori: espacio y tiempo', AC, 'Estética trascendental'),
             (100, 'Entendimiento', '12 categorías (causalidad, sustancia…)', C4, 'Analítica'),
             (170, 'Razón', 'ideas: alma, mundo, Dios', C5, 'Dialéctica')]
    for y, a, e, c, p in capas:
        b += f'<rect x="20" y="{y-22}" width="{W-40}" height="50" rx="9" fill="{c}" opacity=".12"/>' + txt(36, y - 2, a, c, 13, 'start', True) + txt(36, y + 16, e, FG, 11, 'start') + txt(W - 34, y - 2, p, MU, 10, 'end')
    b += line(W - 60, 54, W - 60, 74, FG, 1.5, arrow=True) + line(W - 60, 124, W - 60, 144, FG, 1.5, arrow=True)
    b += txt(W / 2, 226, 'Ciencia: solo de fenómenos. La metafísica no es conocimiento.', C6, 11, 'middle', True)
    f1 = svg(W, H, b, 'Las tres facultades del conocimiento según Kant en la Crítica de la razón pura')
    rows = [('Imperativo hipotético', 'si quieres X, haz Y (condicional)', MU),
            ('Imperativo categórico', 'haz Y, sin condiciones', AC),
            ('Fórmula universal', 'que tu máxima pueda ser ley universal', C4),
            ('Fórmula humanidad', 'trata a las personas como fines', C6),
            ('Autonomía', 'la razón se da a sí misma la ley', C3)]
    f2 = tabla(rows, x2=170, size=11.5, label='Ética formal de Kant: tipos de imperativos y formulaciones')
    return [('Cómo conocemos', f1, 'El conocimiento une lo que dan los sentidos con las estructuras a priori del sujeto: «giro copernicano».'),
            ('El imperativo categórico', f2, 'La ética de Kant no dice qué hacer en cada caso: da la forma que debe tener cualquier norma moral.')]


T = dict(
    n=8, id='kant', titulo='La Ilustración y Kant: razón, deber y autonomía', bloque='Filosofía moderna', saberes=['B3', 'D1'],
    objetivo='Situar a Kant en la Ilustración (con Rousseau y el contractualismo) y explicar su idealismo trascendental, la crítica a la metafísica, la ética formal del deber y el ideal de una paz perpetua.',
    flash=[
        'Ilustración: «atrévete a saber»; salir de la minoría de edad culpable usando la propia razón. Rousseau: contrato social y voluntad general.',
        'Juicios sintéticos a priori: amplían el conocimiento y son universales. Giro copernicano: el objeto se ajusta al sujeto.',
        'Espacio y tiempo (sensibilidad), 12 categorías (entendimiento). Conocemos fenómenos, no noúmenos.',
        'Las ideas de la razón (alma, mundo, Dios) no son conocimiento científico; son postulados de la razón práctica.',
        'Ética formal y autónoma: imperativo categórico; actuar por deber; buena voluntad; persona como fin.',
    ],
    cero=[
        'En el siglo XVIII, la Ilustración confió en la razón para mejorar la sociedad: ciencia, tolerancia y derechos.',
        'Kant se preguntó hasta dónde llega la razón. Descubrió que conocemos el mundo a través de unas «gafas» que todos llevamos puestas: espacio, tiempo y categorías.',
        'En moral, defendió que debemos hacer lo correcto porque es nuestro deber, y nunca usar a otra persona solo como un instrumento.',
    ],
    fondo=[
        ('La Ilustración y Rousseau', r'''<p>La <b>Ilustración</b> (siglo XVIII) confía en la <b>razón</b> como guía de la vida humana, critica la tradición y la superstición y cree en el <b>progreso</b>. Kant la define en <i>¿Qué es la Ilustración?</i> (1784) como la salida de la <b>minoría de edad</b> de la que el ser humano es culpable: no por falta de entendimiento, sino de valor para usarlo sin la guía de otro. Su lema: <b>sapere aude</b>. <b>Jean-Jacques Rousseau</b> (1712-1778) añade una crítica: el progreso de las ciencias y las artes no ha hecho a las personas mejores, y la propiedad privada originó la desigualdad. Propone un <b>contrato social</b> en el que cada uno se entrega a la comunidad y obedece la <b>voluntad general</b>, que busca el bien común, de modo que al obedecer la ley se obedece a sí mismo. Es la idea de <b>soberanía popular</b>.</p>'''),
        ('Kant: qué puedo conocer', r'''<p>Immanuel Kant (1724-1804) vivió siempre en Königsberg (Prusia). Su filosofía <b>crítica</b> examina los límites de la razón: <i>Crítica de la razón pura</i> (1781), <i>Fundamentación de la metafísica de las costumbres</i> (1785), <i>Crítica de la razón práctica</i> (1788), <i>Sobre la paz perpetua</i> (1795). Quiere superar el racionalismo dogmático y el escepticismo de Hume. La ciencia usa <b>juicios sintéticos a priori</b>: amplían el conocimiento y son universales y necesarios (7 + 5 = 12; todo cambio tiene una causa). Son posibles por un <b>giro copernicano</b>: no es el sujeto quien se adapta al objeto, sino el objeto el que se presenta según las estructuras del sujeto. La <b>sensibilidad</b> ordena las sensaciones en <b>espacio y tiempo</b> (formas a priori; base de la matemática); el <b>entendimiento</b> las piensa con <b>categorías</b> (base de la física). «Los pensamientos sin contenido son vacíos; las intuiciones sin conceptos son ciegas». Solo conocemos <b>fenómenos</b>, nunca la <b>cosa en sí</b> (noúmeno). La <b>razón</b> busca lo incondicionado con las ideas de <b>alma</b>, <b>mundo</b> y <b>Dios</b>, pero cae en ilusiones: la <b>metafísica</b> no es ciencia.</p>'''),
        ('Qué debo hacer', r'''<p>Las éticas anteriores son <b>materiales</b>: dicen qué es el bien (felicidad, placer) y dan normas para alcanzarlo; son <b>heterónomas</b> y sus imperativos son <b>hipotéticos</b>. Kant propone una ética <b>formal</b>, a priori y <b>autónoma</b>. Lo único bueno sin restricción es una <b>buena voluntad</b>, la que actúa <b>por deber</b> (no solo conforme al deber o por interés). El <b>imperativo categórico</b> manda sin condiciones: «obra solo según una máxima tal que puedas querer al mismo tiempo que se convierta en ley universal»; y «trata a la humanidad, en tu persona y en la de cualquier otro, siempre como un fin y nunca solo como un medio». La persona tiene <b>dignidad</b>, no precio. Como la ciencia no puede demostrarlos, la libertad, la inmortalidad del alma y la existencia de Dios son <b>postulados</b> de la razón práctica. En política defiende una república y, en <i>Sobre la paz perpetua</i>, una federación de Estados libres, antecedente de la ONU.</p>
<div class="box trap"><b>Cuidado</b> Actuar «conforme al deber» no basta: el tendero que no engaña solo para no perder clientes actúa bien, pero no tiene valor moral para Kant.</div>'''),
    ],
    reel='f-t8-kant', sim=('imperativo', 'Probador del imperativo categórico', 'Escribe una máxima o elige una (mentir para salir de un apuro, ayudar al que lo necesita…) y comprueba si se puede universalizar y si trata a las personas como fines.'),
    ejemplos=[
        dict(t='Analiza', enun=r'''<p>Aplica la primera fórmula del imperativo categórico a la promesa falsa.</p>''',
             sol=r'''<p>Máxima: «cuando necesite dinero, pediré un préstamo prometiendo devolverlo aunque sepa que no lo haré». Si todos actuaran así, nadie creería ninguna promesa y las promesas desaparecerían: la máxima se destruye al universalizarse. Por eso es contraria al deber. Además, trata al prestamista solo como un medio (segunda fórmula).</p>'''),
        dict(t='Relaciona', enun=r'''<p>Relaciona la ética de Kant con la de Aristóteles.</p>''',
             sol=r'''<p><b>Aristóteles</b>: ética <b>material</b> y teleológica; el bien es la felicidad y la virtud es el medio para lograrla; se forma con hábitos y prudencia. <b>Kant</b>: ética <b>formal</b>; la felicidad no puede fundar la moral porque cada uno la entiende a su manera y daría imperativos hipotéticos; lo moral es actuar por deber según una ley que la razón se da a sí misma. Kant busca la universalidad; Aristóteles, la vida buena concreta.</p>'''),
        dict(t='Disertación', enun=r'''<p>¿Está siempre mal mentir?</p>''',
             sol=r'''<p>Esquema: <b>Kant</b> mantiene que sí: la mentira no es universalizable y trata al otro como medio, incluso para salvar a alguien. <b>Crítica utilitarista</b>: lo correcto depende de las consecuencias; mentir a un agresor para proteger a una víctima produce más bien. <b>Postura</b>: la regla de no mentir es básica para la confianza, pero puede haber conflicto de deberes (proteger la vida es un deber más alto). Ejemplo actual: desinformación en redes.</p>'''),
    ],
    test=[
        dict(q='Un juicio sintético a priori es…', o=[
            ('Universal, necesario y amplía el conocimiento', True, 'El tipo de juicio de la ciencia.'),
            ('Particular y basado en la experiencia', False, 'Sintético a posteriori.'),
            ('Verdadero por definición', False, 'Analítico.'),
            ('Una opinión', False, 'No.')]),
        dict(q='Para Kant, el noúmeno…', o=[
            ('Se puede pensar pero no conocer', True, 'Es la cosa en sí.'),
            ('Es lo que percibimos', False, 'Eso es el fenómeno.'),
            ('Es una categoría', False, 'No.'),
            ('Es una impresión', False, 'Hume.')]),
        dict(q='Una ética formal…', o=[
            ('No dice qué es el bien; da la forma de la ley moral', True, 'Imperativo categórico.'),
            ('Pone la felicidad como fin', False, 'Material.'),
            ('Depende del placer', False, 'Material.'),
            ('Obedece a Dios', False, 'Heterónoma.')]),
        dict(q='Para Rousseau, la voluntad general…', o=[
            ('Busca el bien común', True, 'No es la suma de intereses.'),
            ('Es la opinión de la mayoría', False, 'Eso es la voluntad de todos.'),
            ('Pertenece al rey', False, 'No.'),
            ('Es la ley de Dios', False, 'No.')]),
    ],
    trucos=['Las tres preguntas de Kant: ¿qué puedo conocer?, ¿qué debo hacer?, ¿qué me cabe esperar?', 'Hume → Kant → (crítica) Nietzsche: un hilo para muchas relaciones.', 'Dignidad, no precio: tu mejor argumento para disertaciones sobre bioética o trabajo.'],
    errores=['Decir que para Kant conocemos la cosa en sí.', 'Pensar que la ética de Kant ignora a las personas: su segunda fórmula se basa en la dignidad.', 'Confundir voluntad general con voluntad de la mayoría.'],
    videos=[('ALMwEnReY2k', 'Kant (más fácil de lo que piensas)', 'Titi CLB')],
    mas=r'''<p>La <a href="https://www.un.org/es/" rel="noopener" target="_blank">Organización de las Naciones Unidas</a> recoge en su Carta la idea kantiana de una federación de Estados para la paz. Lee <i>¿Qué es la Ilustración?</i>: son pocas páginas.</p>''',
)
