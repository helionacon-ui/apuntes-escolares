from svgs import *
from ._fig import tabla


def figs():
    W, H = 440, 150
    b = ''
    for k in range(8):
        x = 40 + k * 50
        b += f'<circle cx="{x}" cy="60" r="{16 if k in (0, 4) else 11}" fill="{AC if k in (0, 4) else C3}" opacity="{.9 if k in (0, 4) else .55}"/>'
        b += txt(x, 64, str(k + 1), '#fff' if k in (0, 4) else FG, 13, 'middle', True)
    b += txt(220, 110, 'Una frase musical de 8 tiempos: los tiempos 1 y 5 suelen ser los más marcados', MU, 11.5, 'middle')
    b += txt(220, 132, 'bpm = pulsos por minuto · 120 bpm = 2 pulsos por segundo', MU, 11.5, 'middle')
    f1 = svg(W, H, b, 'Contar en ochos')
    rows = [('Cuerpo', 'qué partes se mueven, posturas, gestos', AC), ('Espacio', 'niveles (alto, medio, bajo), direcciones, trayectorias', C2),
            ('Tiempo', 'ritmo, velocidad, pausas, acentos', C3), ('Energía', 'movimientos fuertes o suaves, rápidos o lentos', C4),
            ('Relación', 'con otros: espejo, canon, unísono, pregunta-respuesta', C5), ('Expresión', 'comunicar emociones e ideas sin palabras', C6)]
    f2 = tabla(rows, x2=110, size=12, label='Elementos de la expresión corporal')
    return [('Ritmo', f1, 'Contar en ochos permite coordinar coreografías en grupo con casi cualquier música popular.'),
            ('Elementos', f2, 'Combinando estos elementos se crean composiciones expresivas originales.')]


