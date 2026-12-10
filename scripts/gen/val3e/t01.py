from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Situación', ['¿qué pasa?', 'hechos'], AC), ('Valores', ['¿qué está', 'en juego?'], C2), ('Opciones', ['¿qué puedo', 'hacer?'], C3),
                ('Decisión', ['elijo y', 'respondo'], C6)], label='Cómo pensar una decisión moral', bw=104)
    rows = [('Ética', 'reflexión racional sobre cómo debemos actuar', AC), ('Moral', 'normas y costumbres que guían a un grupo', C2), ('Dignidad', 'valor de toda persona, que nunca es un medio', C3),
            ('Libertad', 'capacidad de elegir y de decidir', C4), ('Responsabilidad', 'responder de lo que hacemos', C5), ('Conciencia moral', 'la voz interior que juzga lo que hacemos', C6)]
    f2 = tabla(rows, x2=145, size=12.5, label='Conceptos básicos')
    return [('Pensar antes de actuar', f1, 'Un buen razonamiento moral separa los hechos, los valores en juego y las alternativas.'),
            ('El vocabulario de la ética', f2, 'Ética y moral se usan a veces como sinónimos, pero la ética reflexiona sobre la moral.')]


T = dict(
    n=1, id='etica', titulo='¿Qué es la ética?', bloque='Autoconocimiento y autonomía moral', saberes=['A1'],
    objetivo='Distinguir entre ética y moral, comprender las ideas de dignidad, libertad y responsabilidad y aplicar un método sencillo para razonar ante un dilema.',
    flash=[
        'Moral: normas y valores que guían la conducta de un grupo.',
        'Ética: reflexión racional sobre esas normas: ¿por qué es bueno?',
        'Dignidad: toda persona tiene valor en sí misma.',
        'Libertad y responsabilidad van juntas.',
        'Dilema moral: situación en la que dos valores chocan.',
    ],
    cero=[
        'Cada día tomas decisiones que afectan a otros.',
        'No todo lo que es legal es justo, ni todo lo que se hace es correcto.',
        'Pensar antes de actuar es el primer paso de la ética.',
    ],
    fondo=[
        ('Ética y moral', r'''<p>La <b>moral</b> es el conjunto de normas, costumbres y valores que una sociedad o una persona considera correctos. La <b>ética</b> es la parte de la filosofía que se pregunta por qué esas normas son buenas o malas y busca razones que cualquiera pueda entender. Los animales actúan por instinto; los seres humanos podemos <b>elegir</b> y dar razones.</p>'''),
        ('Dignidad, libertad y responsabilidad', r'''<p>Todas las personas tienen <b>dignidad</b>: un valor que no depende de su dinero, su origen o sus capacidades. Por eso nadie puede ser usado solo como un instrumento. Somos <b>libres</b> porque podemos decidir, aunque estemos condicionados por la familia, la cultura o la presión del grupo. Y la libertad trae <b>responsabilidad</b>: responder de las consecuencias de nuestros actos.</p>'''),
        ('Razonar un dilema', r'''<p>Ante un dilema (por ejemplo, contar o no a un profesor que un compañero copia), conviene: 1) aclarar los <b>hechos</b>; 2) identificar los <b>valores</b> en conflicto (lealtad, justicia, honestidad); 3) pensar las <b>alternativas</b> y sus consecuencias para todos; 4) <b>decidir</b> y estar dispuesto a explicarlo. Ponerse en el lugar del otro ayuda mucho.</p>
<div class="box trap"><b>Cuidado</b> «Todo el mundo lo hace» no es un argumento ético.</div>'''),
    ],
    reel='val3-t1-etica', sim=('dilema', 'Analiza un dilema', 'Elige un dilema, señala los valores en juego y compara las consecuencias de cada opción.'),
    ejemplos=[
        dict(t='Distinguir', enun='¿Es lo mismo que algo sea legal que que sea ético? Pon un ejemplo.',
             sol='<p>Ley y ética pueden no coincidir.</p><p class="sol-ok">No. Reírse de alguien en el patio no es ilegal, pero vulnera su dignidad. Y en otras épocas fueron legales la esclavitud o negar el voto a las mujeres.</p>'),
        dict(t='Dignidad', enun='Explica con tus palabras por qué una persona nunca debe ser tratada «solo como un medio».',
             sol='<p>Piensa en el valor de cada persona.</p><p class="sol-ok">Porque tiene valor en sí misma: usarla solo para conseguir algo (aprovecharse de ella) la trata como una cosa.</p>'),
        dict(t='Dilema', enun='Tu mejor amigo te pide que le pases las respuestas de un examen. ¿Qué valores chocan?',
             sol='<p>Separa los valores.</p><p class="sol-ok">Lealtad y amistad frente a honestidad y justicia con el resto de la clase. Una alternativa: ayudarle a estudiar antes.</p>'),
    ],
    test=[
        dict(q='La ética es…', o=[
            ('la reflexión racional sobre la moral', True, 'Busca razones.'),
            ('un conjunto de leyes del Estado', False, 'Eso es el derecho.'),
            ('una costumbre', False, 'Eso es la moral.'),
            ('una religión', False, 'No.')]),
        dict(q='La dignidad de una persona depende de…', o=[
            ('nada: toda persona la tiene', True, 'Es igual para todos.'),
            ('su dinero', False, 'No.'),
            ('sus notas', False, 'No.'),
            ('su país', False, 'No.')]),
        dict(q='Un dilema moral es…', o=[
            ('una situación en la que chocan dos valores', True, 'Cualquier opción tiene un coste.'),
            ('una pregunta de examen', False, 'No.'),
            ('una norma de tráfico', False, 'No.'),
            ('una emoción', False, 'No.')]),
        dict(q='La responsabilidad consiste en…', o=[
            ('responder de lo que hacemos', True, 'Libertad y responsabilidad van juntas.'),
            ('obedecer siempre', False, 'No basta.'),
            ('no equivocarse nunca', False, 'Todos nos equivocamos.'),
            ('hacer lo que hace el grupo', False, 'No.')]),
    ],
    trucos=['Hechos → valores → opciones → decisión.', 'Pregúntate: ¿y si todos hicieran lo mismo?', 'Ponte en el lugar de cada afectado.'],
    errores=['Confundir lo legal con lo justo.', 'Decidir por presión del grupo.', 'Pensar que la libertad es hacer lo que me apetece sin consecuencias.'],
    videos=[('HUwUj96j-wA', '¿Qué es la ética? Explicación fácil', 'En Minutos • Educación')],
    mas=r'''<p>Durante una semana, apunta una decisión diaria en la que haya un valor en juego (ayudar, decir la verdad, compartir). Al final, escribe qué te guió en cada caso.</p>''',
)
