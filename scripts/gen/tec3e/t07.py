from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Inicio', ['n = 10', 's = 0'], C3), ('¿n > 0?', ['sí: sigue', 'no: termina'], C4), ('Suma', ['s = s + n', 'n = n − 1'], AC), ('Fin', ['mostrar s', '(= 55)'], C6)],
               label='Diagrama de flujo: sumar de 1 a 10', bw=100)
    rows = [('Variable', 'caja con nombre que guarda un dato', AC), ('Condicional', 'si … entonces … si no …', C2), ('Bucle', 'repetir mientras / n veces', C3),
            ('Función', 'bloque con nombre que se reutiliza', C4), ('Evento', 'al pulsar, al recibir un mensaje…', C5), ('Depurar', 'buscar y corregir errores', C6)]
    f2 = tabla(rows, x2=110, size=12.5, label='Piezas de un programa')
    return [('Diagrama de flujo', f1, 'El rombo es una decisión; el bucle vuelve atrás mientras se cumpla la condición.'),
            ('Conceptos', f2, 'Son los mismos en bloques (Scratch, MakeCode) y en texto (Python).')]


T = dict(
    n=7, id='programacion', titulo='Algoritmos y programación', bloque='Pensamiento computacional, programación y robótica', saberes=['C1'],
    objetivo='Descomponer problemas en pasos, representar algoritmos con diagramas de flujo y pseudocódigo, y programar con variables, condicionales, bucles y funciones en bloques y en texto.',
    flash=[
        'Algoritmo: lista ordenada y finita de pasos para resolver un problema.',
        'Diagrama de flujo: óvalo (inicio/fin), rectángulo (acción), rombo (decisión).',
        'Variables guardan datos; condicionales eligen; bucles repiten.',
        'Funciones: trozos de código con nombre que se reutilizan.',
        'Traza: seguir el programa paso a paso para comprobarlo.',
    ],
    cero=[
        'Un ordenador solo hace lo que le dices, paso a paso.',
        'Una receta de cocina ya es un algoritmo.',
        'Programar es escribir esos pasos en un lenguaje que entienda la máquina.',
    ],
    fondo=[
        ('Pensamiento computacional', r'''<p>Consiste en <b>descomponer</b> un problema en partes, <b>reconocer patrones</b>, <b>abstraer</b> lo importante y diseñar un <b>algoritmo</b>. Antes de programar se escribe en <b>pseudocódigo</b> o se dibuja un <b>diagrama de flujo</b>.</p>'''),
        ('Estructuras básicas', r'''<p>Una <b>variable</b> guarda un dato que puede cambiar (puntos = 0). Un <b>condicional</b> ejecuta una parte u otra: <i>si</i> la temperatura &gt; 30 <i>entonces</i> enciende el ventilador. Un <b>bucle</b> repite: <i>mientras</i> no llegue a la meta, avanza; <i>repetir</i> 4 veces, gira 90°. Una <b>función</b> agrupa instrucciones con un nombre: <i>dibujar_cuadrado(lado)</i>.</p>'''),
        ('De bloques a texto', r'''<p>En bloques (Scratch, MakeCode) las piezas encajan y no hay errores de escritura. En texto (Python) se escribe, por ejemplo: <code>for i in range(1, 11): s = s + i</code>. La <b>sangría</b> indica qué instrucciones están dentro del bucle. Para encontrar fallos se hace una <b>traza</b>: anotar el valor de cada variable en cada vuelta.</p>
<div class="box trap"><b>Cuidado</b> Un bucle «mientras» cuya condición nunca deja de cumplirse no termina nunca: bucle infinito.</div>'''),
    ],
    reel='te3-t7-programacion', sim=('traza', 'Traza de un programa', 'Elige un programa y el valor de n: verás el código y cómo cambian las variables en cada vuelta del bucle.'),
    ejemplos=[
        dict(t='Pseudocódigo', enun='Escribe un algoritmo que diga si un número es par.',
             sol='<p>Leer n. Si n % 2 == 0, mostrar «par»; si no, mostrar «impar».</p><p class="sol-ok">Condicional con el resto.</p>'),
        dict(t='Bucle', enun='¿Qué dibuja: repetir 6 veces (avanzar 50, girar 60°)?',
             sol='<p>Un hexágono regular: 6 lados y giros de 360/6 = 60°.</p><p class="sol-ok">Hexágono.</p>'),
        dict(t='Traza', enun='s = 0; para i de 1 a 4: s = s + i. ¿Cuánto vale s al final?',
             sol='<p>i=1 → 1; i=2 → 3; i=3 → 6; i=4 → 10.</p><p class="sol-ok">s = 10.</p>'),
    ],
    test=[
        dict(q='En un diagrama de flujo, una decisión se dibuja con…', o=[
            ('un rombo', True, 'Sí / no.'),
            ('un óvalo', False, 'Inicio y fin.'),
            ('un rectángulo', False, 'Acción.'),
            ('una flecha', False, 'Indica el orden.')]),
        dict(q='Para repetir instrucciones se usa…', o=[
            ('un bucle', True, 'Repetir, mientras, para.'),
            ('una variable', False, 'Guarda datos.'),
            ('un comentario', False, 'No se ejecuta.'),
            ('un evento', False, 'Inicia código.')]),
        dict(q='Una variable sirve para…', o=[
            ('guardar un dato que puede cambiar', True, 'Como una caja con nombre.'),
            ('repetir', False, 'Bucle.'),
            ('decidir', False, 'Condicional.'),
            ('dibujar', False, 'No.')]),
        dict(q='En Python, lo que está dentro de un bucle se indica con…', o=[
            ('la sangría', True, 'Espacios al principio.'),
            ('colores', False, 'No.'),
            ('mayúsculas', False, 'No.'),
            ('comillas', False, 'Son para textos.')]),
    ],
    trucos=['Primero en papel, luego en el ordenador.', 'Haz trazas con tablas.', 'Nombres de variables que se entiendan.'],
    errores=['Olvidar actualizar la variable del bucle.', 'Sangrar mal en Python.', 'Confundir = (asignar) con == (comparar).'],
    videos=[('YNkPKyWI_g4', '¿Qué es un algoritmo y un diagrama de flujo?', 'Jesus Martinez Torres')],
    mas=r'''<p>Programa un juego sencillo de preguntas sobre la Región de Murcia que lleve la cuenta de los aciertos en una variable.</p>''',
)