T = dict(
    n=10, id='expresion', titulo='Expresión corporal, ritmo y danza', bloque='Cultura motriz', saberes=['E1', 'D1'],
    objetivo='Utilizar el cuerpo como medio de expresión y comunicación, ajustar el movimiento a estructuras rítmicas, crear y representar en grupo composiciones coreográficas y valorar las danzas como patrimonio cultural, incluidas las tradicionales de la Región de Murcia.',
    flash=[
        'Elementos: cuerpo, espacio, tiempo, energía y relación.',
        'Ritmo: pulso, acento, compás; contar en frases de 8 tiempos.',
        'Recursos coreográficos: unísono, canon, espejo, pregunta-respuesta.',
        'Técnicas: mimo, improvisación, acrosport, danzas del mundo.',
        'Danzas tradicionales de Murcia: jotas, malagueñas, parrandas.',
    ],
    cero=[
        'Con el cuerpo también se habla.',
        'Moverse al ritmo de la música es una habilidad que se entrena.',
        'Bailar en grupo une, divierte y es muy buen ejercicio.',
    ],
    fondo=[
        ('El cuerpo que comunica', r'''<p>La <b>expresión corporal</b> usa gestos, posturas, miradas y movimientos para comunicar emociones e ideas. Sus elementos son el <b>cuerpo</b> (qué se mueve), el <b>espacio</b> (niveles alto, medio y bajo; direcciones; trayectorias), el <b>tiempo</b> (velocidad, ritmo, pausas), la <b>energía</b> (fuerte o suave, brusca o continua) y la <b>relación</b> con los demás. Técnicas como el <b>mimo</b>, la <b>improvisación</b> o el <b>teatro de sombras</b> desarrollan la creatividad y la confianza.</p>'''),
        ('Ritmo y música', r'''<p>El <b>pulso</b> es el latido regular de la música; el <b>acento</b>, los pulsos más marcados; el <b>tempo</b> se mide en pulsos por minuto (<b>bpm</b>). En la mayoría de la música popular se cuenta en <b>frases de ocho tiempos</b>, lo que facilita montar coreografías: cada bloque de movimiento ocupa uno o varios «ochos». Para empezar, marca el pulso con palmas o pasos y después añade movimientos de brazos y desplazamientos.</p>'''),
        ('Crear una coreografía', r'''<p>Pasos: 1) elegir la música y la idea; 2) dividirla en frases de 8; 3) crear bloques de movimientos; 4) usar <b>recursos</b> como el <b>unísono</b> (todos a la vez), el <b>canon</b> (uno detrás de otro, con desfase), el <b>espejo</b>, la <b>pregunta-respuesta</b> y los cambios de <b>formación</b> (filas, círculo, diagonal); 5) ensayar y pulir. El <b>acrosport</b> añade figuras humanas (pirámides) con normas de seguridad estrictas: base estable, ágil ligero, ayudantes y montaje y desmontaje controlados.</p>
<div class="box trap"><b>Cuidado</b> En acrosport, nunca se apoya el peso sobre la zona lumbar de la base ni sobre articulaciones: siempre sobre hombros y caderas.</div>'''),
        ('Danza y patrimonio', r'''<p>Las danzas son parte de la cultura de cada pueblo: desde danzas del mundo (sirtaki, danzas africanas, bailes latinos) hasta las tradicionales de la Región de Murcia, como las <b>jotas</b>, <b>malagueñas</b> y <b>parrandas</b> que acompañan las fiestas de muchos municipios y que mantienen grupos de coros y danzas. Bailar es también una excelente actividad física: mejora la resistencia, la coordinación y el equilibrio.</p>'''),
    ],
    reel='ef1e-t10-expresion', sim=('ritmo', 'Metrónomo de ochos', 'Elige el tempo y observa el pulso: el simulador cuenta en frases de 8 y marca los tiempos fuertes. Prueba a dar palmas a la vez.'),
    ejemplos=[
        dict(t='Tempo', enun=r'''<p>Una canción va a 120 bpm. ¿Cuánto dura una frase de 8 tiempos? ¿Y una coreografía de 12 ochos?</p>''',
             sol=r'''<p>A 120 bpm hay 2 pulsos por segundo: 8 tiempos = <b>4 s</b>. 12 ochos = 48 s ≈ <b>casi 1 minuto</b>.</p>'''),
        dict(t='Recursos', enun=r'''<p>Explica la diferencia entre unísono y canon con un ejemplo.</p>''',
             sol=r'''<p><b>Unísono</b>: todo el grupo hace el mismo movimiento a la vez (todos levantan los brazos en el 1). <b>Canon</b>: el mismo movimiento se hace en cadena con desfase (el primero levanta en el 1, el segundo en el 2…), creando un efecto de ola.</p>'''),
        dict(t='Improvisación', enun=r'''<p>Propón una consigna de improvisación por parejas para expresar una emoción sin palabras.</p>''',
             sol=r'''<p>Respuesta abierta. Por ejemplo: «uno se mueve expresando <b>enfado</b> con movimientos bruscos y nivel alto; el otro responde transformándolo en <b>calma</b> con movimientos lentos y nivel bajo, hasta terminar en espejo».</p>'''),
    ],
    test=[
        dict(q='A 60 bpm, ¿cuántos pulsos hay por segundo?', o=[
            ('1', True, '60 por minuto.'),
            ('2', False, 'Eso es 120 bpm.'),
            ('60', False, 'No.'),
            ('0,5', False, 'Eso es 30 bpm.')]),
        dict(q='El canon consiste en…', o=[
            ('Repetir el movimiento en cadena con desfase', True, 'Efecto ola.'),
            ('Todos a la vez', False, 'Eso es unísono.'),
            ('Imitar como en un espejo', False, 'Eso es espejo.'),
            ('No moverse', False, 'No.')]),
        dict(q='En acrosport, el peso se apoya sobre…', o=[
            ('Hombros y caderas de la base', True, 'Nunca en la zona lumbar.'),
            ('La zona lumbar', False, 'Peligroso.'),
            ('Las rodillas', False, 'Articulación.'),
            ('La cabeza', False, 'No.')]),
        dict(q='Los niveles del espacio son…', o=[
            ('Alto, medio y bajo', True, 'De pie, agachado, en el suelo.'),
            ('Rápido y lento', False, 'Eso es tiempo.'),
            ('Fuerte y suave', False, 'Eso es energía.'),
            ('Solo y en grupo', False, 'Eso es relación.')]),
    ],
    trucos=['Cuenta siempre «5, 6, 7, 8» antes de empezar.', 'Varía niveles y formaciones para dar interés.', 'Ensaya por bloques de ochos.'],
    errores=['Moverse sin escuchar el pulso.', 'Montar figuras de acrosport sin ayudantes.', 'Pensar que la expresión corporal es solo para quien «sabe bailar».'],
    videos=[('_jy5Hij6e98', 'Expresión corporal en Educación Física', 'COLEGIO SAN JUAN BOSCO')],
    mas=r'''<p>Busca un grupo de coros y danzas o una escuela de baile de tu municipio y aprende un paso de una danza tradicional murciana. Enséñaselo a tu clase.</p>''',
)
