from svgs import *
from ._fig import tabla


def figs():
    rows = [('1. Lectura', 'global; subraya palabras clave y busca las desconocidas', AC), ('2. Tema', 'sintagma nominal breve: asunto + enfoque', C2), ('3. Ideas', 'una principal por párrafo; separa las secundarias', C3),
            ('4. Estructura', 'partes y relación entre ellas (analizante, sintetizante…)', C4), ('5. Resumen', 'propias palabras, 1/4 del texto, objetivo, con conectores', C5), ('6. Valoración', 'opinión argumentada sobre el contenido y la forma', C6)]
    f1 = tabla(rows, x2=110, size=12.5, label='Pasos para comentar un texto')
    rows = [('Narración', 'hechos en el tiempo: noticia, cuento', AC), ('Descripción', 'cómo es algo: guía, retrato', C2), ('Exposición', 'explicar con objetividad: manual, enciclopedia', C3),
            ('Argumentación', 'defender una tesis: columna, ensayo', C4), ('Diálogo', 'intercambio de turnos: entrevista, teatro', C6)]
    f2 = tabla(rows, x2=120, size=13, label='Tipologías textuales')
    return [('Método', f1, 'El tema no es una frase ni un título: es un sintagma nominal.'),
            ('Tipologías', f2, 'Un mismo texto mezcla varias, pero una predomina.')]


T = dict(
    n=3, id='comprension', titulo='Comprensión de textos: tema, estructura y resumen', bloque='Comunicación', saberes=['B2', 'B4'],
    objetivo='Identificar el tema, las ideas principales y la estructura de textos expositivos y de los medios, redactar resúmenes objetivos y reconocer las tipologías textuales.',
    flash=[
        'Tema: sintagma nominal que recoge asunto y enfoque («La importancia del agua en la agricultura murciana»).',
        'Resumen: con tus palabras, sin opiniones, en tercera persona, más o menos un cuarto del original.',
        'Estructura: partes del texto y cómo se relacionan.',
        'Tipologías: narración, descripción, exposición, argumentación y diálogo.',
        'Texto expositivo: objetividad, tecnicismos, presente atemporal, ejemplos y definiciones.',
    ],
    cero=[
        'Comprender un texto es poder explicar de qué trata y qué dice, con tus palabras.',
        'Cada párrafo suele tener una idea importante y otras que la apoyan.',
        'El resumen no copia frases: las reescribe.',
    ],
    fondo=[
        ('Tema e ideas', r'''<p>El <b>tema</b> es el asunto central formulado con brevedad y abstracción, mediante un sintagma nominal: «La sobreexplotación del Mar Menor y sus consecuencias». Las <b>ideas principales</b> son las imprescindibles para entender el texto; las <b>secundarias</b> las desarrollan con ejemplos, datos o explicaciones. Una prueba: si quitas una idea y el texto sigue entendiéndose, es secundaria.</p>'''),
        ('Estructura', r'''<p>Se distingue la <b>estructura externa</b> (párrafos, apartados) de la <b>interna</b> (partes de contenido). Para describirla, se indican las partes con sus líneas y su contenido, y la forma en que se organizan: analizante (deductiva), sintetizante (inductiva), encuadrada, paralela o cronológica.</p>'''),
        ('El resumen', r'''<p>Un buen resumen es <b>objetivo</b> (sin opinión), <b>completo</b> (todas las ideas principales), <b>breve</b>, <b>cohesionado</b> (con conectores) y escrito con <b>palabras propias</b>. No empieza con «El autor dice…» repetido, ni incluye ejemplos concretos salvo que sean esenciales.</p>'''),
        ('Textos expositivos', r'''<p>Explican un tema de forma clara y ordenada: manuales, artículos de divulgación, conferencias. Rasgos: función representativa, léxico denotativo y técnico, oraciones enunciativas, presente gnómico («el agua hierve a 100 °C»), definiciones, clasificaciones, ejemplos y comparaciones. Pueden ser divulgativos o especializados.</p>
<div class="box trap"><b>Cuidado</b> En el resumen no se valora: la opinión va en un apartado aparte.</div>'''),
    ],
    reel='l1e-t3-comprension', sim=('resumen', 'Taller de resumen', 'Escribe tu resumen del texto: verás su extensión respecto al original, si copias frases literales y si usas conectores.'),
    ejemplos=[
        dict(t='Formular el tema', enun='Texto sobre cómo la Semana Santa de Cartagena, con sus cofradías californios y marrajos, atrae a miles de visitantes y mantiene viva una tradición. Formula el tema.',
             sol=r'''<p>Evita frases completas («La Semana Santa atrae visitantes») y títulos vagos («La Semana Santa»).</p><p class="sol-ok">«La Semana Santa de Cartagena como tradición viva y atractivo turístico».</p>'''),
        dict(t='Idea principal y secundaria', enun='«El agua es un recurso escaso en el sureste. En los últimos años, las sequías se han alargado. Por eso, el regadío depende de trasvases y desaladoras.» ¿Cuál es la idea principal?',
             sol=r'''<p class="sol-ok">El agua es escasa en el sureste; las otras dos oraciones explican la causa y la consecuencia.</p>'''),
        dict(t='Resumen', enun='Resume en una frase: «Las redes sociales permiten mantener el contacto con amigos lejanos y acceder a información inmediata. Sin embargo, su uso excesivo puede generar ansiedad y dificultar la concentración en el estudio».',
             sol=r'''<p class="sol-ok">Las redes sociales facilitan la comunicación y el acceso a la información, aunque su abuso perjudica el bienestar y la concentración.</p>'''),
    ],
    test=[
        dict(q='El tema se formula preferentemente como…', o=[('un sintagma nominal', True, 'Breve y abstracto.'), ('una oración completa', False, 'Eso sería la tesis o una idea.'), ('una pregunta', False, 'No.'), ('un título llamativo', False, 'No.')]),
        dict(q='Un manual de Biología es un texto principalmente…', o=[('expositivo', True, 'Explica con objetividad.'), ('narrativo', False, 'No.'), ('argumentativo', False, 'No defiende una tesis.'), ('dialogado', False, 'No.')]),
        dict(q='En un resumen se debe…', o=[('usar palabras propias y no opinar', True, 'Objetividad.'), ('copiar las frases clave', False, 'No.'), ('añadir tu valoración', False, 'Va aparte.'), ('mantener todos los ejemplos', False, 'Sobran.')]),
        dict(q='Si la idea principal está al principio, la estructura es…', o=[('analizante', True, 'Deductiva.'), ('sintetizante', False, 'Al final.'), ('encuadrada', False, 'Principio y final.'), ('cronológica', False, 'No.')]),
    ],
    trucos=['Subraya una sola idea por párrafo.', 'Escribe el resumen sin mirar el texto y luego comprueba.', 'Indica las líneas de cada parte en la estructura.'],
    errores=['Dar como tema una frase del texto.', 'Resumen más largo que el original o con opiniones.', 'Confundir estructura externa e interna.'],
    videos=[('SsrRWYWmItQ', 'Cómo encontrar el tema de un texto', 'lengualdia'), ('WIcJuvVSWHo', 'Cómo hacer un resumen', 'LenGuay')],
    mas=r'''<p>Practica con artículos de divulgación de la web de la Agencia SINC o del CSIC: formula el tema, señala la estructura y resume cada uno en cinco líneas.</p>''',
)
