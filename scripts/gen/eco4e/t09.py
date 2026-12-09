from svgs import *
from ._fig import rejilla


def figs():
    P = Plot(420, 230, (0, 20), (0, 3000), pad=44)
    P.axes(xt=[5, 10, 15, 20], yt=[1000, 2000, 3000], xl='años', yl='€')
    P.curve(lambda t: 1000 * 1.05 ** t, 0, 20, C6)
    P.curve(lambda t: 1000 + 50 * t, 0, 20, MU)
    P.label(19.5, 2700, 'compuesto 5 %', C6, 12, 'end', True)
    P.label(19.5, 1600, 'simple 5 %', MU, 12, 'end', True)
    f1 = P.render('Interés simple frente a compuesto con 1 000 euros al 5 %')
    filas = [('Cuenta corriente', ['muy baja', 'muy bajo', 'inmediata']), ('Depósito a plazo', ['baja', 'bajo', 'al vencer']), ('Fondo de inversión', ['media o alta', 'medio o alto', 'días']),
             ('Acciones', ['alta', 'alto', 'variable'])]
    f2 = rejilla(['Rentabilidad', 'Riesgo', 'Liquidez'], filas, w0=120, cw=95, rh=28, size=11, label='Productos de ahorro e inversión')
    return [('Interés compuesto', f1, 'Los intereses generan nuevos intereses.'),
            ('Productos', f2, 'Más rentabilidad suele ir con más riesgo.')]


T = dict(
    n=9, id='productos-financieros', titulo='Productos financieros, deuda y fraude', bloque='Educación financiera', saberes=['C2'],
    objetivo='Calcular intereses simple y compuesto, comparar productos financieros por rentabilidad, riesgo y liquidez, valorar el coste de la deuda y reconocer fraudes y seguros.',
    flash=[
        'Interés simple: sobre el capital inicial; compuesto: también sobre los intereses.',
        'Rentabilidad, riesgo y liquidez: no se pueden tener las tres al máximo.',
        'Préstamo: pagas el capital más intereses; mira la TAE.',
        'Seguros: pagas una prima para cubrir un riesgo.',
        'Fraudes: nadie regala dinero; desconfía de promesas de ganancias rápidas.',
    ],
    cero=[
        'Los bancos ofrecen productos para guardar, invertir y pedir dinero.',
        'Pedir prestado cuesta dinero: los intereses.',
        'Si algo parece demasiado bueno para ser verdad, probablemente es un engaño.',
    ],
    fondo=[
        ('Interés simple y compuesto', r'''<p>Con <b>interés simple</b> solo el capital inicial genera intereses. Con <b>interés compuesto</b>, los intereses se suman al capital y generan más intereses: C = C₀·(1 + i)ⁿ. A largo plazo la diferencia es enorme, tanto para ahorrar como para deber.</p>'''),
        ('Ahorrar, invertir y pedir prestado', r'''<p>Cada producto combina <b>rentabilidad</b> (lo que ganas), <b>riesgo</b> (posibilidad de perder) y <b>liquidez</b> (rapidez para recuperar el dinero). Los depósitos son seguros pero rentan poco; las acciones pueden ganar o perder mucho. Al pedir un <b>préstamo</b> hay que comparar la <b>TAE</b>, que incluye intereses y comisiones. Las tarjetas de crédito y los préstamos rápidos pueden tener intereses muy altos.</p>'''),
        ('Seguros y fraudes', r'''<p>Un <b>seguro</b> traslada un riesgo a una aseguradora a cambio de una prima (seguro de hogar, de salud, del móvil). Los <b>fraudes</b> más comunes: mensajes que suplantan a tu banco para pedir claves (<i>phishing</i>), promesas de inversiones con ganancias rápidas y seguras, y esquemas piramidales. Tu banco nunca te pedirá claves por mensaje.</p>
<div class="box trap"><b>Cuidado</b> Las apuestas no son una inversión: están diseñadas para que, a la larga, gane la casa. Son una actividad prohibida a menores.</div>'''),
    ],
    reel='ee4-t9-finanzas', sim=('interes', 'Ahorro y préstamos', 'Calcula cuánto reúnes ahorrando cada mes con interés compuesto, y cuánto pagas en total por un préstamo según el interés y el plazo.'),
    ejemplos=[
        dict(t='Compuesto', enun='Depositas 1 000 € al 3 % anual compuesto durante 2 años. ¿Cuánto tendrás?',
             sol='<p>1 000 · 1,03² = 1 060,90 €.</p><p class="sol-ok">1 060,90 €.</p>'),
        dict(t='Coste de la deuda', enun='Compras un móvil de 600 € a plazos y pagas 12 cuotas de 58 €. ¿Cuánto pagas de intereses?',
             sol='<p>12 · 58 = 696 €; intereses y comisiones = 96 €.</p><p class="sol-ok">96 € más.</p>'),
        dict(t='Fraude', enun='Recibes un SMS: «Tu cuenta está bloqueada, entra en este enlace e introduce tu clave». ¿Qué haces?',
             sol='<p>No entrar ni responder; es <i>phishing</i>. Contactar con el banco por sus canales oficiales.</p><p class="sol-ok">No dar nunca claves.</p>'),
    ],
    test=[
        dict(q='En el interés compuesto…', o=[
            ('los intereses generan intereses', True, 'Efecto bola de nieve.'),
            ('solo el capital inicial genera intereses', False, 'Eso es el simple.'),
            ('no se cobran intereses', False, 'No.'),
            ('el interés baja cada año', False, 'No.')]),
        dict(q='La liquidez es…', o=[
            ('la rapidez para disponer del dinero', True, 'Sin perder valor.'),
            ('la ganancia', False, 'Eso es rentabilidad.'),
            ('el riesgo', False, 'No.'),
            ('un impuesto', False, 'No.')]),
        dict(q='Para comparar préstamos se usa…', o=[
            ('la TAE', True, 'Incluye intereses y comisiones.'),
            ('el IPC', False, 'Inflación.'),
            ('el PIB', False, 'No.'),
            ('el IVA', False, 'No.')]),
        dict(q='Una inversión que promete ganancias altas, rápidas y sin riesgo…', o=[
            ('es muy probablemente un fraude', True, 'Rentabilidad y riesgo van juntos.'),
            ('es la mejor opción', False, 'No.'),
            ('es un depósito', False, 'No.'),
            ('es un seguro', False, 'No.')]),
    ],
    trucos=['Rentabilidad, riesgo, liquidez: elige dos.', 'C = C₀·(1 + i)ⁿ.', 'Tu banco nunca te pide claves por mensaje.'],
    errores=['Mirar solo la cuota y no el total pagado.', 'Pensar que el interés compuesto solo sirve para ahorrar.', 'Confiar en promesas de dinero fácil.'],
    videos=[('4W9-uXTBGjM', 'Interés simple y compuesto explicado para principiantes', 'Godin Financiero')],
    mas=r'''<p>Visita la web de educación financiera del Banco de España y la CNMV (finanzasparatodos.es) y haz uno de sus juegos o calculadoras.</p>''',
)
