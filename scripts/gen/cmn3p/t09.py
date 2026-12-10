from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Inicio', ['robot en', 'la salida'], AC), ('Avanza 2', ['dos', 'casillas'], C3), ('Gira', ['a la', 'derecha'], C4), ('Avanza 1', ['una', 'casilla'], C3), ('Fin', ['¡estrella!'], C6)], label='Un algoritmo para el robot', bw=92, gap=16, h=70, size=13)
    rows = [('Pide ayuda', 'a un adulto si algo te preocupa', AC), ('No compartas', 'nombre, dirección ni fotos', C4), ('Tiempo', 'pocas horas de pantalla', C3), ('Respeto', 'trata bien a los demás en línea', C6)]
    f2 = tabla(rows, x2=130, size=15, label='Internet seguro')
    return [('Programar es dar órdenes en orden', f1, 'Si una orden está mal, el robot no llega: hay que «depurar».'),
            ('Usar la tecnología con cabeza', f2, 'En internet, lo que publicas puede quedarse para siempre.')]


T = dict(
    n=9, id='tecnologia', titulo='Tecnología y programación', bloque='Tecnología y digitalización', saberes=['B1', 'B2'],
    objetivo='Reconocer dispositivos digitales y sus partes, usarlos de forma segura y con ayuda de un adulto, y crear algoritmos sencillos para mover un robot o un personaje con programación por bloques.',
    flash=[
        'Algoritmo: pasos ordenados para resolver algo.',
        'Programar: dar órdenes a una máquina.',
        'Si falla, busca el error y corrígelo (depurar).',
        'Dispositivos: ordenador, tableta, móvil.',
        'En internet: con un adulto y sin datos personales.',
    ],
    cero=[
        'Una receta de cocina es un algoritmo.',
        'Los robots de suelo de clase siguen flechas.',
        'El ratón y el teclado sirven para dar órdenes al ordenador.',
    ],
    fondo=[
        ('Dispositivos', r'''<p>Un ordenador tiene partes para <b>meter información</b> (teclado, ratón, micrófono), para <b>sacarla</b> (pantalla, altavoces, impresora) y para <b>procesarla</b> (el procesador). Tabletas y móviles juntan todo en un solo aparato.</p>'''),
        ('Algoritmos y programación', r'''<p>Un <b>algoritmo</b> es una serie de <b>pasos ordenados</b>. Para programar un robot le damos órdenes como «avanza», «gira a la derecha» o «repite 3 veces». En la <b>programación por bloques</b> encajamos piezas como un puzle. Si el programa falla, buscamos el error: eso es <b>depurar</b>.</p>'''),
        ('Uso seguro', r'''<p>Usa internet siempre <b>con un adulto</b>, no compartas tus datos ni fotos, no hables con desconocidos y cuenta en casa cualquier cosa que te haga sentir mal. Limita el tiempo de pantalla y descansa la vista.</p>
<div class="box tip"><b>Juego sin pantallas</b> Dibuja una cuadrícula en el suelo y guía a un compañero con flechas, como si fuera un robot.</div>'''),
    ],
    reel='c3p-t9-programar', sim=('robot', 'Programa el robot', 'Añade órdenes para llevar el robot hasta la estrella sin chocar con las rocas. Pulsa «Ejecutar» para probar tu algoritmo.'),
    ejemplos=[
        dict(t='Algoritmo', enun='Escribe un algoritmo para lavarse los dientes.',
             sol='<p>Pasos en orden.</p><p class="sol-ok">1. Coger el cepillo. 2. Poner pasta. 3. Cepillar 2 minutos. 4. Enjuagar. 5. Guardar el cepillo.</p>'),
        dict(t='Repetir', enun='El robot debe avanzar 4 casillas. ¿Cómo lo escribes más corto?',
             sol='<p>Bucle.</p><p class="sol-ok">Repite 4 veces: avanza.</p>'),
        dict(t='Seguridad', enun='Un juego en línea te pide tu dirección. ¿Qué haces?',
             sol='<p>Datos personales.</p><p class="sol-ok">No la escribo y se lo cuento a un adulto.</p>'),
    ],
    test=[
        dict(q='Un algoritmo es…', o=[
            ('una serie de pasos ordenados', True, 'Como una receta.'),
            ('un tipo de robot', False, 'No.'),
            ('un virus', False, 'No.'),
            ('una pantalla', False, 'No.')]),
        dict(q='Buscar y corregir errores en un programa se llama…', o=[
            ('depurar', True, 'Limpiar el programa.'),
            ('dibujar', False, 'No.'),
            ('apagar', False, 'No.'),
            ('imprimir', False, 'No.')]),
        dict(q='¿Cuál sirve para sacar información del ordenador?', o=[
            ('la pantalla', True, 'Muestra resultados.'),
            ('el teclado', False, 'Mete información.'),
            ('el ratón', False, 'Mete información.'),
            ('el micrófono', False, 'Mete información.')]),
        dict(q='Si alguien desconocido te escribe en internet…', o=[
            ('se lo cuentas a un adulto', True, 'Siempre.'),
            ('le das tu nombre', False, 'Nunca.'),
            ('le mandas una foto', False, 'Nunca.'),
            ('quedas con él', False, 'Nunca.')]),
    ],
    trucos=['Primero piensa los pasos en papel, luego programa.', 'Repite = bucle.'],
    errores=['Saltarse un paso del algoritmo.', 'Compartir contraseñas.', 'Usar pantallas antes de dormir.'],
    videos=[('9ImFVrOy-U4', '¿Qué es un algoritmo?', 'Smile and Learn - Español')],
    mas=r'''<p>Inventa con tu familia un juego de «robot humano»: uno da órdenes y el otro las sigue al pie de la letra.</p>''',
)
