from svgs import *
from ._fig import tabla, rejilla


def figs():
    rows = [('NOT', 'S = ā (inversor)', AC), ('AND', 'S = a·b (1 si las dos son 1)', C2), ('OR', 'S = a + b (1 si alguna es 1)', C3),
            ('NAND', 'S = (a·b)‾ (puerta universal)', C4), ('NOR', 'S = (a + b)‾ (puerta universal)', C5), ('XOR', 'S = a ⊕ b = ā·b + a·b̄ (1 si son distintas)', C6)]
    f1 = tabla(rows, x2=90, size=12, label='Puertas lógicas')
    cab = ['b̄c̄ (00)', 'b̄c (01)', 'bc (11)', 'bc̄ (10)']
    filas = [('ā (0)', ['1', '0', '0', '1']), ('a (1)', ['1', '1', '0', '1'])]
    f2 = rejilla(cab, filas, w0=70, cw=92, rh=30, size=14, label='Mapa de Karnaugh')
    return [('Puertas lógicas', f1, 'Con solo puertas NAND (o solo NOR) se puede construir cualquier función lógica.'),
            ('Mapa de Karnaugh', f2, 'F = Σm(0, 2, 4, 5, 6). Grupo de cuatro unos con c = 0 (columnas extremas, que son adyacentes) → c̄; grupo de dos en la fila a = 1 → a·b̄. F = c̄ + a·b̄.')]


