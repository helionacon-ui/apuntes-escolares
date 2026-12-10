from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Pregunta', ['¿qué quiero', 'saber?'], AC), ('Predicción', ['¿qué creo', 'que pasará?'], C2), ('Experimento', ['probar', 'y observar'], C3), ('Conclusión', ['¿acerté?', 'lo cuento'], C6)], label='Cómo investigan los científicos', bw=112, gap=20, h=78, size=13.5)
    rows = [('Lupa', 'ver cosas pequeñas', AC), ('Termómetro', 'medir la temperatura', C2), ('Regla y cinta', 'medir longitudes', C3), ('Balanza', 'medir la masa', C4), ('Cuaderno', 'anotar lo que observo', C6)]
    f2 = tabla(rows, x2=130, size=15, label='Instrumentos')
    return [('Los pasos de una investigación', f1, 'Si cambias solo una cosa cada vez, sabrás qué la ha provocado.'),
            ('Herramientas de la ciencia', f2, 'Anota siempre lo que mides, con su unidad.')]


T = dict(
    n=1, id='ciencia', titulo='Investigar como los científicos', bloque='Cultura científica', saberes=['A1'],
    objetivo='Seguir los pasos de una investigación sencilla: hacer una pregunta, una predicción, un experimento con una sola variable, anotar los resultados y sacar una conclusión, usando instrumentos con seguridad.',
    flash=[
        'Pregunta → predicción → experimento → conclusión.',
        'Cambia solo una cosa cada vez.',
        'Anota lo que observas y lo que mides.',
        'Lupa, termómetro, regla y balanza.',
        'Seguridad: con un adulto y sin probar nada.',
    ],
    cero=[
        '¿Germinan antes las lentejas con luz o a oscuras? ¡Se puede averiguar!',
        'Una predicción es lo que crees que pasará antes de probarlo.',
        'Equivocarse en una predicción también es aprender.',
    ],
    fondo=[
        ('El método científico', r'''<p>Los científicos <b>observan</b> y se hacen <b>preguntas</b>. Luego hacen una <b>predicción</b> («creo que las plantas con luz crecerán más»), preparan un <b>experimento</b> para comprobarlo, <b>anotan</b> los resultados en una tabla y sacan una <b>conclusión</b>.</p>'''),
        ('Un experimento justo', r'''<p>Para que un experimento sea justo, solo cambiamos <b>una cosa</b> (por ejemplo, la luz) y dejamos todo lo demás igual (el agua, la tierra, la maceta). Y lo repetimos con varias plantas, por si una falla.</p>'''),
        ('Seguridad', r'''<p>En el laboratorio de clase: no tocar ni probar sustancias, usar gafas si lo dice el profesorado, lavarse las manos al acabar y recoger el material.</p>
<div class="box tip"><b>Idea</b> Lleva un «cuaderno de científico» con fecha, dibujos y medidas.</div>'''),
    ],
    reel='c3p-t1-ciencia', sim=('experimento', 'Diseña un experimento', 'Elige qué cambias, si hay grupo de comparación y cuántas plantas usas, y mira si tu experimento es justo.'),
    ejemplos=[
        dict(t='Predicción', enun='Vas a poner un cubito al sol y otro a la sombra. Escribe una predicción.',
             sol='<p>Lo que crees que pasará.</p><p class="sol-ok">Creo que el cubito del sol se derretirá antes.</p>'),
        dict(t='Experimento justo', enun='Quieres saber si las semillas necesitan agua. ¿Qué cambias y qué dejas igual?',
             sol='<p>Una sola variable.</p><p class="sol-ok">Cambio el agua (unas con agua, otras sin ella) y dejo igual la luz, la tierra y el tipo de semilla.</p>'),
        dict(t='Instrumento', enun='¿Con qué medirías cuánto crece una planta?',
             sol='<p>Longitud.</p><p class="sol-ok">Con una regla, anotando los centímetros cada día.</p>'),
    ],
    test=[
        dict(q='Lo que crees que pasará antes del experimento es…', o=[
            ('la predicción', True, 'O hipótesis.'),
            ('la conclusión', False, 'Va al final.'),
            ('el resultado', False, 'Se obtiene después.'),
            ('el instrumento', False, 'No.')]),
        dict(q='En un experimento justo cambiamos…', o=[
            ('una sola cosa', True, 'Así sabemos la causa.'),
            ('todo a la vez', False, 'No sabríamos qué ha influido.'),
            ('nada', False, 'No investigaríamos nada.'),
            ('solo el cuaderno', False, 'No.')]),
        dict(q='Para medir la temperatura usamos…', o=[
            ('un termómetro', True, 'En grados.'),
            ('una lupa', False, 'Aumenta el tamaño.'),
            ('una balanza', False, 'Mide la masa.'),
            ('una regla', False, 'Mide longitudes.')]),
        dict(q='En el laboratorio de clase nunca debemos…', o=[
            ('probar las sustancias', True, 'Pueden ser peligrosas.'),
            ('lavarnos las manos', False, 'Eso sí.'),
            ('anotar resultados', False, 'Eso sí.'),
            ('recoger el material', False, 'Eso sí.')]),
    ],
    trucos=['Una sola cosa cambia; todo lo demás, igual.', 'Lo que no se apunta, se olvida.'],
    errores=['Cambiar varias cosas a la vez.', 'No anotar las medidas.', 'Pensar que una predicción fallida es un fracaso.'],
    videos=[('IbGtpup-1rE', 'El método científico: un experimento con chocolate', 'Smile and Learn - Español')],
    mas=r'''<p>Germina lentejas en dos vasos con algodón, uno con luz y otro en un armario, y anota cada día lo que ves.</p>''',
)
