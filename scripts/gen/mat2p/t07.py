from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Monedas', '1, 2, 5, 10, 20, 50 céntimos · 1 y 2 €', C3), ('Billetes', '5, 10, 20, 50… €', AC), ('1 €', '= 100 céntimos', C4)]
    f1 = tabla(rows, w=420, x2=100, size=15, label='El euro')
    f2 = flujo([('Cuesta', ['7 €'], AC), ('Pago', ['10 €'], C3), ('Me devuelven', ['3 €'], C6)], label='Pagar y recibir el cambio', bw=120, gap=30, h=64, size=15)
    return [('Monedas y billetes', f1, 'Con dos monedas de 50 céntimos tienes 1 €.'),
            ('El cambio', f2, 'Para saber el cambio, restamos: 10 − 7 = 3.')]


T = dict(
    n=7, id='dinero', titulo='El dinero: euros y céntimos', bloque='Números', saberes=['A5', 'A2'],
    objetivo='Reconocer las monedas y billetes de euro, contar dinero, comparar precios, pagar y calcular el cambio en compras sencillas.',
    flash=[
        'Monedas: céntimos y euros.',
        'Billetes: 5, 10, 20, 50 €…',
        '1 € = 100 céntimos.',
        'Para pagar, junta el dinero justo o más.',
        'Cambio = lo que pagas − lo que cuesta.',
    ],
    cero=[
        'En la panadería, una barra puede costar 1 €.',
        'Tu hucha puede tener monedas de muchos tipos.',
        'Si pagas con 5 € algo de 4 €, te devuelven 1 €.',
    ],
    fondo=[
        ('Monedas y billetes', '<p>En España usamos el <b>euro</b> (€). Hay <b>monedas</b> de 1, 2, 5, 10, 20 y 50 <b>céntimos</b> y de 1 y 2 euros, y <b>billetes</b> de 5, 10, 20, 50 euros y más. <b>1 euro son 100 céntimos</b>.</p>'),
        ('Contar dinero', '<p>Para contar, empieza por lo que más vale: un billete de 5 € y dos monedas de 2 € son 5 + 2 + 2 = <b>9 €</b>.</p>'),
        ('Comprar', '<p>Si pagas con más dinero del que cuesta, te dan el <b>cambio</b>. Se calcula restando: pago 10 €, cuesta 7 €, cambio 10 − 7 = <b>3 €</b>. Ahorrar en la hucha también es importante.</p>\n<div class="box tip"><b>Juego</b> Monta una tienda en casa con precios y paga con monedas de juguete.</div>'),
    ],
    reel='m2p-t7-dinero', sim=('compra', 'De compras', 'Elige cuántas cosas compras y con qué billete pagas. Mira el total y el cambio.'),
    ejemplos=[
        dict(t='Contar', enun='¿Cuánto dinero hay? Un billete de 10 €, uno de 5 € y una moneda de 2 €.',
             sol='<p>10 + 5 + 2.</p><p class="sol-ok">17 €</p>'),
        dict(t='Cambio', enun='Un cuento cuesta 6 €. Pagas con 10 €. ¿Cuánto te devuelven?',
             sol='<p>10 − 6.</p><p class="sol-ok">4 €</p>'),
        dict(t='Ahorro', enun='Ahorras 2 € cada semana. ¿Cuánto tienes en 5 semanas?',
             sol='<p>5 veces 2.</p><p class="sol-ok">10 €</p>'),
    ],
    test=[
        dict(q='Un euro son…', o=[
            ('100 céntimos', True, 'Siempre.'),
            ('10 céntimos', False, 'No.'),
            ('50 céntimos', False, 'Es medio euro.'),
            ('1000 céntimos', False, 'No.')]),
        dict(q='Dos monedas de 2 € y una de 1 € son…', o=[
            ('5 €', True, '2 + 2 + 1.'),
            ('3 €', False, 'No.'),
            ('4 €', False, 'No.'),
            ('6 €', False, 'No.')]),
        dict(q='Algo cuesta 8 €. Pagas con 10 €. Cambio:', o=[
            ('2 €', True, '10 − 8.'),
            ('18 €', False, 'No: eso es sumar.'),
            ('8 €', False, 'No.'),
            ('1 €', False, 'No.')]),
        dict(q='¿Cuál es un billete?', o=[
            ('20 €', True, 'Es de papel.'),
            ('2 €', False, 'Es moneda.'),
            ('50 céntimos', False, 'Es moneda.'),
            ('1 €', False, 'Es moneda.')]),
    ],
    trucos=['Cuenta primero lo que más vale.', 'Cambio = pago − precio.'],
    errores=['Confundir céntimos y euros.', 'Sumar en vez de restar para el cambio.', 'No comprobar el cambio.'],
    videos=[('vJpl2v3_ST8', 'Monedas y billetes de euro: valor y suma de dinero', 'Aula chachi')],
    mas='<p>Acompaña a tu familia a comprar y calcula tú el cambio antes de que te lo den.</p>',
)
