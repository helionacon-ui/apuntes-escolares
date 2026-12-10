from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = tabla([('Cuerda', 'violines, violas, violonchelos, contrabajos', AC), ('Viento madera', 'flautas, oboes, clarinetes, fagotes', C6), ('Viento metal', 'trompas, trompetas', C3), ('Percusión', 'timbales', C4)],
               x2=135, size=13, label='La orquesta clásica')
    rows = [('Sinfonía', 'obra para orquesta en 4 movimientos', AC), ('Sonata', 'para uno o dos instrumentos, 3-4 movimientos', C2), ('Cuarteto de cuerda', '2 violines, viola y violonchelo', C3),
            ('Concierto', 'solista + orquesta, 3 movimientos', C4), ('Forma sonata', 'exposición (2 temas), desarrollo y reexposición', C5)]
    f2 = tabla(rows, x2=150, size=12.5, label='Formas del Clasicismo')
    return [('La orquesta', f1, 'Desaparece el bajo continuo y la orquesta se organiza por familias.'),
            ('Formas', f2, 'La forma sonata organiza el primer movimiento de muchas obras.')]


T = dict(
    n=9, id='clasicismo', titulo='El Clasicismo y la orquesta', bloque='Historia de la música', saberes=['A2', 'A3', 'C2'],
    objetivo='Reconocer los rasgos de la música del Clasicismo (melodías claras, equilibrio, forma sonata), la orquesta clásica y sus familias, las formas principales y las obras de Haydn, Mozart y Beethoven, y conocer las normas de comportamiento en un concierto.',
    flash=[
        'Clasicismo: 1750-1820 aprox.',
        'Melodías claras, frases simétricas, equilibrio.',
        'Formas: sinfonía, sonata, cuarteto, concierto.',
        'Haydn, Mozart y Beethoven (Viena).',
        'Orquesta: cuerda, madera, metal y percusión.',
    ],
    cero=[
        'Clásico aquí no significa «antiguo», sino una época concreta.',
        'Es la música del equilibrio y la claridad.',
        'Se empiezan a dar conciertos públicos con entrada.',
    ],
    fondo=[
        ('Rasgos', r'''<p>Tras el Barroco, la Ilustración busca la <b>razón, el orden y la claridad</b>. La música tiene <b>melodías sencillas</b> y fáciles de recordar, frases de igual longitud que se responden (pregunta-respuesta), acompañamientos ligeros y cambios de dinámica graduales (<i>crescendo</i>). Aparece el <b>piano</b>, que sustituye al clave, y desaparece el bajo continuo. Se organizan los primeros <b>conciertos públicos</b>.</p>'''),
        ('Formas y orquesta', r'''<p>La <b>sinfonía</b> (cuatro movimientos: rápido, lento, minueto y rápido) es la gran forma orquestal. La <b>sonata</b>, el <b>cuarteto de cuerda</b> y el <b>concierto</b> completan el panorama. El primer movimiento suele seguir la <b>forma sonata</b>: exposición de dos temas, desarrollo y reexposición. La <b>orquesta clásica</b> reúne cuerda, maderas a dos, trompas, trompetas y timbales.</p>'''),
        ('Compositores y normas de escucha', r'''<p><b>Joseph Haydn</b> (más de cien sinfonías, «padre» del cuarteto), <b>Wolfgang Amadeus Mozart</b> (óperas como <i>La flauta mágica</i>, conciertos para piano, el <i>Réquiem</i>) y <b>Ludwig van Beethoven</b>, que lleva el estilo hacia el Romanticismo (<i>Sinfonía n.º 9</i>, cuyo final es el «Himno de la alegría»). En España trabajaron Luigi Boccherini y el guitarrista Fernando Sor.</p>
<div class="box"><b>En un concierto</b> Llega con tiempo, silencia el móvil, no grabes si no está permitido y aplaude al final de la obra completa, no entre movimientos.</div>'''),
    ],
    reel='mu2-t9-clasicismo', sim=('orquesta', 'Explora la orquesta', 'Elige un instrumento de la orquesta: verás su familia, cómo produce el sonido y su registro, y podrás oír una nota aproximada.'),
    ejemplos=[
        dict(t='Sinfonía', enun='¿Qué orden de movimientos tiene una sinfonía clásica?',
             sol='<p>Contraste de tempo y carácter.</p><p class="sol-ok">Rápido (forma sonata), lento, minueto y rápido final.</p>'),
        dict(t='Familias', enun='Clasifica: oboe, trompa, viola, timbal, fagot.',
             sol='<p>Cómo se produce el sonido.</p><p class="sol-ok">Madera: oboe, fagot. Metal: trompa. Cuerda: viola. Percusión: timbal.</p>'),
        dict(t='Comparar', enun='Di dos diferencias entre la música barroca y la clásica.',
             sol='<p>Textura y acompañamiento.</p><p class="sol-ok">El Clasicismo abandona el bajo continuo y prefiere melodías claras con acompañamiento sencillo; cambia el clave por el piano.</p>'),
    ],
    test=[
        dict(q='¿Quién NO es un compositor del Clasicismo?', o=[
            ('Vivaldi', True, 'Es barroco.'),
            ('Mozart', False, 'Clasicismo.'),
            ('Haydn', False, 'Clasicismo.'),
            ('Beethoven', False, 'Clasicismo y paso al Romanticismo.')]),
        dict(q='Un cuarteto de cuerda está formado por…', o=[
            ('dos violines, viola y violonchelo', True, 'Formación clásica.'),
            ('cuatro guitarras', False, 'No.'),
            ('piano y tres violines', False, 'No.'),
            ('cuatro voces', False, 'Eso es un cuarteto vocal.')]),
        dict(q='La forma sonata tiene…', o=[
            ('exposición, desarrollo y reexposición', True, 'Tres secciones.'),
            ('estrofa y estribillo', False, 'Es la canción.'),
            ('solo una sección', False, 'No.'),
            ('recitativo y aria', False, 'Es de la ópera.')]),
        dict(q='En un concierto de música clásica se aplaude…', o=[
            ('al final de la obra completa', True, 'No entre movimientos.'),
            ('después de cada nota aguda', False, 'No.'),
            ('cuando quieras', False, 'Molesta al resto.'),
            ('nunca', False, 'Sí se aplaude.')]),
    ],
    trucos=['Clasicismo = claridad y equilibrio.', 'Sinfonía: rápido, lento, minueto, rápido.', 'Haydn, Mozart, Beethoven: los tres de Viena.'],
    errores=['Llamar «clásica» solo a esta época cuando se habla de toda la música culta.', 'Aplaudir entre movimientos.', 'Poner bajo continuo en una sinfonía de Mozart.'],
    videos=[('uxfdMTbC8aw', 'El Clasicismo en la música', 'Matías Mayordomo Marín')],
    mas=r'''<p>Escucha el primer movimiento de la <i>Pequeña serenata nocturna</i> de Mozart y levanta la mano cada vez que vuelva el tema inicial.</p>''',
)
