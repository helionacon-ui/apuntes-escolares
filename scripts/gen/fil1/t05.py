from svgs import *
from ._fig import tabla


def figs():
    rows = [('Platón', 'dos mundos: sensible (sombras, cambio) e inteligible (Ideas eternas)', AC), ('Aristóteles', 'un solo mundo: sustancias de materia y forma', C2),
            ('Materialismo', 'solo existe la materia (Demócrito, Marx)', C3), ('Idealismo', 'la realidad depende de la mente o del espíritu (Berkeley, Hegel)', C4), ('Dualismo', 'materia y espíritu (Descartes)', C6)]
    f1 = tabla(rows, x2=120, size=12.5, label='Grandes respuestas a «¿qué es lo real?»')
    rows = [('Determinismo', 'todo tiene una causa: la libertad sería ilusión', AC), ('Libertarismo', 'somos libres: podemos elegir de otro modo', C2), ('Compatibilismo', 'libre = actuar según tus deseos sin coacción', C3),
            ('Teísmo / ateísmo / agnosticismo', 'Dios existe / no existe / no se puede saber', C4), ('Vía cosmológica', 'todo tiene causa → causa primera (Tomás de Aquino)', C6)]
    f2 = tabla(rows, x2=210, size=12.5, label='Libertad y el problema de Dios')
    return [('Realidad', f1, 'En la alegoría de la caverna, las sombras son la apariencia y el sol, el Bien.'),
            ('Libertad y Dios', f2, 'Dos de las preguntas más antiguas de la metafísica.')]


