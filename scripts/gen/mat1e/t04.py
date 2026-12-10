from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 230, (0, 10), (0, 12), 34)
    P.axes([2, 4, 6, 8, 10], [3, 6, 9, 12])
    P.curve(lambda x: 1.2 * x, 0, 10, AC)
    P.curve(lambda x: 12 / x, 1, 10, C4)
    P.label(8.6, 11.3, 'directa: y = 1,2x', AC)
    P.label(6.4, 3.0, 'inversa: x·y = 12', C4)
    f1 = P.render('Proporcionalidad directa e inversa')
    rows = [('Calcular el p %', 'parte = total · p/100: 15 % de 80 = 12', AC), ('Aumento del p %', 'final = inicial · (1 + p/100)', C6), ('Descuento del p %', 'final = inicial · (1 − p/100)', C4),
            ('Encadenados', 'se multiplican los índices: 1,10 · 0,90 = 0,99', C2), ('Inverso', 'inicial = final : índice', C5), ('Reparto directo', 'se reparte en proporción a las partes', C3)]
    f2 = tabla(rows, x2=135, size=12.5, label='Porcentajes')
    return [('Dos formas de proporcionalidad', f1, 'Directa: si una magnitud se duplica, la otra también. Inversa: si una se duplica, la otra se reduce a la mitad.'),
            ('Porcentajes con índices', f2, 'Un aumento del 10 % y luego un descuento del 10 % no te deja igual: pierdes un 1 %.')]


T = dict(
    n=4, id='proporcionalidad', titulo='Proporcionalidad y porcentajes', bloque='Números', saberes=['A3', 'F2'],
    objetivo='Reconocer magnitudes directa e inversamente proporcionales, resolver problemas con la regla de tres y con repartos proporcionales, y calcular porcentajes, aumentos, descuentos y porcentajes encadenados.',
    flash=[
        r'Directa: \(\frac yx=k\) (constante). Inversa: \(x\cdot y=k\).',
        'Regla de tres: directa en cruz; inversa en línea.',
        'Reparto directamente proporcional: total ÷ suma de partes = valor de una parte.',
        r'Aumento del \(p\%\): multiplicar por \(1+\frac p{100}\). Descuento: por \(1-\frac p{100}\).',
        'Porcentajes encadenados: multiplicar los índices.',
    ],
    cero=[
        'Si un kilo de tomates cuesta 2 €, tres kilos cuestan 6 €: proporción directa.',
        'Si más personas pintan una pared, tardan menos: proporción inversa.',
        'Las rebajas y el IVA son porcentajes.',
    ],
    fondo=[
        ('Magnitudes proporcionales', r'''<p>Dos magnitudes son <b>directamente proporcionales</b> si al multiplicar una por un número la otra queda multiplicada por el mismo número; su cociente es constante (la <b>constante de proporcionalidad</b>). Son <b>inversamente proporcionales</b> si al multiplicar una la otra queda dividida; su producto es constante. No todas las relaciones son proporcionales: la edad y la altura de una persona, por ejemplo, no lo son.</p>'''),
        ('Regla de tres y repartos', r'''<p>Directa: si 4 kg de limones cuestan 3,20 €, 7 kg cuestan \(x=\frac{7\cdot3,20}4=5,60\) €. Inversa: si 3 grifos llenan una balsa de riego en 8 h, 4 grifos tardan \(x=\frac{3\cdot8}4=6\) h. En un <b>reparto directamente proporcional</b> de 900 € entre 2, 3 y 4 partes: \(900:9=100\) € por parte → 200, 300 y 400 €.</p>'''),
        ('Porcentajes', r'''<p>El \(p\%\) de una cantidad es \(\text{cantidad}\cdot\frac p{100}\). Para aumentos y descuentos usa el <b>índice de variación</b>: una camiseta de 25 € con un 20 % de descuento cuesta \(25\cdot0,80=20\) €. Si el precio sube un 10 % y después baja un 10 %, el índice total es \(1,10\cdot0,90=0,99\): baja un 1 %. Para recuperar el precio inicial se <b>divide</b> entre el índice: si con IVA (21 %) paga 60,50 €, sin IVA era \(60,50:1,21=50\) €.</p>
<div class="box trap"><b>Cuidado</b> Los porcentajes encadenados no se suman: se multiplican sus índices.</div>'''),
    ],
    reel='m1-t4-proporcionalidad', sim=('regla3', 'Regla de tres', 'Elige si la proporcionalidad es directa o inversa, escribe tres datos y verás el cuarto paso a paso.'),
    ejemplos=[
        dict(t='Inversa', enun='Un camión transporta la cosecha de melones en 12 viajes cargando 3 t. ¿Cuántos viajes necesita uno que carga 4 t?',
             sol=r'<p>Más carga, menos viajes: inversa. \(x=\frac{12\cdot3}4\).</p><p class="sol-ok">9 viajes.</p>'),
        dict(t='Reparto', enun='Tres amigas ponen 10, 15 y 25 € para comprar lotería de Navidad y les tocan 200 €. ¿Cuánto corresponde a cada una?',
             sol=r'<p>Total aportado: 50 €. Cada euro aportado recibe \(200:50=4\) €.</p><p class="sol-ok">40, 60 y 100 €.</p>'),
        dict(t='Encadenados', enun='Un móvil de 300 € sube un 15 % y en rebajas baja un 20 %. ¿Cuál es el precio final y la variación total?',
             sol=r'<p>Índice total: \(1,15\cdot0,80=0,92\).</p><p class="sol-ok">\(300\cdot0,92=276\) €; baja un 8 %.</p>'),
    ],
    test=[
        dict(q='El número de obreros y el tiempo que tardan en hacer una obra son magnitudes…', o=[
            ('inversamente proporcionales', True, 'Más obreros, menos tiempo.'),
            ('directamente proporcionales', False, 'No.'),
            ('no relacionadas', False, 'Sí lo están.'),
            ('iguales', False, 'No.')]),
        dict(q='El 30 % de 250 es…', o=[
            ('75', True, '250 · 0,30.'),
            ('30', False, 'No.'),
            ('83,3', False, 'No.'),
            ('7,5', False, 'Revisa la coma.')]),
        dict(q='Para aumentar un 21 % se multiplica por…', o=[
            ('1,21', True, '1 + 0,21.'),
            ('0,21', False, 'Eso da solo el aumento.'),
            ('0,79', False, 'Eso es un descuento.'),
            ('21', False, 'No.')]),
        dict(q='Una subida del 10 % y una bajada del 10 % equivalen a…', o=[
            ('una bajada del 1 %', True, '1,1 · 0,9 = 0,99.'),
            ('quedarse igual', False, 'Error típico.'),
            ('una subida del 1 %', False, 'No.'),
            ('una bajada del 20 %', False, 'No.')]),
    ],
    trucos=['Antes de calcular, pregúntate: ¿más es más (directa) o más es menos (inversa)?', 'Porcentaje → índice → multiplica.', 'Para quitar el IVA, divide entre 1,21.'],
    errores=['Usar la regla de tres directa en un problema inverso.', 'Sumar porcentajes encadenados.', 'Restar el 21 % para quitar el IVA.'],
    videos=[('qsZs4ZvUS-M', 'Problemas de proporcionalidad directa e inversa', 'Matemáticas para secu')],
    mas=r'''<p>Compara en dos supermercados el precio por kilo de un mismo producto en distintos formatos. ¿El paquete grande siempre sale más barato? Calcula el porcentaje de diferencia.</p>''',
)
