from svgs import *
from ._fig import flujo


def gantt():
    tareas = [('A Investigar', 0, 3, True), ('B Diseñar', 3, 4, True), ('C Comprar', 7, 2, True), ('D Programar', 7, 4, False),
              ('E Montar', 9, 3, True), ('F Probar', 12, 2, True)]
    x0, k = 110, 24
    b = ''
    for d in range(0, 15):
        x = x0 + d * k
        b += line(x, 22, x, 22 + 26 * len(tareas), LN, 1) + (txt(x, 16, str(d), MU, 10) if d % 2 == 0 else '')
    for i, (n, s, du, cr) in enumerate(tareas):
        y = 26 + i * 26
        c = C4 if cr else AC
        b += txt(8, y + 14, n, FG, 12, 'start') + f'<rect x="{x0 + s * k}" y="{y}" width="{du * k}" height="18" rx="4" fill="{c}" opacity=".75"/>'
    b += f'<rect x="{x0 + 11 * k}" y="{26 + 3 * 26 + 4}" width="{k}" height="10" rx="3" fill="none" stroke="{AC}" stroke-dasharray="3 2"/>'
    b += txt(x0 + 12 * k + 4, 26 + 3 * 26 + 13, 'holgura 1 día', AC, 10.5, 'start')
    b += txt(x0, 26 + 26 * 6 + 16, 'Rojo: camino crítico A-B-C-E-F (14 días)', C4, 11.5, 'start', True)
    return svg(x0 + 14 * k + 20, 26 + 26 * 6 + 26, b, 'Diagrama de Gantt')


def figs():
    f1 = flujo([('Necesidad', ['¿qué problema?'], AC), ('Investigar', ['soluciones', 'existentes'], C2), ('Diseñar', ['bocetos, croquis,', 'cálculos'], C3),
                ('Planificar', ['tareas, Gantt,', 'presupuesto'], C5), ('Construir', ['prototipo'], C4), ('Evaluar', ['pruebas y', 'mejoras'], C6)],
               'Fases de un proyecto', bw=96, gap=22, h=62, size=11)
    return [('Fases de un proyecto', f1, 'El proceso no es lineal: la evaluación suele devolver el proyecto a una fase anterior para mejorarlo.'),
            ('Diagrama de Gantt', gantt(), 'Cada barra es una tarea sobre una escala de días. D puede retrasarse un día sin retrasar el proyecto; las tareas rojas no.')]


