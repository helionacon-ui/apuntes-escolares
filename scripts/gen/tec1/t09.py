from svgs import *
from ._fig import tabla


def diagrama():
    b = arrow_defs()
    cx = 150

    def term(y, t):
        return f'<rect x="{cx - 50}" y="{y}" width="100" height="28" rx="14" fill="{C6}" fill-opacity=".2" stroke="{C6}" stroke-width="1.5"/>' + txt(cx, y + 19, t, C6, 12, 'middle', True)

    def proc(y, t, c=AC):
        return f'<rect x="{cx - 70}" y="{y}" width="140" height="30" rx="3" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-width="1.5"/>' + txt(cx, y + 20, t, FG, 12)

    def io(y, t):
        return f'<polygon points="{cx - 62},{y + 30} {cx - 50},{y} {cx + 70},{y} {cx + 58},{y + 30}" fill="{C3}" fill-opacity=".14" stroke="{C3}" stroke-width="1.5"/>' + txt(cx + 4, y + 20, t, FG, 12)

    b += term(8, 'INICIO') + line(cx, 36, cx, 48, MU, 1.5, arrow=True)
    b += io(50, 'leer n') + line(cx, 80, cx, 92, MU, 1.5, arrow=True)
    b += proc(94, 's ← 0 ;  i ← 1') + line(cx, 124, cx, 136, MU, 1.5, arrow=True)
    b += f'<polygon points="{cx},{138} {cx + 62},{163} {cx},{188} {cx - 62},{163}" fill="{C4}" fill-opacity=".14" stroke="{C4}" stroke-width="1.5"/>' + txt(cx, 168, '¿i ≤ n?', C4, 12, 'middle', True)
    b += line(cx, 188, cx, 202, MU, 1.5, arrow=True) + txt(cx + 8, 200, 'sí', C4, 11, 'start')
    b += proc(204, 's ← s + i', C2) + line(cx, 234, cx, 242, MU, 1.5) + proc(244, 'i ← i + 1', C2)
    b += line(cx - 70, 259, cx - 100, 259, MU, 1.5) + line(cx - 100, 259, cx - 100, 163, MU, 1.5) + line(cx - 100, 163, cx - 64, 163, MU, 1.5, arrow=True)
    b += line(cx + 62, 163, cx + 120, 163, MU, 1.5) + txt(cx + 80, 157, 'no', C4, 11) + line(cx + 120, 163, cx + 120, 295, MU, 1.5) + line(cx + 120, 295, cx + 62, 295, MU, 1.5, arrow=True)
    b += io(280, 'escribir s')
    b += line(cx, 310, cx, 320, MU, 1.5, arrow=True) + term(322, 'FIN')
    return svg(300, 358, b, 'Diagrama de flujo de una suma')


def figs():
    rows = [('Secuencia', 'instrucciones una tras otra', AC), ('Condicional', 'if … elif … else', C4), ('Bucle while', 'repite mientras se cumpla una condición', C2),
            ('Bucle for', 'repite un número de veces o recorre una lista', C3), ('Función', 'def nombre(parámetros): … return', C5), ('Listas', 'datos en orden: v[0], v[1], …', C6)]
    return [('Diagrama de flujo', diagrama(), 'Suma de 1 a n. Óvalos: inicio y fin; paralelogramos: entrada y salida; rectángulos: procesos; rombos: decisiones.'),
            ('Estructuras de un programa', tabla(rows, x2=128, size=12, label='Estructuras de programación'), 'Con secuencias, decisiones y repeticiones se puede escribir cualquier algoritmo.')]


