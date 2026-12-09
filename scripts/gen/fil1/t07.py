from svgs import *
from ._fig import tabla


def figs():
    rows = [('Test de Turing (1950)', 'si no distinguimos a la máquina de una persona conversando, ¿piensa?', AC), ('Habitación china (Searle)', 'manipular símbolos no es entender su significado', C2),
            ('IA débil', 'simula tareas inteligentes', C3), ('IA fuerte', 'tendría mente y comprensión reales', C4), ('Sesgos', 'los datos de entrenamiento reproducen prejuicios', C6)]
    f1 = tabla(rows, x2=170, size=12.5, label='Debates sobre inteligencia artificial')
    rows = [('Signo', 'significante + significado (Saussure)', AC), ('Lenguaje y pensamiento', '¿pensamos sin palabras? Wittgenstein: límites del lenguaje', C2), ('Actos de habla', 'decir es hacer: prometer, ordenar (Austin)', C3),
            ('Ética de la IA', 'transparencia, privacidad, responsabilidad', C4)]
    f2 = tabla(rows, x2=170, size=12.5, label='Lenguaje y ética digital')
    return [('IA', f1, '¿Simular comprender es comprender? La pregunta de Searle sigue abierta.'),
            ('Lenguaje', f2, '«Los límites de mi lenguaje son los límites de mi mundo» (Wittgenstein).')]


T = dict(
    n=7, id='ia', titulo='Lenguaje, mente e inteligencia artificial', bloque='La filosofía y el ser humano', saberes=['A3'],
    objetivo='Analizar la relación entre lenguaje y pensamiento, discutir si las máquinas pueden pensar (Turing, Searle) y valorar los problemas éticos de la inteligencia artificial.',
    flash=[
        'Test de Turing: criterio conductual de inteligencia.',
        'Habitación china (Searle): sintaxis no es semántica.',
        'IA débil (simula) frente a IA fuerte (tendría mente).',
        'Wittgenstein: el significado es el uso; límites del lenguaje.',
        'Ética de la IA: sesgos, privacidad, transparencia, responsabilidad.',
    ],
    cero=[
        'Los asistentes y chatbots responden como si entendieran: ¿entienden de verdad?',
        'El lenguaje no solo describe: también sirve para actuar (prometer, pedir).',
        'Las máquinas aprenden de datos humanos, con sus aciertos y prejuicios.',
    ],
    fondo=[
        ('Lenguaje y pensamiento', r'''<p>El lenguaje humano es <b>simbólico</b>, creativo (podemos decir frases nunca dichas) y permite hablar de lo ausente. Para Saussure, el signo une un significante (sonido) y un significado (concepto). Wittgenstein dijo primero que «los límites de mi lenguaje son los límites de mi mundo» y después que el significado de una palabra es su uso en un juego de lenguaje. Austin mostró que con palabras hacemos cosas: «Sí, quiero» casa a dos personas.</p>'''),
        ('¿Pueden pensar las máquinas?', r'''<p>Alan <b>Turing</b> propuso en 1950 sustituir la pregunta por un juego de imitación: si un juez no distingue a una máquina de una persona conversando por escrito, deberíamos atribuirle inteligencia. John <b>Searle</b> respondió con la <b>habitación china</b>: alguien que no sabe chino sigue un manual para responder mensajes en chino y parece entenderlo, pero no comprende nada. Manipular símbolos (sintaxis) no es entender su significado (semántica).</p>'''),
        ('La IA hoy', r'''<p>Los modelos de lenguaje actuales generan textos sorprendentes a partir de patrones estadísticos aprendidos de enormes cantidades de datos. Se discute si eso es comprensión, si podrían llegar a tener consciencia y cómo afectan al trabajo, la educación y la información.</p>'''),
        ('Ética de la IA', r'''<p>Problemas: <b>sesgos</b> (un sistema de selección de personal entrenado con datos históricos puede discriminar a mujeres o minorías), <b>privacidad</b> de los datos, <b>transparencia</b> (cajas negras), <b>responsabilidad</b> (¿quién responde si un coche autónomo atropella?), desinformación (vídeos falsos) y dependencia. La Unión Europea aprobó en 2024 un reglamento de IA que clasifica los sistemas según su riesgo.</p>
<div class="box trap"><b>Cuidado</b> Superar el test de Turing no prueba que una máquina sea consciente: solo que imita bien la conducta.</div>'''),
    ],
    reel='fi1-t7-ia', sim=('ia', '¿Piensa la máquina?', 'Recorre los argumentos a favor y en contra de que las máquinas piensen y vota en cada caso; después analiza dilemas de ética de la IA.'),
    ejemplos=[
        dict(t='Turing y Searle', enun='Un chatbot convence a un jurado de que es humano. ¿Qué diría Turing y qué Searle?',
             sol=r'''<p class="sol-ok">Turing: tendríamos razones para llamarlo inteligente. Searle: solo manipula símbolos; no entiende lo que dice.</p>'''),
        dict(t='Sesgos', enun='Un algoritmo de concesión de créditos rechaza más a quien vive en ciertos barrios. ¿Qué problema ético plantea?',
             sol=r'''<p>Discriminación indirecta: el barrio puede correlacionar con origen o nivel económico. Exige transparencia y revisión humana.</p><p class="sol-ok">Sesgo algorítmico y falta de equidad.</p>'''),
        dict(t='Actos de habla', enun='¿Qué hace quien dice «Te prometo que iré»?',
             sol=r'''<p class="sol-ok">No describe nada: realiza una promesa y adquiere un compromiso (acto de habla, Austin).</p>'''),
    ],
    test=[
        dict(q='El experimento de la habitación china es de…', o=[('Searle', True, '1980.'), ('Turing', False, 'Propuso el test.'), ('Wittgenstein', False, 'No.'), ('Descartes', False, 'No.')]),
        dict(q='La IA fuerte sostiene que una máquina…', o=[('podría tener mente real', True, 'Comprensión genuina.'), ('solo simula', False, 'IA débil.'), ('nunca funcionará', False, 'No.'), ('es peligrosa siempre', False, 'No.')]),
        dict(q='«El significado de una palabra es su uso» es de…', o=[('Wittgenstein', True, 'Segundo Wittgenstein.'), ('Saussure', False, 'No.'), ('Searle', False, 'No.'), ('Turing', False, 'No.')]),
        dict(q='Un sesgo algorítmico es…', o=[('una discriminación aprendida de los datos', True, 'Reproduce prejuicios.'), ('un error de cálculo', False, 'No necesariamente.'), ('un virus', False, 'No.'), ('una opinión del programador', False, 'No.')]),
    ],
    trucos=['Turing: conducta; Searle: comprensión.', 'Sintaxis ≠ semántica.', 'Pon un ejemplo actual de IA.'],
    errores=['Creer que los chatbots «saben» como las personas sin discutirlo.', 'Confundir IA débil y fuerte.', 'Ignorar los problemas éticos.'],
    videos=[('9Iej7j4kKfo','Test de Turing frente a la habitación china','El Pensador')],
    mas=r'''<p>Conversa con un asistente de IA y anota una respuesta brillante y otra absurda. ¿Qué te dicen sobre si comprende lo que dice?</p>''',
)
