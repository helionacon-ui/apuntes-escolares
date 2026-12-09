from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Observar', ['una pregunta', 'concreta'], AC), ('Hipótesis', ['respuesta', 'comprobable'], C2), ('Experimento', ['una variable', 'cada vez'], C5),
                ('Datos', ['tablas', 'y gráficas'], C3), ('Conclusión', ['¿se cumple?', 'comunicar'], C6)], label='Etapas del método científico')
    rows = [('Independiente', 'la que cambio yo (horas de luz)', AC), ('Dependiente', 'la que mido (altura de la planta)', C2),
            ('Controladas', 'las que mantengo iguales (agua, tierra, maceta)', C5), ('Grupo control', 'el que no recibe el cambio, para comparar', C6)]
    f2 = tabla(rows, x2=120, size=12.5, label='Tipos de variables')
    return [('El método', f1, 'Un ciclo: las conclusiones abren nuevas preguntas.'),
            ('Variables', f2, 'Un experimento justo cambia solo una variable cada vez.')]


T = dict(
    n=1, id='metodo', titulo='El trabajo científico', bloque='Proyecto científico', saberes=['A1'],
    objetivo='Plantear preguntas investigables, formular hipótesis, identificar variables, diseñar un experimento controlado y presentar resultados con tablas y gráficas.',
    flash=[
        'Pregunta investigable: se puede responder con datos.',
        'Hipótesis: respuesta provisional que se puede poner a prueba.',
        'Variable independiente (la que cambio), dependiente (la que mido) y controladas.',
        'Grupo control para comparar; repetir para que el resultado sea fiable.',
        'Comunicar: tabla, gráfica, conclusión y fuentes fiables.',
    ],
    cero=[
        'La ciencia no es una lista de datos: es una forma de hacer preguntas y comprobarlas.',
        'Un buen experimento cambia una sola cosa y mide su efecto.',
        'Las conclusiones se comparten para que otras personas las revisen.',
    ],
    fondo=[
        ('De la pregunta a la hipótesis', r'''<p>Todo empieza con una observación: «las tomateras de un huerto de Torre-Pacheco crecen más en una parcela que en otra». Una <b>pregunta investigable</b> se puede responder midiendo: «¿influyen las horas de luz en la altura de la planta?». La <b>hipótesis</b> es una respuesta que podemos comprobar: «con más horas de luz, la planta crece más».</p>'''),
        ('El experimento controlado', r'''<p>Cambiamos solo la <b>variable independiente</b> (horas de luz) y medimos la <b>dependiente</b> (altura). Todo lo demás —agua, tierra, temperatura, tipo de semilla— son <b>variables controladas</b>. Un <b>grupo control</b> sirve de referencia. Usamos varias plantas en cada grupo y repetimos, porque una sola planta puede engañar.</p>'''),
        ('Analizar y comunicar', r'''<p>Los datos se ordenan en tablas y se representan en gráficas (la variable independiente en el eje horizontal). La conclusión dice si la hipótesis se confirma o se rechaza; rechazarla también es aprender. Al informar se citan fuentes fiables: artículos, organismos científicos, universidades.</p>
<div class="box trap"><b>Cuidado</b> Que dos cosas ocurran a la vez (correlación) no prueba que una cause la otra.</div>'''),
    ],
    reel='bg1e-t1-metodo', sim=('experimento', 'Diseña un experimento', 'Investiga cómo influye la luz en el crecimiento de plantas de pimiento: elige qué cambiar y qué controlar, y mira si tus conclusiones son válidas.'),
    ejemplos=[
        dict(t='Variables', enun='Quieres saber si la sal del agua de riego afecta a la germinación de semillas de lechuga. Identifica las variables.',
             sol='<p>Independiente: concentración de sal. Dependiente: porcentaje de semillas germinadas. Controladas: temperatura, luz, tipo y número de semillas, volumen de agua.</p><p class="sol-ok">Solo cambia la sal.</p>'),
        dict(t='Hipótesis', enun='¿Es una hipótesis válida «las plantas prefieren la música clásica»?',
             sol='<p>No tal como está: «prefieren» no se puede medir. Mejor: «las plantas expuestas a música crecen más en altura que las que están en silencio».</p><p class="sol-ok">Debe poder medirse.</p>'),
        dict(t='Fiabilidad', enun='Un compañero prueba un abono con una sola planta y concluye que funciona. ¿Qué le dirías?',
             sol='<p>Que necesita muchas plantas por grupo, un grupo control sin abono y repetir el experimento para descartar el azar.</p><p class="sol-ok">Muestra, control y réplica.</p>'),
    ],
    test=[
        dict(q='La variable que el investigador cambia a propósito es la…', o=[
            ('independiente', True, 'Se coloca en el eje X.'),
            ('dependiente', False, 'Es la que se mide.'),
            ('controlada', False, 'Se mantiene fija.'),
            ('aleatoria', False, 'No es un tipo de este esquema.')]),
        dict(q='El grupo control sirve para…', o=[
            ('comparar con el grupo experimental', True, 'Sin él no sabemos si el cambio se debe a la variable.'),
            ('obtener más datos', False, 'No es su función principal.'),
            ('confirmar siempre la hipótesis', False, 'No.'),
            ('cambiar varias variables', False, 'No.')]),
        dict(q='Si los datos no apoyan la hipótesis…', o=[
            ('se rechaza y se plantea otra', True, 'También es un resultado.'),
            ('se cambian los datos', False, '¡Eso es fraude!'),
            ('el experimento no vale', False, 'Vale igual.'),
            ('se repite hasta que salga', False, 'No.')]),
        dict(q='Una fuente fiable de información científica es…', o=[
            ('una publicación de una universidad', True, 'Revisada por expertos.'),
            ('un mensaje reenviado sin autor', False, 'No se puede comprobar.'),
            ('un anuncio', False, 'Busca vender.'),
            ('un comentario en una red social', False, 'No.')]),
    ],
    trucos=['Pregúntate: ¿qué cambio?, ¿qué mido?, ¿qué dejo igual?', 'Pon la variable independiente en el eje X.', 'Varios individuos y varias repeticiones.'],
    errores=['Cambiar dos variables a la vez.', 'Olvidar el grupo control.', 'Confundir correlación con causa.'],
    videos=[('t0gn-Xpo-pE', 'El método científico: teoría', 'Juan Sanmartin')],
    mas=r'''<p>Diseña un experimento casero con semillas de lenteja: cambia una sola variable (luz, agua o temperatura) y registra la altura cada día en una tabla.</p>''',
)
