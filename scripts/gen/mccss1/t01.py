from svgs import *
from ._fig import tabla


def figs():
    b = ''
    vals = [('Precio inicial', 100, MU), ('+10 %', 110, C6), ('−10 %', 99, C4)]
    for k, (n, v, c) in enumerate(vals):
        x = 40 + k * 130
        h = v * 1.6
        b += f'<rect x="{x}" y="{200 - h}" width="80" height="{h}" rx="6" fill="{c}" opacity=".35" stroke="{c}"/>'
        b += txt(x + 40, 190 - h, nf(v, 0) + ' €', c, 15, bold=True) + txt(x + 40, 222, n, FG, 13)
    b += txt(215, 250, 'Subir un 10 % y bajar un 10 % no deja el precio igual: 100 · 1,1 · 0,9 = 99', MU, 12.5)
    f1 = svg(430, 262, b, 'Un aumento del 10 % seguido de una bajada del 10 % deja 99 €')
    rows = [('Aumento r %', 'multiplica por 1 + r/100', C6), ('Disminución r %', 'multiplica por 1 − r/100', C4), ('Encadenados', 'se multiplican los índices', AC),
            ('Porcentaje de variación', '(final − inicial)/inicial · 100', C2), ('Error absoluto', '|real − aproximado|', C3), ('Error relativo', 'error absoluto / |real|', C5)]
    f2 = tabla(rows, x2=180, size=13, label='Porcentajes y errores')
    return [('Aumentos y disminuciones encadenados', f1, 'Los porcentajes no se suman: se multiplican los índices de variación.'),
            ('Porcentajes y errores', f2, 'El índice de variación convierte cualquier porcentaje en una multiplicación.')]


