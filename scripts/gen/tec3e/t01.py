from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Problema', ['identificar la', 'necesidad'], C4), ('Investigar', ['buscar ideas y', 'soluciones'], C3), ('Diseñar', ['bocetos, planos,', 'materiales'], AC),
                ('Fabricar', ['planificar y', 'construir'], C2), ('Evaluar', ['probar, mejorar', 'y presentar'], C6)], label='El proceso tecnológico', bw=88)
    rows = [('Coordinación', 'organiza tareas y plazos', AC), ('Diseño', 'planos, bocetos y modelo 3D', C2), ('Fabricación', 'montaje con seguridad', C3),
            ('Programación', 'código del sistema de control', C4), ('Documentación', 'memoria y presentación', C5)]
    f2 = tabla(rows, x2=130, size=12.5, label='Roles en un equipo de proyecto')
    return [('Proceso tecnológico', f1, 'Es un ciclo: tras evaluar se vuelve atrás para mejorar.'),
            ('Trabajo en equipo', f2, 'Repartir roles no significa trabajar aislados: todos revisan el conjunto.')]


T = dict(
    n=1, id='proyecto', titulo='Resolver problemas: el proyecto tecnológico', bloque='Proceso de resolución de problemas', saberes=['A1', 'B2'],
    objetivo='Aplicar las fases del proceso tecnológico a un problema real, planificar un proyecto con un diagrama de Gantt, repartir roles en el equipo y documentar el trabajo.',
    flash=[
        'Fases: problema → investigación → diseño → planificación y fabricación → evaluación.',
        'El proceso es iterativo: se prueba, se falla y se mejora.',
        'Diagrama de Gantt: tareas en filas, tiempo en columnas.',
        'Camino crítico: tareas que, si se retrasan, retrasan todo el proyecto.',
        'Memoria técnica: qué, por qué, cómo, cuánto cuesta y cómo se evalúa.',
    ],
    cero=[
        'La tecnología resuelve problemas con objetos, sistemas y programas.',
        'No se empieza construyendo: primero se piensa y se diseña.',
        'Trabajar con un plan ahorra tiempo y material.',
    ],
    fondo=[
        ('Las fases', r'''<p>1) <b>Identificar el problema</b> y sus condiciones: qué hay que resolver, con qué presupuesto y en qué plazo. 2) <b>Investigar</b>: buscar soluciones existentes y generar ideas (lluvia de ideas). 3) <b>Diseñar</b>: elegir la mejor idea y hacer bocetos, croquis y planos. 4) <b>Planificar y fabricar</b>: lista de materiales, herramientas, tareas y plazos; construir con seguridad. 5) <b>Evaluar</b>: comprobar si funciona, proponer mejoras y presentar el resultado.</p>'''),
        ('Planificar con un Gantt', r'''<p>Un <b>diagrama de Gantt</b> muestra cada tarea como una barra en el tiempo. Algunas tareas dependen de otras (no se puede montar sin comprar), y otras pueden hacerse a la vez. Las tareas sin margen forman el <b>camino crítico</b>: si una se retrasa, todo el proyecto se retrasa. Las demás tienen <b>holgura</b>.</p>'''),
        ('Documentar y difundir', r'''<p>La <b>memoria técnica</b> recoge el problema, las soluciones estudiadas, los planos, el presupuesto, el plan de trabajo y la evaluación. Para difundirlo se usan presentaciones, vídeos o una web. Si usas imágenes o código de otros, respeta su <b>licencia</b> (por ejemplo, Creative Commons) y cita la fuente.</p>
<div class="box trap"><b>Cuidado</b> Saltarse la fase de diseño suele salir caro: piezas que no encajan y material desperdiciado.</div>'''),
    ],
    reel='te3-t1-proyecto', sim=('gantt', 'Planificador de proyecto', 'Cambia la duración de cada tarea y observa cómo cambia la duración total y qué tareas forman el camino crítico.'),
    ejemplos=[
        dict(t='Fases', enun='El instituto quiere un comedero automático para los gatos del patio. Describe las fases del proyecto.',
             sol='<p>Problema: dar pienso a horas fijas sin estar presente. Investigar: comederos comerciales, temporizadores. Diseñar: depósito, compuerta con servomotor, placa programable. Fabricar: cortar y montar, programar. Evaluar: ¿sirve la ración correcta? ¿resiste la lluvia?</p><p class="sol-ok">Cinco fases, con mejora final.</p>'),
        dict(t='Gantt', enun='Tareas: diseñar (3 días), comprar (2, tras diseñar), programar (4, tras diseñar), montar (3, tras comprar), probar (2, tras programar y montar). ¿Cuánto dura?',
             sol='<p>Diseñar 0-3. Comprar 3-5 y montar 5-8. Programar 3-7. Probar empieza cuando acaban las dos ramas: día 8, y termina el 10.</p><p class="sol-ok">10 días; camino crítico: diseñar-comprar-montar-probar.</p>'),
        dict(t='Licencias', enun='Quieres usar en tu presentación una foto con licencia CC BY. ¿Qué debes hacer?',
             sol='<p>Puedes usarla, pero citando al autor y la licencia (BY = reconocimiento).</p><p class="sol-ok">Cita la autoría.</p>'),
    ],
    test=[
        dict(q='La primera fase del proceso tecnológico es…', o=[
            ('identificar el problema', True, 'Antes de nada.'),
            ('fabricar', False, 'Viene después.'),
            ('evaluar', False, 'Es la última.'),
            ('comprar material', False, 'No.')]),
        dict(q='El camino crítico es…', o=[
            ('la serie de tareas sin holgura', True, 'Determinan la duración total.'),
            ('la tarea más difícil', False, 'No tiene que ver con la dificultad.'),
            ('la tarea más cara', False, 'No.'),
            ('la primera tarea', False, 'No.')]),
        dict(q='En un diagrama de Gantt el eje horizontal representa…', o=[
            ('el tiempo', True, 'Días o semanas.'),
            ('el coste', False, 'No.'),
            ('las personas', False, 'No.'),
            ('la dificultad', False, 'No.')]),
        dict(q='Una licencia CC BY obliga a…', o=[
            ('citar al autor', True, 'BY = reconocimiento.'),
            ('pagar', False, 'No.'),
            ('no usarla nunca', False, 'Se puede usar.'),
            ('pedir permiso por carta', False, 'La licencia ya lo da.')]),
    ],
    trucos=['Primero piensa, luego corta.', 'Marca en rojo el camino crítico.', 'Anota cada decisión en la memoria.'],
    errores=['Empezar a fabricar sin planos.', 'Sumar todas las tareas como si fueran seguidas.', 'Usar imágenes sin citar.'],
    videos=[('t068vdmj_Ck', 'Fases de un proyecto de Tecnología en la ESO', 'Francisco Jose')],
    mas=r'''<p>Elige un problema de tu entorno (en clase, en casa o en tu barrio de Cartagena o Murcia) y escribe una ficha con el problema, tres ideas y la elegida.</p>''',
)
