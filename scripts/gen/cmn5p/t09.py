from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Problema', ['¿qué quiero', 'conseguir?'], AC), ('Diseño', ['dibujo e', 'ideas'], C2), ('Construir', ['materiales', 'y programa'], C3), ('Probar', ['¿funciona?', 'mejorar'], C4)],
               label='Proyecto de diseño', bw=110, gap=24, h=80, size=14)
    rows = [('Algoritmo', 'pasos ordenados para resolver algo', AC), ('Secuencia', 'una orden detrás de otra', C2), ('Bucle', 'repetir varias veces', C3), ('Condicional', 'si pasa esto, haz aquello', C4), ('Depurar', 'encontrar y corregir errores', C5)]
    f2 = tabla(rows, x2=120, size=14.5, label='Pensamiento computacional')
    return [('Del problema al prototipo', f1, 'Probar y mejorar se repite muchas veces: es normal.'),
            ('Palabras de programador', f2, 'Una receta de cocina también es un algoritmo.')]


T = dict(
    n=9, id='tecnologia', titulo='Tecnología, programación y vida digital', bloque='Tecnología y digitalización', saberes=['B1', 'B2'],
    objetivo='Seguir las fases de un proyecto de diseño, crear algoritmos con secuencias, bucles y condicionales para programar un robot, y usar los dispositivos digitales de forma segura, responsable y saludable.',
    flash=[
        'Proyecto: problema → diseño → construcción → prueba.',
        'Algoritmo: instrucciones ordenadas.',
        'Bucle: repetir. Condicional: si… entonces…',
        'Contraseñas seguras y privadas.',
        'Tiempo de pantalla equilibrado.',
    ],
    cero=[
        'Los robots solo hacen lo que les dicen las instrucciones.',
        'En clase puedes programar con bloques que se encajan como un puzle.',
        'Internet tiene cosas muy útiles y también riesgos.',
    ],
    fondo=[
        ('Proyectos de diseño', r'''<p>Para crear un objeto que resuelva un problema: define el <b>problema</b>, busca <b>ideas</b> y dibuja un <b>diseño</b>, elige <b>materiales</b>, <b>construye</b> un prototipo, <b>pruébalo</b> y <b>mejóralo</b>. Por ejemplo: un comedero para pájaros con materiales reciclados.</p>'''),
        ('Programar', r'''<p>Un <b>algoritmo</b> es una lista de pasos. Para que un robot llegue a una meta: «avanza 2, gira a la derecha, avanza 3». Si un paso se repite, usa un <b>bucle</b>: «repite 4 veces: avanza 1, gira a la izquierda» dibuja un cuadrado. Un <b>condicional</b> decide: «si hay pared, gira».</p>
<p>Cuando algo falla, se <b>depura</b>: se revisa paso a paso.</p>'''),
        ('Vida digital segura', r'''<ul><li>Usa contraseñas largas y no las compartas, salvo con tu familia.</li><li>No publiques datos personales ni fotos sin permiso.</li><li>Pide ayuda a un adulto si algo te incomoda.</li><li>Haz descansos: la vista y el cuerpo los necesitan.</li></ul>
<div class="box key"><b>Idea clave</b> Lo que se sube a internet puede quedarse ahí para siempre.</div>'''),
    ],
    reel='c5p-t9-programar', sim=('robot', 'Programa el robot', 'Añade órdenes para llevar el robot hasta la estrella sin chocar con las rocas. Pulsa «Ejecutar» para probar tu algoritmo.'),
    ejemplos=[
        dict(t='Algoritmo', enun='Escribe un algoritmo para lavarse los dientes.',
             sol='<p>Pasos en orden.</p><p class="sol-ok">1. Coger el cepillo. 2. Poner pasta. 3. Cepillar 2 minutos. 4. Enjuagar. 5. Guardar el cepillo.</p>'),
        dict(t='Bucle', enun='Simplifica: avanza, gira, avanza, gira, avanza, gira, avanza, gira.',
             sol='<p>Se repite «avanza, gira» 4 veces.</p><p class="sol-ok">Repite 4 veces: avanza, gira.</p>'),
        dict(t='Seguridad', enun='¿Es buena contraseña «123456»? ¿Por qué?',
             sol='<p>Es de las más usadas.</p><p class="sol-ok">No: es muy fácil de adivinar. Mejor una frase larga con letras, números y símbolos.</p>'),
    ],
    test=[
        dict(q='Un bucle sirve para…', o=[
            ('repetir instrucciones', True, 'Ahorra escribir lo mismo.'),
            ('apagar el robot', False, 'No.'),
            ('decidir entre dos caminos', False, 'Eso es un condicional.'),
            ('dibujar', False, 'No necesariamente.')]),
        dict(q='Depurar un programa es…', o=[
            ('buscar y corregir errores', True, 'Paso a paso.'),
            ('borrarlo todo', False, 'No.'),
            ('copiarlo', False, 'No.'),
            ('venderlo', False, 'No.')]),
        dict(q='¿Qué NO debes compartir en internet?', o=[
            ('tu dirección', True, 'Es un dato personal.'),
            ('un dibujo sin datos tuyos, con permiso de tu familia', False, 'Eso puede ser seguro.'),
            ('una opinión respetuosa', False, 'Puede compartirse.'),
            ('nada en absoluto', False, 'Hay cosas que sí se pueden compartir con cuidado.')]),
        dict(q='La primera fase de un proyecto es…', o=[
            ('definir el problema', True, 'Saber qué quieres resolver.'),
            ('probar', False, 'Va al final.'),
            ('construir', False, 'Va después del diseño.'),
            ('pintar', False, 'No.')]),
    ],
    trucos=['Prueba el algoritmo «haciendo de robot» tú mismo.', 'Si se repite, piensa en un bucle.'],
    errores=['Saltarse pasos en un algoritmo.', 'Usar la misma contraseña para todo.', 'Rendirse al primer error del programa.'],
    videos=[('9ImFVrOy-U4', '¿Qué es un algoritmo?', 'Smile and Learn - Español')],
    mas=r'''<p>Programa en papel un recorrido por tu colegio con flechas y pide a un compañero que lo siga. En ESO programarás con bloques y con texto, y diseñarás proyectos con placas electrónicas.</p>''',
)
