from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('1. Leer', ['dos veces', 'subrayar'], AC), ('2. Tema', ['una frase', 'nominal'], C2), ('3. Ideas', ['principales y', 'secundarias'], C3),
                ('4. Estructura', ['partes y', 'relación'], C4), ('5. Resumen', ['propias palabras', '20-25 %'], C6)], label='Pasos para comprender un texto', bw=100, gap=26, h=72)
    rows = [('Tema', 'idea central en pocas palabras', AC), ('Resumen', 'ideas principales, sin opinión, sin copiar', C2), ('Estructura', 'introducción, desarrollo, conclusión', C3),
            ('Deductiva', 'la idea principal al principio', C4), ('Inductiva', 'la idea principal al final', C5), ('Encuadrada', 'al principio y al final', C6)]
    f2 = tabla(rows, x2=120, size=12.5, label='Conceptos para analizar un texto')
    return [('Del texto al resumen', f1, 'Comprender es un proceso: cada paso prepara el siguiente.'),
            ('Herramientas', f2, 'Saber dónde está la tesis ayuda a describir la estructura.')]


T = dict(
    n=2, id='comprension', titulo='Comprensión de textos: tema, estructura y resumen', bloque='Comunicación', saberes=['B2'],
    objetivo='Leer textos de distintos ámbitos, identificar el tema y las ideas principales, describir su estructura, resumirlos con palabras propias y valorar la fiabilidad de la fuente.',
    flash=[
        'Tema: frase breve, normalmente nominal, que dice de qué trata el texto.',
        'Resumen: ideas principales, con tus palabras, sin opiniones, un 20-25 % del original.',
        'Estructura deductiva, inductiva, encuadrada o paralela, según dónde esté la idea principal.',
        'Ideas principales: sin ellas el texto pierde el sentido; las secundarias las amplían.',
        'Comprueba la fuente: autor, fecha, medio y si otros medios lo confirman.',
    ],
    cero=[
        'Entender un texto no es solo saber qué dice cada frase, sino qué quiere decir en conjunto.',
        'El tema es la idea central; el resumen cuenta lo esencial.',
        'La estructura muestra cómo se organizan las ideas.',
    ],
    fondo=[
        ('El tema', r'''<p>El tema se expresa en una frase breve y precisa, mejor con un sustantivo abstracto: «La importancia de proteger el Mar Menor frente a la contaminación agrícola». No debe ser tan general que valga para cualquier texto («El medio ambiente») ni tan concreto que sea un detalle.</p>'''),
        ('Ideas y estructura', r'''<p>Cada párrafo suele tener una idea principal. Señálala y anota cómo se relaciona con las demás: causa, consecuencia, ejemplo, contraste. La <b>estructura externa</b> son los párrafos; la <b>interna</b>, cómo se agrupan las ideas: <b>deductiva</b> (tesis al principio), <b>inductiva</b> (al final), <b>encuadrada</b> (al principio y al final) o <b>paralela</b> (ideas al mismo nivel).</p>'''),
        ('El resumen', r'''<p>Un buen resumen es objetivo, breve (aproximadamente una cuarta parte), coherente y redactado con palabras propias, en tercera persona y con conectores. No incluye ejemplos ni datos secundarios y no empieza por «El texto habla de…».</p>'''),
        ('Leer con espíritu crítico', r'''<p>En internet circulan bulos. Antes de creer o compartir, pregúntate: ¿quién lo firma?, ¿cuándo se publicó?, ¿de qué medio es?, ¿lo cuentan otras fuentes fiables?, ¿el titular coincide con el contenido? Desconfía de los textos que buscan indignarte.</p>
<div class="box trap"><b>Cuidado</b> Resumir no es copiar frases sueltas del texto.</div>'''),
    ],
    reel='l4-t2-comprension', sim=('resumen', 'Taller de resumen', 'Escribe tu resumen del texto: verás su extensión respecto al original, si copias frases literales y si usas conectores.'),
    ejemplos=[
        dict(t='Tema', enun='Un artículo explica que las olas de calor en Murcia son más frecuentes, que afectan a la salud y que se deben adaptar ciudades y horarios. Propón el tema.',
             sol='<p>Debe recoger el problema y la propuesta.</p><p class="sol-ok">«El aumento de las olas de calor y la necesidad de adaptar las ciudades».</p>'),
        dict(t='Estructura', enun='Un texto presenta tres ejemplos de deportistas que fracasaron antes de triunfar y termina: «El fracaso es parte del éxito». ¿Qué estructura tiene?',
             sol='<p>Los ejemplos van primero y la idea principal al final.</p><p class="sol-ok">Inductiva.</p>'),
        dict(t='Fuente', enun='Ves en redes: «¡Prohibido ir a la playa en agosto!», sin firma ni enlace. ¿Qué haces?',
             sol='<p>Buscar la noticia en medios fiables y en la web oficial del ayuntamiento; si no aparece, no compartirla.</p><p class="sol-ok">Contrastar antes de compartir.</p>'),
    ],
    test=[
        dict(q='¿Qué formulación de tema es mejor?', o=[
            ('La influencia de las redes sociales en la autoestima adolescente', True, 'Precisa y nominal.'),
            ('Las redes sociales', False, 'Demasiado general.'),
            ('El texto habla de que Instagram es malo', False, 'Es una opinión y no es nominal.'),
            ('Un chico de 15 años que deja Instagram', False, 'Es un detalle.')]),
        dict(q='Un resumen debe…', o=[
            ('recoger las ideas principales con palabras propias', True, 'Objetivo y breve.'),
            ('incluir tu opinión', False, 'La opinión va en el comentario crítico.'),
            ('copiar las frases más importantes', False, 'Hay que reformular.'),
            ('ser tan largo como el texto', False, 'Un 20-25 %.')]),
        dict(q='Si la idea principal aparece al principio y se repite al final, la estructura es…', o=[
            ('encuadrada', True, 'Enmarca el desarrollo.'),
            ('deductiva', False, 'Solo al principio.'),
            ('inductiva', False, 'Solo al final.'),
            ('paralela', False, 'No hay idea central repetida.')]),
        dict(q='Un indicio de bulo es…', o=[
            ('no tener autor, fecha ni fuente', True, 'No se puede comprobar.'),
            ('estar publicado en un periódico conocido', False, 'Es un indicio de fiabilidad (aunque conviene contrastar).'),
            ('citar datos oficiales enlazados', False, 'Ayuda a comprobar.'),
            ('estar bien escrito', False, 'No basta, pero no es un indicio de bulo.')]),
    ],
    trucos=['Subraya en dos colores: ideas principales y secundarias.', 'Escribe al margen de cada párrafo una palabra clave.', 'Para el resumen, cierra el texto y escribe de memoria.'],
    errores=['Empezar el resumen con «El texto trata de…».', 'Dar como tema una frase del texto.', 'Mezclar resumen y opinión.'],
    videos=[('SsrRWYWmItQ', 'Cómo encontrar el tema de un texto', 'lengualdia'), ('WIcJuvVSWHo', 'Cómo hacer un resumen', 'LenGuay')],
    mas=r'''<p>Elige una noticia de un periódico regional y otra del mismo hecho en un medio nacional. Compara los titulares, los datos y el enfoque. ¿Cuál te parece más completa y por qué?</p>''',
)