T = dict(
    n=10, id='digital', titulo='Electrónica digital combinacional', bloque='Sistemas electrónicos', saberes=['D2'],
    objetivo='Operar con sistemas de numeración, aplicar el álgebra de Boole y las leyes de De Morgan, obtener la función lógica de un problema a partir de su tabla de verdad, simplificarla con mapas de Karnaugh e implementarla con puertas, incluidas solo NAND o solo NOR.',
    flash=[
        'Binario: base 2; hexadecimal: base 16 (A = 10 … F = 15). 1101₂ = 13.',
        'Boole: a + 1 = 1; a·0 = 0; a + ā = 1; a·ā = 0; a + a·b = a.',
        'De Morgan: (a·b)‾ = ā + b̄; (a + b)‾ = ā·b̄.',
        'Forma canónica de minterms (suma de productos): un término por cada 1 de la tabla.',
        'Karnaugh: agrupa unos adyacentes en bloques de 1, 2, 4, 8 (lo más grandes posible); las variables que cambian desaparecen.',
    ],
    cero=[
        'Lo digital trabaja con dos estados: 0 (apagado) y 1 (encendido).',
        'Las puertas lógicas combinan entradas para dar una salida, como un razonamiento con «y», «o», «no».',
        'Un problema real (una alarma, un ascensor) se traduce a una tabla de verdad y de ahí a un circuito.',
    ],
    fondo=[
        ('Sistemas de numeración', r'''<p>En <b>binario</b> cada cifra (bit) vale una potencia de 2: 1101₂ = 8 + 4 + 0 + 1 = 13. Para pasar de decimal a binario se divide sucesivamente entre 2 y se leen los restos al revés. El <b>hexadecimal</b> agrupa los bits de cuatro en cuatro: 1101 0110₂ = D6₁₆ = 214. Con n bits se representan 2ⁿ valores (8 bits = 256). Códigos como BCD (cada cifra decimal en 4 bits) o ASCII asignan significados a combinaciones binarias.</p>'''),
        ('Álgebra de Boole y puertas', r'''<p>Variables de valor 0 o 1 y tres operaciones: suma lógica (OR, +), producto lógico (AND, ·) y negación (NOT, barra). Propiedades: conmutativa, asociativa, distributiva (también a + b·c = (a + b)·(a + c)), elemento neutro (a + 0 = a; a·1 = a), absorción (a + a·b = a) e idempotencia (a + a = a). <b>Leyes de De Morgan</b>: (a·b)‾ = ā + b̄ y (a + b)‾ = ā·b̄; permiten implementar cualquier función solo con NAND o solo con NOR (puertas universales). Puertas: NOT, AND, OR, NAND, NOR, XOR y XNOR, cada una con su tabla de verdad y su símbolo.</p>'''),
        ('De la tabla a la función', r'''<p>1) Identifica entradas y salidas y asigna 0/1 a cada estado. 2) Escribe la <b>tabla de verdad</b> con todas las combinaciones (2ⁿ filas). 3) Escribe la <b>forma canónica</b>: como suma de minterms (un producto por cada fila con salida 1, con la variable negada si vale 0) o como producto de maxterms (un factor por cada 0). 4) <b>Simplifica</b> con álgebra o con un <b>mapa de Karnaugh</b>: las casillas siguen el código Gray (00, 01, 11, 10), de modo que las adyacentes difieren en una sola variable, y los bordes opuestos también son adyacentes. Se agrupan los unos en rectángulos de 1, 2, 4 u 8 casillas, lo más grandes posible y con el menor número de grupos; en cada grupo desaparecen las variables que cambian. Las combinaciones imposibles (X) pueden usarse como 1 si ayudan.</p>'''),
        ('Circuitos combinacionales', r'''<p>Su salida depende solo de las entradas actuales. Integrados típicos: <b>codificador</b> (de 2ⁿ líneas a n bits), <b>decodificador</b> (de n bits a 2ⁿ líneas; por ejemplo, BCD a 7 segmentos), <b>multiplexor</b> (elige una de varias entradas según unas líneas de control), <b>demultiplexor</b>, <b>comparador</b> y <b>sumador</b> (semisumador: S = a ⊕ b, acarreo = a·b). Los <b>secuenciales</b> (biestables, contadores, registros) además tienen memoria.</p>
<div class="box trap"><b>Cuidado</b> En el mapa de Karnaugh las columnas van 00, 01, 11, 10 (no 10, 11). Si las pones en orden binario, los grupos salen mal.</div>'''),
    ],
    reel='t-t10-digital', sim=('karnaugh', 'Tabla de verdad y Karnaugh', 'Pulsa las salidas de la tabla de verdad: obtén la forma canónica y la función simplificada al momento.'),
    ejemplos=[
        dict(t='Simplificar', enun=r'''<p>Simplifica F(a, b, c) = Σm(0, 2, 4, 5, 6).</p>''',
             sol=r'''<p>Mapa de Karnaugh (ver figura): los minterms 0, 2, 4 y 6 tienen c = 0 → grupo de cuatro: <b>c̄</b>. Los minterms 4 y 5 tienen a = 1, b = 0 → <b>a·b̄</b>. F = <b>c̄ + a·b̄</b>.</p>'''),
        dict(t='Problema', enun=r'''<p>Un sistema de seguridad tiene tres sensores (a, b, c) y activa la alarma cuando al menos dos detectan algo. Obtén la función simplificada.</p>''',
             sol=r'''<p>Tabla: salida 1 en 011, 101, 110 y 111 → F = Σm(3, 5, 6, 7) = ā·b·c + a·b̄·c + a·b·c̄ + a·b·c. Karnaugh: tres grupos de dos que comparten el 111: <b>F = a·b + b·c + a·c</b> (función mayoría).</p>'''),
        dict(t='Solo NAND', enun=r'''<p>Implementa F = a·b + c·d solo con puertas NAND.</p>''',
             sol=r'''<p>Doble negación y De Morgan: F = ((a·b + c·d)‾)‾ = ((a·b)‾ · (c·d)‾)‾. Se necesitan <b>tres NAND</b> de dos entradas: dos que calculan (a·b)‾ y (c·d)‾ y una tercera que las combina.</p>'''),
    ],
    test=[
        dict(q='1011₂ en decimal es…', o=[
            ('11', True, '8 + 2 + 1.'),
            ('13', False, '1101.'),
            ('9', False, '1001.'),
            ('1011', False, 'Es binario.')]),
        dict(q='Según De Morgan, (a + b)‾ =', o=[
            ('ā·b̄', True, 'NOR = AND de negadas.'),
            ('ā + b̄', False, 'Eso es (a·b)‾.'),
            ('a·b', False, 'No.'),
            ('a ⊕ b', False, 'No.')]),
        dict(q='En el mapa de Karnaugh las columnas de dos variables se ordenan…', o=[
            ('00, 01, 11, 10', True, 'Código Gray.'),
            ('00, 01, 10, 11', False, 'Binario natural: no sirve.'),
            ('11, 10, 01, 00', False, 'No.'),
            ('Da igual', False, 'No.')]),
        dict(q='La salida de una XOR de dos entradas vale 1 cuando…', o=[
            ('Las entradas son distintas', True, 'a ⊕ b.'),
            ('Las dos son 1', False, 'AND.'),
            ('Alguna es 1', False, 'OR.'),
            ('Las dos son 0', False, 'NOR.')]),
    ],
    trucos=['Escribe la tabla con las filas en orden binario: así el número de fila es el minterm.', 'Los cuatro extremos de un mapa de 4 variables forman un grupo.', 'Comprueba la función simplificada con dos filas de la tabla.'],
    errores=['Ordenar el mapa en binario natural.', 'Hacer grupos de tres casillas.', 'Olvidar que los bordes opuestos son adyacentes.'],
    videos=[('Ur-LtXiB0Nk', 'Cómo simplificar funciones booleanas con el mapa de Karnaugh', 'Otro Duro Día...')],
    mas=r'''<p>Monta y prueba circuitos lógicos en el simulador libre <a href="https://circuitverse.org/simulator" rel="noopener" target="_blank">CircuitVerse</a> (funciona sin registrarse).</p>''',
)
