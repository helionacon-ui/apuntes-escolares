from svgs import *


def figs():
    P = Plot(400, 320, (-0.6, 11), (-0.6, 11), 34).axes([2, 4, 6, 8, 10], [2, 4, 6, 8, 10], 'x', 'y')
    poly = [(0, 0), (7, 0), (7, 2), (6, 4), (0, 10)]
    P.raw('<polygon points="' + ' '.join(f'{P.X(x):.1f},{P.Y(y):.1f}' for x, y in poly) + f'" fill="{AC}" opacity=".18"/>')
    P.seg(0, 10, 10, 0, C3, 2).seg(5, 6, 8, 0, C4, 2).seg(7, 0, 7, 10.5, C2, 2)
    P.label(9.3, 1.6, 'x + y = 10', C3, 12).label(4.3, 7.8, '2x + y = 16', C4, 12).label(7.2, 9.5, 'x = 7', C2, 12, 'start')
    for (x, y) in poly:
        P.dot(x, y, FG, 4)
    P.dot(6, 4, C6, 7, '(6, 4) máx.', 10, -6)
    P.seg(2.5, 9.25, 8.5, 0.25, C6, 1.6, '6 5')
    f1 = P.render('Región factible con sus vértices y una recta de nivel de la función objetivo')
    b = ''
    rows = [('1. Incógnitas', 'x = ha de lechuga, y = ha de alcachofa'), ('2. Función objetivo', 'B = 3000x + 2000y → máx.'),
            ('3. Restricciones', 'x + y ≤ 10 · 2x + y ≤ 16 · x ≤ 7 · x, y ≥ 0'), ('4. Región y vértices', 'dibuja y corta las rectas'),
            ('5. Evalúa', 'B en cada vértice: el mayor gana')]
    for i, (a, t) in enumerate(rows):
        y = 16 + i * 46
        b += f'<rect x="8" y="{y}" width="394" height="38" rx="10" fill="{AC}" opacity=".08"/>'
        b += txt(18, y + 25, a, AC, 14, 'start', True) + txt(170, y + 25, t, FG, 13, 'start')
    f2 = svg(410, 250, b, 'Los cinco pasos de un problema de programación lineal')
    return [('Región factible', f1, 'El óptimo está siempre en un vértice (o en un lado entero). La línea discontinua es una recta de nivel \\(B=\\text{cte}\\): al desplazarla, el último punto que toca es el máximo.'),
            ('Método en cinco pasos', f2, 'Siempre el mismo orden: así no se olvida ninguna restricción.')]