T = dict(
    n=1, id='numeros', titulo='Números reales y porcentajes', bloque='Números', saberes=['A1', 'D5'],
    objetivo='Usar los números reales con la precisión adecuada, controlar errores de aproximación, trabajar con notación científica y resolver problemas de porcentajes encadenados en contextos sociales y económicos.',
    flash=[
        r'Índice de variación: aumento del \(r\,\%\) → \(\times(1+\frac r{100})\); disminución → \(\times(1-\frac r{100})\).',
        'Variaciones encadenadas: se multiplican los índices.',
        r'Error absoluto \(E_a=|x-\tilde x|\); relativo \(E_r=\frac{E_a}{|x|}\).',
        r'Notación científica: \(a\cdot10^n\) con \(1\le|a|<10\).',
        'Intervalos: [a, b] incluye extremos; (a, b) no.',
    ],
    cero=[
        'Un porcentaje es una fracción de 100: el 21 % de IVA son 21 céntimos de cada euro.',
        'Si algo sube y luego baja el mismo porcentaje, no vuelve al precio inicial.',
        'Al redondear se comete un error; hay que saber cuánto.',
    ],
    fondo=[
        ('Números reales y aproximaciones', r'''<p>Los números reales incluyen los racionales (fracciones, decimales exactos o periódicos) y los irracionales (\(\sqrt2,\pi\)). En la vida real casi siempre se trabaja con aproximaciones: un precio con dos decimales, una población redondeada a miles. Redondear 1 248 763 habitantes a 1,25 millones da un error absoluto de 1237 y un error relativo del 0,1 %. La <b>notación científica</b> facilita los números grandes: la deuda de un país de 1,5 billones de euros es \(1{,}5\cdot10^{12}\) €.</p>'''),
        ('Porcentajes e índices de variación', r'''<p>Calcular el \(r\,\%\) de una cantidad es multiplicarla por \(\frac r{100}\). Para aumentarla un \(r\,\%\), se multiplica por el <b>índice de variación</b> \(1+\frac r{100}\); para disminuirla, por \(1-\frac r{100}\). Un abrigo de 80 € con un 25 % de descuento cuesta \(80\cdot0{,}75=60\) €. Para saber el precio antes del IVA (21 %), se divide: \(121/1{,}21=100\) €.</p>'''),
        ('Variaciones encadenadas', r'''<p>Si un alquiler en Cartagena sube un 8 % un año y un 5 % el siguiente, el índice total es \(1{,}08\cdot1{,}05=1{,}134\): ha subido un <b>13,4 %</b>, no un 13 %. Por eso subir un 10 % y bajar un 10 % deja \(1{,}1\cdot0{,}9=0{,}99\), un 1 % menos. El porcentaje de variación entre dos valores es \(\frac{\text{final}-\text{inicial}}{\text{inicial}}\cdot100\).</p>'''),
        ('Porcentajes en los medios', r'''<p>Hay que leer los porcentajes con espíritu crítico: «el paro baja un 2 %» puede significar 2 puntos porcentuales (de 12 % a 10 %) o un 2 % del valor (de 12 % a 11,76 %). Un aumento del 100 % es duplicar; una bajada del 100 % es llegar a 0. Y un porcentaje sin decir de qué total es casi siempre engañoso.</p>
<div class="box trap"><b>Cuidado</b> Los porcentajes sucesivos no se suman: se multiplican los índices.</div>'''),
    ],
    reel='c1-t1-porcentajes', sim=('porcentaje', 'Porcentajes encadenados', 'Aplica hasta tres variaciones seguidas a un precio y compara el resultado con sumar los porcentajes.'),
    ejemplos=[
        dict(t='Encadenados', enun='El precio de la vivienda en Cartagena sube un 8 % un año y un 5 % el siguiente. ¿Cuál es la subida total?',
             sol=r'''<p>Índice total \(=1{,}08\cdot1{,}05=1{,}134\).</p><p class="sol-ok">Ha subido un 13,4 %.</p>'''),
        dict(t='Precio sin IVA', enun='Una factura con IVA del 21 % es de 363 €. ¿Cuál era el importe sin IVA y cuánto es el IVA?',
             sol=r'''<p>\(363/1{,}21=300\) €.</p><p class="sol-ok">300 € sin IVA y 63 € de IVA.</p>'''),
        dict(t='Errores', enun=r'Se aproxima \(\sqrt{10}=3{,}16227\ldots\) por 3,16. Calcula el error absoluto y el relativo.',
             sol=r'''<p>\(E_a=|3{,}16227-3{,}16|\approx0{,}00228\); \(E_r=\frac{0{,}00228}{3{,}16227}\approx0{,}00072\).</p><p class="sol-ok">\(E_a\approx0{,}0023\), \(E_r\approx0{,}07\,\%\).</p>'''),
    ],
    test=[
        dict(q='Un producto baja un 20 % y luego sube un 20 %. Respecto al precio inicial…', o=[('baja un 4 %', True, '0,8 · 1,2 = 0,96.'), ('queda igual', False, 'Los índices se multiplican.'), ('sube un 4 %', False, 'No.'), ('baja un 40 %', False, 'No.')]),
        dict(q='El índice de variación de una rebaja del 15 % es…', o=[('0,85', True, '1 − 0,15.'), ('1,15', False, 'Es un aumento.'), ('0,15', False, 'Es la parte rebajada.'), ('15', False, 'No.')]),
        dict(q=r'\(0{,}00042\) en notación científica es…', o=[(r'\(4{,}2\cdot10^{-4}\)', True, 'Cuatro posiciones.'), (r'\(42\cdot10^{-5}\)', False, 'La parte entera debe estar entre 1 y 10.'), (r'\(4{,}2\cdot10^{4}\)', False, 'Exponente negativo.'), (r'\(0{,}42\cdot10^{-3}\)', False, 'No es la forma científica.')]),
        dict(q='El paro pasa del 12 % al 10 %. Ha bajado…', o=[('2 puntos porcentuales (un 16,7 %)', True, '2/12 ≈ 0,167.'), ('un 2 %', False, 'Son puntos, no un 2 %.'), ('un 20 %', False, '2/10 no: se divide entre el inicial.'), ('un 10 %', False, 'No.')]),
    ],
    trucos=['Convierte cada porcentaje en su índice y multiplica.', 'Para deshacer un aumento, divide por el índice, no restes el porcentaje.', 'Pregunta siempre: ¿porcentaje de qué?'],
    errores=['Sumar porcentajes sucesivos.', 'Quitar el IVA restando el 21 %.', 'Confundir puntos porcentuales con porcentaje.'],
    videos=[('VNDShJ3vx3A', 'Interés compuesto', 'Pedro Diaz Romo')],
    mas=r'''<p>El Instituto Nacional de Estadística publica el IPC (índice de precios de consumo) cada mes. Busca la variación anual y calcula cuánto ha perdido de poder de compra un sueldo que no ha subido.</p>''',
)