T = dict(
    n=1, id='proyectos', titulo='Proyectos técnicos y su gestión', bloque='Proyectos de investigación y desarrollo', saberes=['A1'],
    objetivo='Recorrer las fases de un proyecto técnico, repartir el trabajo en equipo, planificar las tareas con diagramas de Gantt y PERT, localizar el camino crítico y valorar la viabilidad económica de una idea con un presupuesto sencillo.',
    flash=[
        'Fases: necesidad → investigación → diseño → planificación → construcción → evaluación (con vueltas atrás).',
        'Gantt: barras de tareas sobre una escala de tiempo. PERT: red de tareas con sus dependencias.',
        'Camino crítico: la cadena de tareas más larga; si una de ellas se retrasa, se retrasa todo el proyecto.',
        'Holgura: lo que puede retrasarse una tarea sin retrasar el final.',
        'Presupuesto = materiales + mano de obra + costes indirectos; precio = coste + margen.',
    ],
    cero=[
        'Un proyecto técnico es el camino ordenado que va desde un problema hasta un objeto o sistema que lo resuelve.',
        'Se trabaja en equipo: cada persona tiene un papel (coordinación, diseño, compras, programación…).',
        'Planificar es decidir qué se hace, en qué orden, quién lo hace y cuánto tarda y cuesta.',
    ],
    fondo=[
        ('Las fases del proyecto', r'''<p>Todo empieza con una <b>necesidad</b> bien definida: no «hacer un robot», sino «llevar bandejas de un punto a otro de un comedor siguiendo una línea». Después se <b>investiga</b> (qué soluciones existen, patentes, normas, materiales disponibles), se generan ideas con técnicas como la lluvia de ideas o el análisis de objetos parecidos y se elige una con criterios (coste, dificultad, seguridad, sostenibilidad). En el <b>diseño</b> se pasa de bocetos a croquis acotados y planos, y se hacen los cálculos. La <b>planificación</b> fija tareas, plazos, responsables y presupuesto. La <b>construcción</b> produce un prototipo, que se <b>evalúa</b> con pruebas: si no cumple, se vuelve atrás. Al final se redacta una <b>memoria técnica</b> y, si interesa, se presenta la idea.</p>'''),
        ('Gantt y PERT', r'''<p>Para planificar se hace una lista de tareas con su <b>duración</b> y sus <b>precedencias</b> (qué tiene que estar terminado antes). El <b>diagrama de Gantt</b> las dibuja como barras sobre un calendario: se ve de un vistazo qué se hace cada día y qué tareas van en paralelo. El <b>diagrama PERT</b> representa las tareas como flechas (o nodos) de una red y permite calcular, para cada una, el <b>inicio más temprano</b> (el máximo de los finales de sus precedentes) y el <b>inicio más tardío</b> sin retrasar el proyecto. La diferencia entre ambos es la <b>holgura</b>. Las tareas con holgura cero forman el <b>camino crítico</b>, que fija la duración total: son las que hay que vigilar.</p>
<div class="box trap"><b>Cuidado</b> La duración del proyecto no es la suma de todas las tareas (las que van en paralelo se solapan), sino la longitud del camino crítico.</div>'''),
        ('Presupuesto y viabilidad', r'''<p>El <b>coste</b> de un producto suma los <b>materiales</b>, la <b>mano de obra</b> (horas × precio de la hora) y los <b>costes indirectos</b> (energía, amortización de máquinas, alquiler). Al coste se le añade un <b>margen</b> de beneficio para fijar el precio; el IVA se aplica al final. Con los costes fijos (los que no dependen de cuántas unidades se fabriquen) y el margen por unidad se calcula el <b>punto de equilibrio</b>: unidades = costes fijos / (precio − coste variable por unidad). Una idea es viable si se puede fabricar, vender y mantener con los recursos disponibles.</p>'''),
        ('Equipo, emprendimiento y propiedad', r'''<p>Un buen equipo reparte <b>roles</b>, fija normas de trabajo y usa herramientas compartidas (un tablero de tareas, un repositorio de documentos). El <b>emprendimiento</b> consiste en convertir una idea en un proyecto real que aporte valor, asumiendo riesgos razonables. Las invenciones se protegen con <b>patentes</b> y <b>modelos de utilidad</b> (en España, ante la Oficina Española de Patentes y Marcas), los diseños con el registro de diseño industrial, y el software y la documentación con los derechos de autor; las licencias libres permiten compartir permitiendo usos concretos.</p>'''),
    ],
    reel='tec1-t1-proyectos', sim=('gantt', 'Planificador con camino crítico', 'Cambia la duración de las tareas del proyecto del robot: el Gantt se redibuja y se marcan el camino crítico y las holguras.'),
    ejemplos=[
        dict(t='Camino crítico', enun=r'''<p>Un equipo de un instituto de Cartagena prepara un robot seguidor de líneas. Tareas (días): A investigar 3; B diseñar 4 (tras A); C comprar 2 (tras B); D programar 4 (tras B); E montar 3 (tras C); F probar 2 (tras D y E). Halla la duración y el camino crítico.</p>''',
             sol=r'''<p>Inicios más tempranos: A 0; B 3; C 7; D 7; E 9; F = máx(fin D = 11, fin E = 12) = 12. Fin = 12 + 2 = <b>14 días</b>. Camino crítico: <b>A-B-C-E-F</b> (3 + 4 + 2 + 3 + 2 = 14). D termina en 11 y F no empieza hasta 12: <b>holgura de D = 1 día</b>.</p>'''),
        dict(t='Presupuesto', enun=r'''<p>Un soporte de móvil impreso en 3D lleva 0,90 € de material, 0,25 h de trabajo a 16 €/h y 0,35 € de costes indirectos. Se vende con un margen del 40 % sobre el coste. ¿Precio sin IVA?</p>''',
             sol=r'''<p>Mano de obra: 0,25 × 16 = 4,00 €. Coste = 0,90 + 4,00 + 0,35 = <b>5,25 €</b>. Precio = 5,25 × 1,40 = <b>7,35 €</b> sin IVA. Lo que más pesa es la mano de obra: automatizar o hacer varias piezas por tanda abarata.</p>'''),
        dict(t='Punto de equilibrio', enun=r'''<p>Montar un pequeño taller de esos soportes cuesta 600 € (impresora y herramientas). Cada soporte se vende a 7,35 € y su coste variable es 5,25 €. ¿Cuántos hay que vender para no perder dinero?</p>''',
             sol=r'''<p>Margen por unidad = 7,35 − 5,25 = 2,10 €. Unidades = 600 / 2,10 ≈ 285,7 → <b>286 soportes</b>. A partir del soporte 287 hay beneficio.</p>'''),
    ],
    test=[
        dict(q='El camino crítico de un proyecto es…', o=[
            ('La cadena de tareas más larga, sin holgura', True, 'Fija la duración total.'),
            ('La tarea más cara', False, 'No depende del coste.'),
            ('La lista de tareas con más riesgo', False, 'No es un análisis de riesgos.'),
            ('La suma de todas las duraciones', False, 'Las tareas en paralelo se solapan.')]),
        dict(q='En un diagrama de Gantt cada tarea se representa como…', o=[
            ('Una barra sobre una escala de tiempo', True, 'Su longitud es la duración.'),
            ('Un nodo de una red', False, 'Eso es más propio del PERT.'),
            ('Una fila de un presupuesto', False, 'No.'),
            ('Un símbolo eléctrico', False, 'No.')]),
        dict(q='Una tarea tiene holgura 2 días. Si se retrasa 1 día…', o=[
            ('El proyecto termina el mismo día', True, 'Aún le queda un día de holgura.'),
            ('El proyecto se retrasa 1 día', False, 'Solo si no tuviera holgura.'),
            ('El proyecto se retrasa 2 días', False, 'No.'),
            ('Pasa a ser crítica con holgura negativa', False, 'Queda con holgura 1.')]),
        dict(q='¿Qué protege una patente?', o=[
            ('Una invención nueva con aplicación industrial', True, 'Durante un tiempo limitado.'),
            ('El nombre comercial de una empresa', False, 'Eso es una marca.'),
            ('Una novela', False, 'Derechos de autor.'),
            ('Cualquier idea, aunque no se pueda fabricar', False, 'Tiene que tener aplicación industrial.')]),
    ],
    trucos=['Calcula los inicios más tempranos de izquierda a derecha: el de cada tarea es el mayor fin de sus precedentes.', 'Una tarea con dos precedentes espera siempre a la más lenta.', 'En el presupuesto, pon la mano de obra aunque el trabajo lo hagas tú: también cuesta.'],
    errores=['Sumar todas las tareas para obtener la duración total.', 'Confundir el coste con el precio de venta.', 'Saltarse la fase de evaluación: el prototipo casi nunca sale bien a la primera.'],
    videos=[('4kquSGjBtHE', 'Cómo se hace un diagrama PERT y un diagrama de Gantt: ruta crítica y holguras', 'Juanma Maffei - APRENDÉ MATEMÁTICA')],
    mas=r'''<p>Si quieres registrar una idea algún día, la web de la <a href="https://www.oepm.es/" rel="noopener" target="_blank">Oficina Española de Patentes y Marcas</a> explica la diferencia entre patente, modelo de utilidad y diseño. Prueba también a planificar un proyecto de clase con una hoja de cálculo: una columna por día y celdas coloreadas ya forman un Gantt.</p>''',
)