T = dict(
    n=9, id='programacion', titulo='Fundamentos de programación', bloque='Sistemas informáticos', saberes=['E1'],
    objetivo='Describir un problema como algoritmo, representarlo con diagramas de flujo o pseudocódigo y escribirlo en un lenguaje textual (Python como ejemplo) usando variables, tipos de datos, condicionales, bucles, listas y funciones, y aprender a probarlo y depurarlo.',
    flash=[
        'Algoritmo: pasos finitos y sin ambigüedad que resuelven un problema.',
        'Variable: nombre que guarda un dato (entero, real, texto, booleano). Asignar: x = 5.',
        'if / elif / else para decidir; while y for para repetir.',
        'Función: bloque con nombre, parámetros y valor de retorno; evita repetir código.',
        'Depurar: probar con casos conocidos, imprimir valores intermedios y seguir la traza.',
    ],
    cero=[
        'Un ordenador solo hace lo que se le dice, paso a paso y al pie de la letra.',
        'Programar es escribir esos pasos en un lenguaje que el ordenador entienda.',
        'Antes de escribir código conviene pensar el algoritmo con un dibujo o en castellano.',
    ],
    fondo=[
        ('Algoritmos y su representación', r'''<p>Un <b>algoritmo</b> es una secuencia finita de instrucciones precisas que transforma unos datos de entrada en un resultado. Se puede describir en <b>pseudocódigo</b> (frases cortas cercanas al código) o con un <b>diagrama de flujo</b>, con símbolos normalizados: óvalo para inicio y fin, paralelogramo para entrada y salida, rectángulo para procesos y rombo para decisiones. Un buen algoritmo es correcto, termina siempre y no da más vueltas de las necesarias.</p>'''),
        ('Lenguajes, variables y tipos', r'''<p>Los <b>lenguajes de alto nivel</b> (Python, C, Java, JavaScript) se acercan al lenguaje humano y se traducen a código máquina con un <b>compilador</b> (todo el programa de una vez) o un <b>intérprete</b> (línea a línea, como Python). Una <b>variable</b> guarda un dato con un nombre; los tipos básicos son entero (<code>int</code>), real (<code>float</code>), texto (<code>str</code>) y booleano (<code>True</code>/<code>False</code>). Los <b>operadores</b> son aritméticos (<code>+ − * / // %</code>), de comparación (<code>== != &lt; &gt;</code>) y lógicos (<code>and or not</code>). El operador <code>%</code> da el resto de una división: <code>n % 2 == 0</code> comprueba si n es par.</p>'''),
        ('Estructuras de control', r'''<p>El <b>condicional</b> elige qué hacer: <code>if temperatura &gt; 30: encender_ventilador()</code>, con <code>elif</code> y <code>else</code> para más casos. Los <b>bucles</b> repiten: <code>while</code> mientras se cumpla una condición (cuidado con los bucles infinitos) y <code>for</code> un número de veces o recorriendo una lista: <code>for i in range(1, n + 1): s = s + i</code>. Las <b>listas</b> guardan varios datos en orden (<code>notas = [6, 8, 5]</code>, <code>notas[0]</code> es el primero). Las <b>funciones</b> agrupan instrucciones con un nombre, reciben <b>parámetros</b> y devuelven un resultado con <code>return</code>; hacen el código más claro y reutilizable. En Python los bloques se marcan con la <b>sangría</b>.</p>
<div class="box trap"><b>Cuidado</b> <code>=</code> asigna y <code>==</code> compara. <code>if x = 5</code> es un error; se escribe <code>if x == 5</code>.</div>'''),
        ('Desarrollo y depuración', r'''<p>El desarrollo de un programa sigue un ciclo: analizar el problema, diseñar el algoritmo, codificar, <b>probar</b> y corregir, y documentar. Los errores pueden ser de <b>sintaxis</b> (el intérprete avisa), de <b>ejecución</b> (dividir entre cero, salirse de una lista) o de <b>lógica</b> (el programa funciona pero da un resultado equivocado: los más difíciles). Para encontrarlos se hace una <b>traza</b> (tabla con el valor de cada variable en cada paso), se imprimen valores intermedios o se usa un depurador con puntos de parada. Comentar el código y usar nombres claros ayuda a quien lo lea después, incluida tu versión del futuro.</p>'''),
    ],
    reel='tec1-t9-programacion', sim=('traza', 'Traza de un programa', 'Elige un programa y un dato de entrada: verás el código y la tabla con el valor de cada variable en cada vuelta del bucle.'),
    ejemplos=[
        dict(t='Seguir una traza', enun=r'''<p>¿Qué escribe este programa para n = 4?<br><code>s = 0</code><br><code>for i in range(1, n + 1):</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;s = s + i * i</code><br><code>print(s)</code></p>''',
             sol=r'''<p>Traza: i = 1 → s = 1; i = 2 → s = 5; i = 3 → s = 14; i = 4 → s = 30. Escribe <b>30</b> (la suma de los cuadrados de 1 a 4).</p>'''),
        dict(t='Escribir una función', enun=r'''<p>Escribe una función que reciba una lista de temperaturas registradas en Cartagena a lo largo de un día y devuelva la máxima, sin usar <code>max</code>.</p>''',
             sol=r'''<p><code>def maxima(t):</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;m = t[0]</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;for x in t:</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if x &gt; m:</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;m = x</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;return m</code><br>Se empieza con el primer valor (no con 0: con temperaturas bajo cero fallaría) y se actualiza cuando aparece uno mayor.</p>'''),
        dict(t='Encontrar el error', enun=r'''<p>Este programa debería contar los números pares de 1 a 10 pero escribe 1. ¿Qué falla?<br><code>c = 0</code><br><code>for i in range(1, 11):</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;if i % 2 == 1:</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;c = 0</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;else: c = c + 1</code><br><code>print(c)</code></p>''',
             sol=r'''<p>Error de lógica: cada vez que aparece un impar, la línea <code>c = 0</code> borra la cuenta. Traza: tras el 9 (impar) c vale 0 y el 10 la sube a 1. La corrección es quitar el reinicio: <code>if i % 2 == 0: c = c + 1</code>, que da <b>5</b>. Moraleja: haz la traza antes de suponer dónde está el fallo.</p>'''),
    ],
    test=[
        dict(q='En un diagrama de flujo, una decisión se dibuja con…', o=[
            ('Un rombo', True, 'Con dos salidas: sí y no.'),
            ('Un rectángulo', False, 'Es un proceso.'),
            ('Un óvalo', False, 'Es inicio o fin.'),
            ('Un paralelogramo', False, 'Es entrada o salida.')]),
        dict(q='¿Qué vale 17 % 5 en Python?', o=[
            ('2', True, 'Resto de 17 entre 5.'),
            ('3', False, 'Ese es el cociente (17 // 5).'),
            ('3,4', False, 'Eso es 17 / 5.'),
            ('85', False, 'No.')]),
        dict(q='Un programa que funciona pero da un resultado equivocado tiene un error…', o=[
            ('De lógica', True, 'El algoritmo está mal pensado.'),
            ('De sintaxis', False, 'Ese no deja ejecutar.'),
            ('De compilación', False, 'No.'),
            ('De hardware', False, 'No.')]),
        dict(q='¿Cuántas veces se repite <code>for i in range(3, 8)</code>?', o=[
            ('5', True, 'i = 3, 4, 5, 6, 7.'),
            ('6', False, 'El 8 no se incluye.'),
            ('8', False, 'No.'),
            ('3', False, 'No.')]),
    ],
    trucos=['Antes de programar, resuelve el problema a mano con un ejemplo pequeño.', 'Haz la traza en una tabla: una columna por variable, una fila por vuelta.', 'Prueba los casos límite: lista vacía, n = 0, números negativos.'],
    errores=['Confundir = con ==.', 'Olvidar que range(a, b) no incluye b.', 'Inicializar un máximo con 0 cuando puede haber negativos.'],
    videos=[('YNkPKyWI_g4', '¿Qué es un algoritmo y un diagrama de flujo?', 'Jesus Martinez Torres')],
    mas=r'''<p>Python se instala gratis desde <a href="https://www.python.org/" rel="noopener" target="_blank">python.org</a> y trae un editor sencillo (IDLE) para empezar. Reto: escribe un programa que pida un número y diga si es primo; después, que liste todos los primos menores que 100.</p>''',
)
