from svgs import *
from ._fig import tabla


def figs():
    P = Plot(430, 290, (0, 21), (0, 2.8), pad=40)
    P.axes(xt=[5, 10, 15, 20], yt=[1, 1.5, 2, 2.5], xl='años', yl='× C₀')
    P.curve(lambda t: 1 + 0.05 * t, 0, 20, c=C2)
    P.curve(lambda t: 1.05 ** t, 0, 20, c=AC)
    P.label(20.5, 1.72, 'simple: 1 + 0,05t', C2, 12.5, 'end'); P.label(14, 2.45, 'compuesto: 1,05ᵗ', AC, 12.5, 'end')
    f1 = P.render('Crecimiento de un capital al 5 % con interés simple y compuesto')
    rows = [('Interés simple', 'Cf = C₀(1 + i·t)', C2), ('Interés compuesto', 'Cf = C₀(1 + i)ᵗ', AC), ('Periodos n por año', 'Cf = C₀(1 + i/n)ⁿᵗ', C3),
            ('TAE', '(1 + i/n)ⁿ − 1', C4), ('Cuota de un préstamo', 'a = C·i / (1 − (1 + i)⁻ⁿ)', C5), ('Ahorro periódico', 'C = a·((1 + i)ⁿ − 1)/i', C6)]
    f2 = tabla(rows, x2=170, size=13, label='Fórmulas de matemática financiera')
    return [('Simple frente a compuesto', f1, 'El compuesto genera intereses sobre los intereses: a largo plazo, la diferencia es enorme.'),
            ('Fórmulas financieras', f2, 'i es el tipo por periodo: si es mensual, divide el anual entre 12.')]