T = dict(
    n=3, id='programacion-lineal', titulo='Programación lineal', bloque='Álgebra', saberes=['D3', 'D4', 'D2', 'F2'],
    objetivo='Plantear problemas de optimización con restricciones lineales, dibujar la región factible, hallar sus vértices y encontrar el máximo o el mínimo de la función objetivo.',
    flash=[
        'Incógnitas \\(x, y\\); función objetivo \\(F=ax+by\\) (máx. o mín.); restricciones: inecuaciones lineales.',
        'Cada inecuación es un semiplano: dibuja la recta y prueba un punto (el \\((0,0)\\) si no está en ella).',
        'Región factible = intersección de todos los semiplanos.',
        'El óptimo está en un vértice: evalúa \\(F\\) en todos.',
        'Si dos vértices empatan, todo el lado entre ellos es solución (infinitas soluciones).',
    ],
    cero=[
        'Una cooperativa de Torre-Pacheco quiere decidir cuántas hectáreas plantar de lechuga y de alcachofa. No puede plantar lo que quiera: tiene un límite de tierra, de jornadas de trabajo y de lo que acepta el mercado. Dentro de esos límites, busca ganar lo máximo posible.',
        'Eso es programación lineal: elegir la mejor opción entre todas las que cumplen unas condiciones. Las condiciones dibujan una zona del plano (la región factible) y la ganancia es una función que queremos hacer lo más grande (o el coste, lo más pequeño).',
        'El gran descubrimiento es que la mejor opción siempre está en una esquina de esa zona. Así, en lugar de probar infinitos puntos, basta con probar unos pocos vértices.',
    ],
    fondo=[
        ('Plantear el problema', r'''<ol class="pasos"><li>Incógnitas con unidades: «\(x\) = n.º de …».</li><li>Función objetivo: lo que se gana o se gasta, \(F(x,y)=ax+by\). Di si es máximo o mínimo.</li><li>Restricciones: «como máximo» \(\le\), «al menos» \(\ge\), «no más que el doble» \(x\le2y\). No olvides \(x\ge0\), \(y\ge0\).</li></ol>
<div class="box trap"><b>Cuidado</b> «Al menos el doble de \(x\) que de \(y\)» es \(x\ge2y\), no \(2x\ge y\). Comprueba con un ejemplo numérico.</div>'''),
        ('Región factible', r'''<p>Para cada restricción dibuja la recta (dos puntos, por ejemplo los cortes con los ejes) y decide el lado probando un punto. La región factible es lo que cumple todo; puede ser <b>acotada</b> (un polígono) o <b>no acotada</b>.</p>'''),
        ('Vértices', r'''<p>Cada vértice es el corte de dos rectas frontera: resuelve el sistema 2 × 2. Comprueba que el punto cumple el resto de restricciones; si no, no es vértice.</p>'''),
        ('Teorema fundamental y casos especiales', r'''<p>Si la región es acotada, \(F\) alcanza su máximo y su mínimo en vértices. Evalúa \(F\) en todos (o desplaza una recta de nivel \(ax+by=k\)).</p>
<ul><li><b>Infinitas soluciones</b>: dos vértices consecutivos dan el mismo valor óptimo → todo el segmento.</li><li><b>Región no acotada</b>: puede no existir máximo (pero sí mínimo, o al revés).</li><li><b>Soluciones enteras</b>: si las incógnitas son personas o unidades, el vértice debe tener coordenadas enteras o hay que buscar los puntos enteros cercanos.</li></ul>
<div class="box key"><b>Idea clave</b> Una tabla «vértice | F» es la forma más clara de presentar la solución en un examen.</div>'''),
    ],
    reel='mc-t3-plineal', sim=('plineal', 'Región factible y recta de nivel', 'Cambia los coeficientes de la función objetivo: el simulador marca el vértice óptimo y desplaza la recta de nivel.'),
    ejemplos=[
        dict(t='Cooperativa de Torre-Pacheco (máximo)', enun=r'Una cooperativa dispone de 10 ha para lechuga y alcachofa. Cada hectárea de lechuga necesita 2 cientos de jornadas y cada una de alcachofa 1; hay 16 cientos de jornadas. Por contratos, no puede plantar más de 7 ha de lechuga. Gana 3000 € por hectárea de lechuga y 2000 € por hectárea de alcachofa. ¿Cuánto debe plantar de cada una?',
             sol=r'''<p>\(x\) = ha de lechuga, \(y\) = ha de alcachofa. Máx. \(B=3000x+2000y\) con \(x+y\le10\), \(2x+y\le16\), \(x\le7\), \(x,y\ge0\).</p>
<p>Vértices: \((0,0)\), \((7,0)\), \((7,2)\) [\(x=7\) y \(2x+y=16\)], \((6,4)\) [\(x+y=10\) y \(2x+y=16\)], \((0,10)\).</p>
<table class="tabla"><tr><th>Vértice</th><td>(0,0)</td><td>(7,0)</td><td>(7,2)</td><td>(6,4)</td><td>(0,10)</td></tr><tr><th>B (€)</th><td>0</td><td>21000</td><td>25000</td><td><b>26000</b></td><td>20000</td></tr></table>
<p class="sol-ok">6 ha de lechuga y 4 de alcachofa: beneficio máximo de 26000 €.</p>'''),
        dict(t='Pienso para una granja (mínimo, región no acotada)', enun=r'Una granja de Lorca mezcla dos piensos. Cada kg del pienso A aporta 1 unidad de proteína y 1 de fibra; cada kg del B, 1 de proteína y 3 de fibra. Necesita al menos 6 unidades de proteína y 12 de fibra. El kg de A cuesta 2 € y el de B 3 €. ¿Qué mezcla es la más barata?',
             sol=r'''<p>Mín. \(C=2x+3y\) con \(x+y\ge6\), \(x+3y\ge12\), \(x,y\ge0\). Región no acotada; vértices \((0,6)\), \((3,3)\), \((12,0)\).</p>
<p>\(C(0,6)=18\), \(C(3,3)=15\), \(C(12,0)=24\). Como los coeficientes son positivos, al alejarse el coste crece: el mínimo existe.</p><p class="sol-ok">3 kg de cada pienso: coste mínimo de 15 €.</p>'''),
        dict(t='Infinitas soluciones', enun=r'En la región del ejemplo 1, maximiza \(F=x+y\).',
             sol=r'''<p>\(F(6,4)=10\) y \(F(0,10)=10\), los demás vértices dan menos. Empatan dos vértices consecutivos.</p><p class="sol-ok">Máximo 10 en todos los puntos del segmento que une \((6,4)\) y \((0,10)\) (la recta \(x+y=10\) es frontera).</p>'''),
    ],
    test=[
        dict(q='«Se fabrican al menos el doble de sillas (x) que de mesas (y)» se escribe…', o=[
            ('\\(x\\ge2y\\)', True, 'Si y = 3 mesas, x debe ser 6 o más.'),
            ('\\(2x\\ge y\\)', False, 'Prueba con y = 3: permitiría x = 2.'),
            ('\\(x\\le2y\\)', False, 'Eso es «como mucho el doble».'),
            ('\\(y\\ge2x\\)', False, 'Cambia los papeles.')]),
        dict(q='En una región factible acotada, el máximo de \\(F\\)…', o=[
            ('Se alcanza en un vértice (o en un lado entero)', True, 'Es el teorema fundamental.'),
            ('Está siempre en el centro', False, 'En el interior F siempre puede crecer moviéndose.'),
            ('Está en el origen', False, 'Solo si F es decreciente en todas direcciones.'),
            ('Puede no existir', False, 'En una región acotada siempre existe.')]),
        dict(q='Para saber qué lado de \\(2x+y\\le16\\) es el bueno…', o=[
            ('Pruebas un punto, por ejemplo (0, 0): 0 ≤ 16, es el lado del origen', True, 'Un punto de prueba basta.'),
            ('Siempre es el lado de arriba', False, 'Depende de la desigualdad y de los coeficientes.'),
            ('Siempre es el lado de la derecha', False, 'No hay regla fija.'),
            ('Ningún lado: es solo la recta', False, 'Una inecuación es un semiplano.')]),
        dict(q='Las incógnitas son trabajadores y el vértice óptimo es (2,5; 4). Entonces…', o=[
            ('Hay que buscar los puntos enteros de la región cerca del vértice', True, 'No se contrata media persona.'),
            ('La solución es 2,5 trabajadores', False, 'No tiene sentido en el contexto.'),
            ('Se redondea siempre hacia arriba', False, 'Podría salirse de la región.'),
            ('El problema no tiene solución', False, 'Sí la tiene, con números enteros.')]),
    ],
    trucos=['Haz el dibujo con escala y regla: los vértices se ven antes de calcularlos.', 'Presenta siempre la tabla de vértices y valores.', 'Escribe la respuesta con las palabras del enunciado («6 ha de lechuga…»).'],
    errores=['Olvidar \\(x\\ge0\\), \\(y\\ge0\\).', 'Tomar como vértice el corte de dos rectas que está fuera de la región.', 'Dar solo el punto y no el valor óptimo (o al revés).'],
    videos=[('c7xzPtdkX24', 'Programación lineal explicada con claridad', 'lasmatematicas.es'),
            ('kkmnh3yRJ1s', 'Ejercicios de programación lineal de selectividad', 'profesor10demates')],
    mas=r'''<p>La programación lineal nació en la Segunda Guerra Mundial para organizar suministros. George Dantzig inventó en 1947 el <b>método símplex</b>, que resuelve problemas con miles de variables, y Leonid Kantoróvich ganó el Nobel de Economía en 1975 por usarla para asignar recursos. Hoy planifica rutas de reparto, horarios de trenes y dietas de hospitales.</p>''',
)
