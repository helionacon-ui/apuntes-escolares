from svgs import *
from ._fig import tabla


def compuesto():
    P = Plot(420, 270, (0, 40), (0, 200), 48)
    P.axes([10, 20, 30, 40], [50, 100, 150, 200], 'años', 'miles de €')
    for r, c, n in ((0, MU, '0 %'), (.03, C2, '3 %'), (.06, C6, '6 %')):
        f = (lambda r: (lambda t: 1.2 * t if r == 0 else .1 * ((1 + r / 12) ** (12 * t) - 1) / (r / 12)))(r)
        P.curve(f, 0, 40, c, 3)
        P.label(39.5, f(40) + 8, n, c, 12.5, 'end', True)
    return P.render('Ahorro de 100 € al mes con interés compuesto')


def figs():
    rows = [('Cuenta y depósito', 'riesgo muy bajo, rentabilidad baja; garantizados hasta 100 000 €', C6), ('Fondos de inversión', 'cartera diversificada; riesgo según el fondo', C2),
            ('Bonos', 'prestas a un Estado o empresa a cambio de interés', AC), ('Acciones', 'eres socio: más rentabilidad esperada y más riesgo', C3),
            ('Préstamo personal', 'cuota fija; mira la TAE', C5), ('Tarjeta «revolving»', 'aplaza la deuda con intereses muy altos: evítala', C4)]
    return [('El poder del interés compuesto', compuesto(), '100 € al mes durante 40 años son 48 000 € aportados. Al 3 % anual se convierten en unos 92 600 €, y al 6 % en unos 199 000 €: los intereses también generan intereses.'),
            ('Productos financieros', tabla(rows, x2=150, size=11.5, label='Productos financieros'), 'A más rentabilidad esperada, más riesgo. Nadie da duros a cuatro pesetas: desconfía de rentabilidades garantizadas muy altas.')]


