from svgs import *
from ._fig import tabla


def figs():
    rows = [('Racionalismo', 'la razón es la fuente del conocimiento cierto (Descartes)', AC), ('Empirismo', 'todo conocimiento viene de la experiencia (Locke, Hume)', C2),
            ('Kant', 'síntesis: la experiencia aporta el contenido; la razón, la forma', C3), ('Escepticismo', 'no se puede alcanzar un conocimiento seguro', C4), ('Dogmatismo', 'confianza total en poder conocer', C6)]
    f1 = tabla(rows, x2=120, size=12.5, label='Posiciones sobre el origen y los límites del conocimiento')
    rows = [('Correspondencia', 'verdad = adecuación con los hechos', AC), ('Coherencia', 'verdad = encaja con el resto de creencias', C2), ('Pragmatista', 'verdad = lo que funciona y se comprueba útil', C3),
            ('Consenso', 'verdad = acuerdo racional de una comunidad ideal', C4), ('Saber', 'creencia verdadera y justificada (Platón)', C6)]
    f2 = tabla(rows, x2=130, size=12.5, label='Teorías de la verdad')
    return [('Origen del conocimiento', f1, 'Kant: «los pensamientos sin contenido son vacíos; las intuiciones sin conceptos, ciegas».'),
            ('La verdad', f2, 'Cada teoría destaca un aspecto: hechos, coherencia, utilidad o diálogo.')]


T = dict(
    n=3, id='conocimiento', titulo='El conocimiento y la verdad', bloque='Conocimiento y realidad', saberes=['B2'],
    objetivo='Analizar qué es conocer, comparar racionalismo, empirismo y la síntesis kantiana, valorar el escepticismo y explicar las principales teorías de la verdad, aplicándolas a la posverdad y la desinformación.',
    flash=[
        'Conocer = creencia verdadera y justificada.',
        'Racionalismo (Descartes): ideas innatas y razón; «pienso, luego existo».',
        'Empirismo (Hume): todo viene de impresiones sensibles.',
        'Kant: el conocimiento empieza con la experiencia, pero no todo procede de ella.',
        'Posverdad: las emociones pesan más que los hechos en la opinión pública.',
    ],
    cero=[
        'Saber algo es más que creerlo: hay que tener razones.',
        'Nuestros sentidos a veces nos engañan (ilusiones ópticas).',
        'Comprobar las fuentes es la mejor defensa ante los bulos.',
    ],
    fondo=[
        ('¿Qué es conocer?', r'''<p>Desde Platón, conocer es tener una <b>creencia verdadera y justificada</b>: no basta con acertar por casualidad. Distinguimos grados: ignorancia, opinión (doxa), creencia justificada y certeza. Edmund Gettier mostró casos en que se cumplen las tres condiciones y aun así no parece haber conocimiento, lo que reabrió el debate.</p>'''),
        ('Racionalismo y empirismo', r'''<p><b>Descartes</b> buscó una verdad indudable mediante la duda metódica: aunque dude de todo, no puedo dudar de que dudo; <i>cogito, ergo sum</i>. La razón posee ideas claras y distintas. Los <b>empiristas</b> (Locke, Hume) sostienen que la mente es una «tabla rasa» y que todas las ideas proceden de la experiencia. <b>Hume</b> llegó a dudar de la causalidad: solo vemos que unas cosas siguen a otras, por costumbre esperamos que se repita.</p>'''),
        ('La síntesis de Kant', r'''<p>Kant sostiene que la experiencia aporta los datos, pero nuestra mente los ordena con formas propias (espacio, tiempo, categorías como la causalidad). Por eso conocemos los <b>fenómenos</b> (las cosas tal como se nos aparecen), no la <b>cosa en sí</b>. Fija así los límites del conocimiento.</p>'''),
        ('Verdad y posverdad', r'''<p>La verdad como <b>correspondencia</b> es la intuición común: «la nieve es blanca» es verdad si la nieve es blanca. Otras teorías la entienden como coherencia, utilidad o consenso. En la era digital, los <b>bulos</b> y las cámaras de eco (vemos solo lo que confirma lo que ya pensamos) amenazan el conocimiento compartido. Contrastar fuentes, buscar el origen de un dato y desconfiar de lo que nos indigna demasiado son hábitos filosóficos útiles.</p>
<div class="box trap"><b>Cuidado</b> El escepticismo radical se contradice si afirma con certeza que nada es cierto.</div>'''),
    ],
    reel='fi1-t3-conocimiento', sim=('conocimiento', '¿Racionalista o empirista?', 'Lee cada afirmación y clasifícala; después explora las teorías de la verdad con ejemplos.'),
    ejemplos=[
        dict(t='Clasificar posiciones', enun='¿Qué posición defiende? «Un ciego de nacimiento no puede tener la idea de color rojo.»',
             sol=r'''<p>Sin la impresión sensible no hay idea: tesis empirista.</p><p class="sol-ok">Empirismo (Hume, Locke).</p>'''),
        dict(t='La duda metódica', enun='¿Por qué Descartes duda incluso de las matemáticas?',
             sol=r'''<p>Imagina un genio maligno que podría engañarle incluso en lo más evidente. Busca algo que resista cualquier duda posible.</p><p class="sol-ok">El cogito resiste: para ser engañado hay que existir.</p>'''),
        dict(t='Verdad y bulos', enun='Un mensaje en redes dice que un alimento cura el cáncer y que «lo comparten miles de médicos». ¿Qué harías desde la teoría de la verdad como correspondencia?',
             sol=r'''<p>Buscar si hay estudios publicados que lo comprueben, quién lo afirma realmente y si las fuentes oficiales lo respaldan. Que muchos lo compartan no lo hace verdadero (falacia ad populum).</p><p class="sol-ok">Contrastar con los hechos y las fuentes fiables.</p>'''),
    ],
    test=[
        dict(q='«Pienso, luego existo» es de…', o=[('Descartes', True, 'Cogito.'), ('Hume', False, 'Empirista.'), ('Kant', False, 'No.'), ('Platón', False, 'No.')]),
        dict(q='Para el empirismo, la mente al nacer es…', o=[('una tabla rasa', True, 'Locke.'), ('llena de ideas innatas', False, 'Racionalismo.'), ('inexistente', False, 'No.'), ('divina', False, 'No.')]),
        dict(q='Para Kant solo conocemos…', o=[('los fenómenos', True, 'No la cosa en sí.'), ('la cosa en sí', False, 'Incognoscible.'), ('las ideas innatas', False, 'No.'), ('nada', False, 'No es escéptico.')]),
        dict(q='La verdad como correspondencia dice que una afirmación es verdadera si…', o=[('se ajusta a los hechos', True, 'Adecuación.'), ('es útil', False, 'Pragmatismo.'), ('la acepta la mayoría', False, 'No.'), ('es coherente', False, 'Coherencia.')]),
    ],
    trucos=['Racionalismo = razón; empirismo = experiencia; Kant = las dos.', 'Pon un ejemplo cotidiano de cada teoría.', 'Relaciona el tema con la desinformación actual.'],
    errores=['Decir que Kant es empirista.', 'Confundir creencia y conocimiento.', 'Creer que el escepticismo niega la existencia del mundo.'],
    videos=[('eONne3dbOfQ', 'El origen del conocimiento: racionalismo, empirismo, intelectualismo y apriorismo', 'Daniel Otero')],
    mas=r'''<p>Aplica la duda metódica a una noticia que te haya llegado por redes: ¿qué podrías comprobar y qué tienes que creer por confianza en la fuente?</p>''',
)
