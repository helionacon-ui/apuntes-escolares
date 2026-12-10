from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Pregunta', ['¿la luz hace', 'crecer más?'], AC), ('Hipótesis', ['creo que sí'], C2), ('Experimento', ['cambio solo', 'la luz'], C3), ('Datos', ['mido cada', 'día'], C4), ('Conclusión', ['¿tenía', 'razón?'], C6)],
               label='El método científico', bw=96, gap=18, h=78, size=13.5)
    rows = [('Lupa', 'ver cosas pequeñas', AC), ('Microscopio', 'ver células', C2), ('Termómetro', 'medir la temperatura', C3), ('Balanza', 'medir la masa', C4), ('Probeta', 'medir el volumen de líquidos', C5)]
    f2 = tabla(rows, x2=130, size=15, label='Instrumentos de laboratorio')
    return [('Cinco pasos', f1, 'Si la hipótesis no se cumple, no pasa nada: también has aprendido algo.'),
            ('Herramientas para investigar', f2, 'En el laboratorio, siempre con gafas cuando haga falta y con un adulto.')]


T = dict(
    n=1, id='ciencia', titulo='Investigar como los científicos', bloque='Cultura científica', saberes=['A1'],
    objetivo='Seguir los pasos del método científico, plantear una hipótesis, diseñar un experimento cambiando una sola variable, registrar datos y sacar conclusiones con seguridad.',
    flash=[
        'Pregunta → hipótesis → experimento → datos → conclusión.',
        'Cambia solo una cosa (la variable) cada vez.',
        'Grupo de control: el que no cambias, para comparar.',
        'Anota todo en una tabla o un gráfico.',
        'Seguridad: no probar, no oler de cerca, avisar a un adulto.',
    ],
    cero=[
        'Los científicos se hacen preguntas, igual que tú.',
        'Un experimento es una prueba preparada para responder una pregunta.',
        'Equivocarse es parte de la ciencia.',
    ],
    fondo=[
        ('El método científico', r'''<ol><li><b>Observa</b> y hazte una pregunta: ¿crecen más las plantas con más luz?</li><li>Escribe una <b>hipótesis</b>: una respuesta posible que puedas comprobar.</li><li>Diseña un <b>experimento</b>: varias macetas iguales, con la misma tierra y el mismo riego, pero con distinta luz.</li><li>Recoge <b>datos</b>: mide la altura cada día y anótala.</li><li>Saca una <b>conclusión</b>: ¿se cumple la hipótesis?</li></ol>'''),
        ('Variables y control', r'''<p>La <b>variable</b> es lo que cambias a propósito (la luz). Todo lo demás debe ser igual. Si cambias dos cosas a la vez, no sabrás cuál causó el resultado.</p>
<p>El <b>grupo de control</b> es el que dejas en condiciones normales, para comparar. Y conviene repetir el experimento con varias plantas, no con una sola.</p>
<div class="box trap"><b>Cuidado</b> Un solo dato no demuestra nada: repite y compara.</div>'''),
        ('Comunicar y trabajar seguros', r'''<p>Los resultados se comunican con tablas, gráficos y un pequeño informe. En el laboratorio: lee las instrucciones, no comas ni bebas, lávate las manos y avisa si algo se rompe.</p>
<p>En la Región de Murcia hay centros de investigación, como el Instituto Español de Oceanografía en San Pedro del Pinatar, que estudia el Mar Menor.</p>'''),
    ],
    reel='c5p-t1-ciencia', sim=('experimento', 'Diseña un experimento', 'Elige qué cambias, si hay grupo de control y cuántas plantas usas. Mira si el experimento es fiable.'),
    ejemplos=[
        dict(t='Hipótesis', enun='Pregunta: ¿se derrite antes el hielo con sal? Escribe una hipótesis.',
             sol='<p>Una respuesta que se pueda comprobar.</p><p class="sol-ok">«Creo que el hielo con sal se derrite antes que el hielo sin sal».</p>'),
        dict(t='Variable', enun='En el experimento del hielo, ¿qué es la variable y qué debe ser igual?',
             sol='<p>Lo que cambias y lo que mantienes.</p><p class="sol-ok">Variable: la sal. Iguales: tamaño del hielo, recipiente y temperatura.</p>'),
        dict(t='Conclusión', enun='El hielo con sal tardó 8 min y el otro 15 min. ¿Conclusión?',
             sol='<p>Compara los datos con la hipótesis.</p><p class="sol-ok">La sal hace que el hielo se derrita antes: la hipótesis se cumple.</p>'),
    ],
    test=[
        dict(q='Una hipótesis es…', o=[
            ('una respuesta posible que se puede comprobar', True, 'Luego el experimento dirá si es cierta.'),
            ('el resultado final', False, 'Eso es la conclusión.'),
            ('un instrumento', False, 'No.'),
            ('una opinión que no se comprueba', False, 'Tiene que poder comprobarse.')]),
        dict(q='En un buen experimento se cambia…', o=[
            ('una sola variable', True, 'Así sabes qué causa el resultado.'),
            ('todo a la vez', False, 'No sabrías qué ha influido.'),
            ('nada nunca', False, 'Algo hay que cambiar.'),
            ('solo el resultado', False, 'No.')]),
        dict(q='Para medir la masa se usa…', o=[
            ('una balanza', True, 'Mide en gramos o kilos.'),
            ('un termómetro', False, 'Mide temperatura.'),
            ('una lupa', False, 'Aumenta la imagen.'),
            ('una probeta', False, 'Mide volumen.')]),
        dict(q='El grupo de control sirve para…', o=[
            ('comparar con lo que no cambia', True, 'Es la referencia.'),
            ('controlar a los alumnos', False, 'No.'),
            ('hacer más rápido el experimento', False, 'No.'),
            ('cambiar dos variables', False, 'No.')]),
    ],
    trucos=['Escribe la hipótesis como «Creo que… porque…».', 'Haz una tabla antes de empezar a medir.'],
    errores=['Cambiar varias cosas a la vez.', 'Sacar conclusiones con un solo dato.', 'No anotar los resultados.'],
    videos=[('IbGtpup-1rE', 'El método científico: un experimento con chocolate', 'Smile and Learn - Español')],
    mas=r'''<p>Repite en casa el experimento de las plantas con lentejas en algodón. En ESO aprenderás a hacer gráficos de tus datos y a calcular medias.</p>''',
)