T = dict(
    n=12, id='finanzas', titulo='Finanzas personales: presupuesto, ahorro y deuda', bloque='Las decisiones financieras', saberes=['E1'],
    objetivo='Elaborar un presupuesto personal, calcular el interés simple y compuesto, la cuota de un préstamo y su coste total, comparar productos financieros según rentabilidad, riesgo y liquidez, y reconocer fraudes y deudas peligrosas.',
    flash=[
        'Presupuesto: ingresos − gastos (fijos y variables) = ahorro. Regla orientativa 50/30/20: necesidades, deseos, ahorro.',
        'Interés compuesto: C · (1 + i)ⁿ. Los intereses generan intereses.',
        'Triángulo de la inversión: rentabilidad, riesgo y liquidez; no se pueden tener las tres al máximo.',
        'TAE: coste o rendimiento anual real con comisiones; sirve para comparar.',
        'Diversificar reduce el riesgo. Fondo de emergencia: unos meses de gastos.',
    ],
    cero=[
        'Gestionar tu dinero es una habilidad que se aprende, como cualquier otra.',
        'Ahorrar pronto, aunque sea poco, rinde mucho gracias al tiempo.',
        'Pedir prestado tiene un precio: los intereses. Hay que saber cuánto se paga de verdad.',
    ],
    fondo=[
        ('El presupuesto personal', r'''<p>Un <b>presupuesto</b> compara los <b>ingresos</b> (paga, sueldo, becas) con los <b>gastos</b>: fijos (alquiler, transporte, tarifa del móvil) y variables (ocio, ropa, comida fuera). La diferencia es el <b>ahorro</b>. Una regla orientativa es repartir 50 % para necesidades, 30 % para deseos y 20 % para ahorro. Conviene tener un <b>fondo de emergencia</b> de unos meses de gastos para imprevistos y fijarse <b>objetivos</b> concretos (un curso, una bici, el carné). Las pequeñas suscripciones y compras por aplicación suman mucho al cabo del año: revisa en qué se va el dinero.</p>'''),
        ('Interés simple y compuesto', r'''<p>Con <b>interés simple</b> los intereses se calculan siempre sobre el capital inicial: I = C · i · t. Con <b>interés compuesto</b> se suman al capital y generan nuevos intereses: Cₙ = C · (1 + i)ⁿ. Al 5 % anual, 1000 € se convierten en unos 1629 € en 10 años y en unos 4322 € en 30. Por eso empezar a ahorrar pronto importa tanto como la cantidad. El mismo mecanismo funciona en contra con las <b>deudas</b>: si no se pagan, los intereses crecen sobre los intereses. Para comparar productos se usa la <b>TAE</b> (tasa anual equivalente), que incluye la frecuencia de los pagos y las comisiones; el TIN no las incluye.</p>'''),
        ('Ahorrar e invertir', r'''<p>Cada producto se valora por su <b>rentabilidad</b> (lo que puede ganar), su <b>riesgo</b> (la posibilidad de perder) y su <b>liquidez</b> (lo rápido que se convierte en dinero sin perder valor). Los depósitos son seguros y líquidos pero rinden poco; las acciones pueden rendir más a largo plazo pero suben y bajan mucho; los fondos permiten <b>diversificar</b>, es decir, no poner todos los huevos en la misma cesta. Las criptomonedas son activos muy especulativos y volátiles. Antes de invertir: entiende el producto, comprueba que la entidad está registrada en la CNMV o el Banco de España y desconfía de promesas de ganancias altas y seguras.</p>
<div class="box trap"><b>Cuidado</b> Las estafas financieras usan la urgencia, la presión de amigos o influencers y las ganancias «garantizadas». Si suena demasiado bien, probablemente no es verdad.</div>'''),
        ('Endeudarse con cabeza', r'''<p>Un <b>préstamo</b> se devuelve en cuotas que incluyen intereses y capital. En el sistema francés (el habitual) la cuota es fija: cuota = C · i / (1 − (1 + i)⁻ⁿ), con i el interés por periodo y n el número de cuotas. Una deuda es razonable si financia algo que dura más que la deuda (una vivienda, una formación útil) y si la suma de cuotas no supera aproximadamente un tercio de los ingresos. Cuidado con los <b>créditos rápidos</b> y las tarjetas <b>revolving</b>, que aplazan la deuda con intereses muy altos, y con «compra ahora, paga después». Un consumidor tiene derecho a información clara antes de firmar y a desistir de un crédito al consumo en un plazo legal.</p>'''),
    ],
    reel='eco1-t12-finanzas', sim=('interes', 'Ahorro y préstamos', 'Calcula cuánto reúnes ahorrando cada mes con interés compuesto, y cuánto pagas en total por un préstamo según el interés y el plazo.'),
    ejemplos=[
        dict(t='Presupuesto', enun=r'''<p>Irene, estudiante en Murcia, recibe 300 € al mes entre beca y trabajo de fin de semana. Gasta 120 € en transporte y comida, 25 € en el móvil, 90 € en ocio y ropa y 30 € en suscripciones. ¿Cumple la regla 50/30/20?</p>''',
             sol=r'''<p>Necesidades: 145 € (48 %). Deseos: 120 € (40 %). Ahorro: 35 € (<b>12 %</b>). Le sobra en deseos y le falta en ahorro: si recorta 25 € de suscripciones u ocio, llegará a 60 € (20 %).</p>'''),
        dict(t='Ahorro periódico', enun=r'''<p>Si ahorras 50 € al mes durante 10 años a un 5 % anual (capitalización mensual), ¿cuánto reúnes?</p>''',
             sol=r'''<p>i = 0,05 / 12; n = 120. Valor final = 50 · ((1 + i)¹²⁰ − 1) / i ≈ <b>7764 €</b>. Has aportado 6000 €: unos <b>1764 €</b> son intereses.</p>'''),
        dict(t='Cuota de un préstamo', enun=r'''<p>Un préstamo de 6000 € para un coche usado, al 7 % anual nominal, en 48 cuotas mensuales. ¿Cuota y coste total?</p>''',
             sol=r'''<p>i = 0,07 / 12 = 0,005833. Cuota = 6000 · 0,005833 / (1 − 1,005833⁻⁴⁸) ≈ <b>143,68 €</b>. Total pagado = 143,68 · 48 ≈ 6896,50 €: <b>unos 896,50 € de intereses</b>, sin contar comisiones (la TAE sería algo mayor si las hubiera).</p>'''),
    ],
    test=[
        dict(q='Con interés compuesto, los intereses…', o=[
            ('Se suman al capital y generan nuevos intereses', True, 'Crecimiento exponencial.'),
            ('Se calculan siempre sobre el capital inicial', False, 'Eso es interés simple.'),
            ('Son siempre menores que con interés simple', False, 'Son mayores a partir del primer periodo.'),
            ('No existen en los préstamos', False, 'Sí existen.')]),
        dict(q='Para comparar el coste de dos préstamos hay que mirar…', o=[
            ('La TAE', True, 'Incluye comisiones y frecuencia de pago.'),
            ('Solo el TIN', False, 'No incluye comisiones.'),
            ('La cuota más baja', False, 'Puede ser a más plazo y salir más caro.'),
            ('El color de la tarjeta', False, 'No.')]),
        dict(q='Diversificar una inversión sirve para…', o=[
            ('Reducir el riesgo', True, 'No dependes de un solo activo.'),
            ('Garantizar ganancias', False, 'Nada las garantiza.'),
            ('Aumentar la liquidez', False, 'No necesariamente.'),
            ('Pagar menos impuestos', False, 'No.')]),
        dict(q='Te ofrecen por redes sociales un 20 % mensual garantizado. Lo más probable es que sea…', o=[
            ('Una estafa', True, 'Rentabilidad imposible y «garantizada».'),
            ('Un depósito bancario', False, 'Ningún depósito da eso.'),
            ('Un bono del Estado', False, 'No.'),
            ('Una buena oportunidad', False, 'No.')]),
    ],
    trucos=['Regla del 72: el capital se duplica en unos 72 / interés años (al 6 %, en unos 12).', 'Compara préstamos por la TAE y por el total que acabas pagando.', 'Antes de comprar algo caro, calcula cuántas horas de trabajo te cuesta.'],
    errores=['Mirar solo la cuota mensual y no el plazo ni el total.', 'Usar el interés anual como si fuera mensual.', 'Invertir en algo que no entiendes porque «lo hace todo el mundo».'],
    videos=[('AsIub8Z67_k', 'Educación financiera «Tu dinero y tú»: el presupuesto', 'Asociación Española de Banca')],
    mas=r'''<p>El portal <a href="https://www.finanzasparatodos.es/" rel="noopener" target="_blank">Finanzas para todos</a>, del Banco de España y la CNMV, tiene guías y calculadoras gratuitas sin registro. Haz con ellas tu propio presupuesto mensual.</p>''',
)
