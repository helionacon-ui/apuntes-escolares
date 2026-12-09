from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 280, (0, 20), (0, 2800), pad=40)
    P.axes(xt=[5, 10, 15, 20], yt=[1000, 2000], xl='años', yl='€')
    P.curve(lambda t: 1000 + 1000 * 0.05 * t, c=C3)
    P.curve(lambda t: 1000 * 1.05 ** t, c=AC)
    P.label(19.5, 1700, 'simple', C3, 13, 'end', True)
    P.label(16.5, 2550, 'compuesto', AC, 13, 'end', True)
    f1 = P.render('1000 euros al 5 por ciento: interés simple frente a compuesto')
    rows = [('Aumento r %', 'multiplicar por 1 + r/100', C6), ('Disminución r %', 'multiplicar por 1 − r/100', C4),
            ('Encadenados', 'multiplicar los índices', AC), ('Interés simple', 'I = C · r · t / 100', C3), ('Interés compuesto', 'Cf = C · (1 + r/100)ᵗ', C5)]
    f2 = tabla(rows, x2=160, size=12.5, label='Porcentajes e interés')
    return [('Simple frente a compuesto', f1, 'En el compuesto los intereses también generan intereses: la diferencia crece con el tiempo.'),
            ('Fórmulas clave', f2, 'Casi todo se reduce a multiplicar por un índice de variación.')]


T = dict(
    n=8, id='finanzas', titulo='Porcentajes e interés', bloque='Números', saberes=['A3'],
    objetivo='Calcular aumentos y disminuciones porcentuales y encadenados con el índice de variación, resolver problemas de IVA y rebajas, y comparar el interés simple y el compuesto.',
    flash=[
        r'Subir un 21 %: \(\times1,21\). Bajar un 15 %: \(\times0,85\).',
        'Porcentajes encadenados: se multiplican los índices, no se suman los porcentajes.',
        r'Recuperar el precio inicial: dividir entre el índice.',
        r'Interés simple: \(I=\frac{C\cdot r\cdot t}{100}\).',
        r'Interés compuesto: \(C_f=C\left(1+\frac{r}{100}\right)^t\).',
    ],
    cero=[
        'Un porcentaje es una fracción con denominador 100: 25 % = 25/100 = 1/4.',
        'Subir un 10 % es pagar el 110 %; bajar un 10 % es pagar el 90 %.',
        'Si ahorras, el banco te paga intereses; si pides un préstamo, los pagas tú.',
    ],
    fondo=[
        ('Índice de variación', r'''<p>Para aplicar una variación porcentual se multiplica por el <b>índice</b>: \(1+\frac r{100}\) si sube, \(1-\frac r{100}\) si baja. Unas zapatillas de 80 € rebajadas un 30 % cuestan \(80\cdot0,7=56\) €. Si conoces el precio final y quieres el inicial, divides: un artículo de 60,50 € con IVA del 21 % cuesta sin IVA \(60,5:1,21=50\) €.</p>'''),
        ('Porcentajes encadenados', r'''<p>Si un precio sube un 20 % y luego baja un 20 %, el índice total es \(1,2\cdot0,8=0,96\): ha <b>bajado</b> un 4 %, no se queda igual. Los porcentajes sucesivos se multiplican, porque cada uno se aplica sobre una cantidad distinta.</p>'''),
        ('Interés simple y compuesto', r'''<p>En el <b>interés simple</b>, los intereses de cada año se calculan sobre el capital inicial: 1000 € al 5 % durante 10 años dan \(1000\cdot0,05\cdot10=500\) € de intereses. En el <b>compuesto</b>, los intereses se suman al capital y producen nuevos intereses: \(1000\cdot1,05^{10}\approx1628,89\) €. Si el periodo es menor que un año (meses), se divide el tipo entre 12 y se cuentan meses.</p><p>Lo mismo funciona al revés con las deudas: un préstamo o una compra a plazos con un tipo alto puede encarecer mucho lo que compras. Compara siempre la TAE.</p>
<div class="box trap"><b>Cuidado</b> Un 50 % de descuento y luego otro 50 % no es gratis: es pagar el 25 %.</div>'''),
    ],
    reel='m3-t8-finanzas', sim=('interes', 'Interés compuesto y préstamos', 'Cambia el capital, el tipo y el tiempo y compara el crecimiento.'),
    ejemplos=[
        dict(t='Rebajas', enun=r'Una tienda de Cartagena rebaja un 25 % unos auriculares que costaban 64 €. ¿Cuánto cuestan ahora?',
             sol=r'''<p>Índice \(1-0,25=0,75\); \(64\cdot0,75\).</p><p class="sol-ok">48 €.</p>'''),
        dict(t='Encadenados', enun=r'El precio de un abono sube un 10 % un año y un 5 % el siguiente. ¿Qué porcentaje ha subido en total?',
             sol=r'''<p>\(1,10\cdot1,05=1,155\).</p><p class="sol-ok">Un 15,5 % (no un 15 %).</p>'''),
        dict(t='Interés compuesto', enun=r'Ingresas 2000 € al 3 % anual compuesto. ¿Cuánto tendrás a los 5 años?',
             sol=r'''<p>\(2000\cdot1,03^5=2000\cdot1,159274\ldots\)</p><p class="sol-ok">Unos 2318,55 €.</p>'''),
    ],
    test=[
        dict(q='Para calcular el precio con un IVA del 21 % se multiplica por…', o=[
            ('1,21', True, '100 % + 21 %.'),
            ('0,21', False, 'Eso da solo el IVA.'),
            ('21', False, 'No.'),
            ('0,79', False, 'Eso sería un descuento del 21 %.')]),
        dict(q='Si un precio sube un 50 % y después baja un 50 %, en total…', o=[
            ('baja un 25 %', True, '1,5 · 0,5 = 0,75.'),
            ('se queda igual', False, 'Los porcentajes no se compensan.'),
            ('sube un 25 %', False, 'El índice total es menor que 1.'),
            ('baja un 50 %', False, 'No.')]),
        dict(q='Un objeto cuesta 90 € tras una rebaja del 10 %. Antes costaba…', o=[
            ('100 €', True, '90 : 0,9.'),
            ('99 €', False, 'No se suma el 10 % de 90.'),
            ('81 €', False, 'Eso es rebajarlo otra vez.'),
            ('110 €', False, 'No.')]),
        dict(q='Con el mismo tipo y más de un año, el interés compuesto da…', o=[
            ('más que el simple', True, 'Los intereses generan intereses.'),
            ('lo mismo que el simple', False, 'Solo a 1 año.'),
            ('menos que el simple', False, 'No.'),
            ('siempre el doble', False, 'No.')]),
    ],
    trucos=['Piensa siempre en el índice: sube → mayor que 1, baja → menor que 1.', 'Para el precio original, divide entre el índice.', 'Regla del 72: al r % compuesto, el capital se duplica en unos 72/r años.'],
    errores=['Sumar porcentajes sucesivos.', 'Calcular el precio sin IVA restando el 21 % del precio final.', 'Usar años con un tipo mensual.'],
    videos=[('VNDShJ3vx3A', 'Interés compuesto', 'Pedro Diaz Romo')],
    mas=r'''<p>La «regla del 72» es una aproximación: compruébala con la calculadora para el 3 %, el 6 % y el 9 %. ¿En qué casos funciona mejor?</p>''',
)