T = dict(
    n=2, id='financiera', titulo='Matemática financiera', bloque='Números', saberes=['A2', 'C5'],
    objetivo='Calcular intereses simples y compuestos, comparar productos con la TAE, entender la inflación y calcular cuotas de préstamos y planes de ahorro.',
    flash=[
        r'Simple: \(C_f=C_0(1+i\,t)\). Compuesto: \(C_f=C_0(1+i)^t\).',
        r'Con \(n\) periodos al año: \(C_f=C_0\left(1+\frac in\right)^{nt}\).',
        r'TAE \(=\left(1+\frac in\right)^n-1\): permite comparar ofertas.',
        r'Cuota de un préstamo (sistema francés): \(a=\frac{C\cdot i}{1-(1+i)^{-n}}\).',
        'Inflación: el dinero pierde poder adquisitivo; valor real = valor nominal / índice de precios.',
    ],
    cero=[
        'El interés es lo que te paga el banco por guardar tu dinero, o lo que pagas tú si te presta.',
        'En el interés compuesto, los intereses se suman al capital y producen nuevos intereses.',
        'Un préstamo se devuelve en cuotas iguales que incluyen una parte de intereses y otra de capital.',
    ],
    fondo=[
        ('Interés simple y compuesto', r'''<p>En el <b>interés simple</b>, los intereses se calculan siempre sobre el capital inicial: 3000 € al 4 % anual durante 2 años generan \(3000\cdot0{,}04\cdot2=240\) €. En el <b>compuesto</b>, se acumulan: 5000 € al 3 % durante 4 años dan \(5000\cdot1{,}03^4=5627{,}54\) €. Para despejar el tiempo se usan logaritmos: ¿cuándo se duplica un capital al 5 %? \(1{,}05^t=2\Rightarrow t=\frac{\ln2}{\ln1{,}05}\approx14{,}2\) años.</p>'''),
        ('Tipos nominales y TAE', r'''<p>Los bancos anuncian un tipo nominal anual (TIN) pero pueden liquidar intereses cada mes. Al 3 % nominal con capitalización mensual, cada mes se aplica el 0,25 % y al cabo del año el capital crece \((1{,}0025)^{12}-1=3{,}04\,\%\): esa es la <b>TAE</b> (tasa anual equivalente), que incluye también comisiones y es la que debe compararse entre ofertas.</p>'''),
        ('Préstamos y ahorro', r'''<p>En un préstamo con cuotas constantes (sistema francés), la cuota es \(a=\frac{C\,i}{1-(1+i)^{-n}}\), con \(i\) el tipo por periodo y \(n\) el número de cuotas. Una hipoteca de 120 000 € a 25 años al 3 % anual (0,25 % mensual, 300 cuotas) da una cuota de 569,05 €; en total se pagan unos 50 716 € de intereses. Al principio las cuotas son casi todo intereses; al final, casi todo capital. Para un <b>plan de ahorro</b> con aportaciones \(a\) al final de cada periodo, el capital final es \(a\frac{(1+i)^n-1}{i}\).</p>'''),
        ('Inflación y valor real', r'''<p>Si los precios suben un 3 % anual, 2000 € dentro de 3 años compran lo que hoy \(2000/1{,}03^3\approx1830\) €. Un depósito al 2 % con una inflación del 3 % pierde poder adquisitivo. Una hoja de cálculo permite hacer el cuadro de amortización de un préstamo fila a fila y ver cómo cambia cada cuota.</p>
<div class="box trap"><b>Cuidado</b> El tipo y el tiempo deben ir en la misma unidad: tipo mensual con meses, anual con años.</div>'''),
    ],
    reel='c1-t2-financiera', sim=('interes', 'Interés compuesto y préstamos', 'Cambia capital, tipo, años y frecuencia: verás el capital final, la TAE y la cuota de un préstamo con esos datos.'),
    ejemplos=[
        dict(t='Compuesto', enun='Se depositan 5000 € al 3 % anual compuesto durante 4 años. ¿Qué capital se obtiene?',
             sol=r'''<p>\(C_f=5000\cdot1{,}03^4=5627{,}54\) €.</p><p class="sol-ok">5627,54 € (627,54 € de intereses).</p>'''),
        dict(t='TAE', enun='Un banco ofrece un 3 % nominal anual con abono mensual de intereses. Calcula la TAE.',
             sol=r'''<p>\(\left(1+\frac{0{,}03}{12}\right)^{12}-1=1{,}0025^{12}-1\approx0{,}0304\).</p><p class="sol-ok">TAE ≈ 3,04 %.</p>'''),
        dict(t='Hipoteca', enun='Calcula la cuota mensual de un préstamo de 120 000 € a 25 años al 3 % anual y los intereses totales.',
             sol=r'''<p>\(i=0{,}0025\), \(n=300\). \(a=\frac{120000\cdot0{,}0025}{1-1{,}0025^{-300}}\approx569{,}05\) €.</p><p class="sol-ok">Cuota ≈ 569,05 €; total pagado ≈ 170 716 €, de los que unos 50 716 € son intereses.</p>'''),
    ],
    test=[
        dict(q='1000 € al 10 % compuesto anual durante 2 años dan…', o=[('1210 €', True, '1000 · 1,1².'), ('1200 €', False, 'Eso es simple.'), ('1100 €', False, 'Un año.'), ('1020 €', False, 'No.')]),
        dict(q='Para comparar dos depósitos hay que mirar…', o=[('la TAE', True, 'Incluye la frecuencia de abono y las comisiones.'), ('el TIN', False, 'No incluye todo.'), ('la cuota', False, 'Es de préstamos.'), ('el plazo solo', False, 'No basta.')]),
        dict(q='Un tipo anual del 6 % equivale a un tipo mensual de…', o=[('0,5 %', True, '6/12 (tipo nominal).'), ('6 %', False, 'Es el anual.'), ('72 %', False, 'No.'), ('0,06 %', False, 'No.')]),
        dict(q='Con una inflación del 4 % y un depósito al 1 %, el dinero…', o=[('pierde poder adquisitivo', True, 'Los precios suben más que el dinero.'), ('gana poder adquisitivo', False, 'No.'), ('queda igual', False, 'No.'), ('no cambia de valor', False, 'No.')]),
    ],
    trucos=['Escribe siempre i y n en la misma unidad de tiempo.', 'Para despejar t, toma logaritmos.', 'Usa una hoja de cálculo para el cuadro de amortización.'],
    errores=['Usar el tipo anual con cuotas mensuales.', 'Confundir TIN y TAE.', 'Usar la fórmula simple en lugar de la compuesta.'],
    videos=[('4zBI6ojRtkQ', 'Interés compuesto y TAE (1/2)', 'Daniel Liviano')],
    mas=r'''<p>El Banco de España tiene un portal de educación financiera con simuladores de hipotecas y depósitos. Compara el coste total de una hipoteca a 20 y a 30 años con el mismo tipo: la cuota baja, pero los intereses totales suben mucho.</p>''',
)