T = dict(
    n=5, id='metafisica', titulo='Metafísica: realidad, libertad y Dios', bloque='Conocimiento y realidad', saberes=['B4'],
    objetivo='Plantear las preguntas de la metafísica, comparar las concepciones de la realidad de Platón y Aristóteles, materialismo e idealismo, y analizar los problemas de la libertad y de la existencia de Dios.',
    flash=[
        'Metafísica: estudio de la realidad en cuanto tal, más allá de lo físico.',
        'Platón: mundo sensible / mundo de las Ideas; alegoría de la caverna.',
        'Aristóteles: sustancia = materia + forma; acto y potencia.',
        'Determinismo frente a libertad; compatibilismo como término medio.',
        'Argumentos sobre Dios: ontológico, cosmológico, del diseño; problema del mal.',
    ],
    cero=[
        '¿Es real lo que vemos o podría ser un sueño o una simulación?',
        '¿Elegimos libremente o todo está determinado?',
        'La filosofía examina los argumentos a favor y en contra de la existencia de Dios.',
    ],
    fondo=[
        ('Apariencia y realidad', r'''<p>En la <b>alegoría de la caverna</b>, Platón imagina prisioneros que solo ven sombras proyectadas en una pared y las toman por la realidad. Uno se libera, sale y descubre el mundo exterior iluminado por el sol. Para Platón, lo que percibimos es cambiante y engañoso; lo verdaderamente real son las <b>Ideas</b>, eternas e inmutables, que solo la razón alcanza. <b>Aristóteles</b> rechaza los dos mundos: las formas están en las cosas, y todo cambio es paso de la <b>potencia</b> al <b>acto</b> (la semilla es árbol en potencia).</p>'''),
        ('Materialismo e idealismo', r'''<p>El <b>materialismo</b> afirma que todo es materia en movimiento: Demócrito ya hablaba de átomos; hoy, muchos científicos y filósofos defienden un naturalismo. El <b>idealismo</b> sostiene que la realidad es mental o espiritual (Berkeley: «ser es ser percibido»). Las películas sobre realidades simuladas reactualizan estas dudas.</p>'''),
        ('Libertad y determinismo', r'''<p>Si cada suceso tiene una causa (física, genética, social), ¿somos realmente libres? El <b>determinismo</b> lo niega; el <b>libertarismo</b> afirma que podemos iniciar acciones; el <b>compatibilismo</b> sostiene que somos libres cuando actuamos según nuestra voluntad sin coacción, aunque esta tenga causas. La cuestión importa para la responsabilidad moral y jurídica.</p>'''),
        ('El problema de Dios', r'''<p>Argumentos clásicos: el <b>ontológico</b> (san Anselmo: el ser mayor que el cual nada puede pensarse debe existir), el <b>cosmológico</b> (Tomás de Aquino: debe haber una causa primera) y el del <b>diseño</b> (el orden del mundo exige un diseñador). Objeciones: Kant critica el ontológico; Darwin explica el orden sin diseñador; el <b>problema del mal</b> pregunta cómo un Dios bueno y omnipotente permite el sufrimiento. Posturas: teísmo, ateísmo, agnosticismo.</p>
<div class="box trap"><b>Cuidado</b> La metafísica no estudia lo «paranormal»: estudia los rasgos más generales de la realidad.</div>'''),
    ],
    reel='fi1-t5-metafisica', sim=('caverna', 'La caverna de Platón', 'Avanza por las etapas de la alegoría: verás qué ve el prisionero en cada momento y qué grado de conocimiento representa.'),
    ejemplos=[
        dict(t='Interpretar la caverna', enun='¿Qué representan las sombras, el fuego y el sol en la alegoría de la caverna?',
             sol=r'''<p class="sol-ok">Sombras: las apariencias y opiniones; fuego: el sol del mundo sensible; sol exterior: la Idea de Bien, que hace posible conocer las demás Ideas.</p>'''),
        dict(t='Libertad', enun='Si un juez considera que un delito fue causado por la infancia del acusado, ¿qué posición filosófica está teniendo en cuenta?',
             sol=r'''<p>Reconoce causas que limitan la libertad: un determinismo social, aunque los tribunales suelen asumir un compatibilismo (responsabilidad atenuada, no eliminada).</p><p class="sol-ok">Tensión entre determinismo y responsabilidad.</p>'''),
        dict(t='Argumento sobre Dios', enun='Formula el problema del mal en tres premisas.',
             sol=r'''<p class="sol-ok">Si Dios es omnipotente, puede evitar el mal; si es bueno, quiere evitarlo; pero el mal existe. Luego, o no es omnipotente, o no es bueno, o no existe.</p>'''),
    ],
    test=[
        dict(q='Para Platón, lo verdaderamente real son…', o=[('las Ideas', True, 'Mundo inteligible.'), ('las cosas sensibles', False, 'Son copias.'), ('los átomos', False, 'Demócrito.'), ('las sombras', False, 'Apariencia.')]),
        dict(q='«Acto y potencia» son conceptos de…', o=[('Aristóteles', True, 'Explican el cambio.'), ('Platón', False, 'No.'), ('Descartes', False, 'No.'), ('Hume', False, 'No.')]),
        dict(q='El compatibilismo sostiene que…', o=[('libertad y causalidad pueden convivir', True, 'Libre = sin coacción.'), ('no hay libertad', False, 'Determinismo duro.'), ('todo es azar', False, 'No.'), ('Dios lo decide todo', False, 'No.')]),
        dict(q='La vía de la causa primera es un argumento…', o=[('cosmológico', True, 'Tomás de Aquino.'), ('ontológico', False, 'Anselmo.'), ('moral', False, 'No.'), ('del mal', False, 'No.')]),
    ],
    trucos=['Platón: dos mundos; Aristóteles: uno.', 'Explica cada posición con un ejemplo.', 'En Dios: argumento + objeción.'],
    errores=['Decir que Aristóteles cree en el mundo de las Ideas.', 'Confundir agnosticismo y ateísmo.', 'Pensar que determinismo = destino mágico.'],
    videos=[('c0jcnkMUXaQ', 'La explicación metafísica (1.ª parte)', 'Leyendo Historia de la Filosofía')],
    mas=r'''<p>Compara la alegoría de la caverna con una película sobre realidades simuladas. ¿Qué papel tiene en ambas quien descubre la verdad y vuelve a contarla?</p>''',
)
