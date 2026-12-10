from svgs import *
from ._fig import tabla


def figs():
    parts = [('Necesidades', 50, C2), ('Caprichos', 30, C5), ('Ahorro', 20, C6)]
    b, x = '', 20
    for t, p, c in parts:
        w = p * 3.8
        b += f'<rect x="{x}" y="40" width="{w - 3}" height="44" rx="6" fill="{c}" opacity=".3" stroke="{c}"/>' + txt(x + w / 2, 60, t, c, 13, 'middle', True) + txt(x + w / 2, 77, f'{p} %', FG, 12, 'middle')
        x += w
    b += txt(20, 25, 'Regla orientativa 50/30/20', FG, 13, 'start', True)
    f1 = svg(420, 100, b, 'Reparto 50/30/20 de los ingresos')
    rows = [('Ingresos', 'paga, trabajo de verano, regalos', C6), ('Gastos fijos', 'se repiten igual (móvil, transporte)', C2), ('Gastos variables', 'cambian (ocio, ropa)', C5),
            ('Fondo de emergencia', 'para imprevistos', AC), ('Ahorro con objetivo', 'cuánto, para qué y cuándo', C3)]
    f2 = tabla(rows, x2=165, size=12.5, label='El presupuesto personal')
    return [('Regla 50/30/20', f1, 'Una guía sencilla, no una ley: adáptala a tu situación.'),
            ('Presupuesto', f2, 'Apunta ingresos y gastos para decidir con datos.')]


T = dict(
    n=8, id='presupuesto', titulo='Finanzas personales: presupuesto y ahorro', bloque='Educación financiera', saberes=['C1'],
    objetivo='Elaborar un presupuesto personal, distinguir gastos fijos y variables, necesidades y caprichos, y planificar el ahorro con objetivos realistas.',
    flash=[
        'Presupuesto: plan de ingresos y gastos para un periodo.',
        'Gastos fijos y variables; necesidades y caprichos.',
        'Regla orientativa 50/30/20.',
        'Ahorra primero («págate a ti»), gasta después.',
        'Fondo de emergencia para imprevistos.',
    ],
    cero=[
        'Saber en qué gastas tu dinero es el primer paso para controlarlo.',
        'Un presupuesto es un plan sencillo.',
        'Ahorrar un poco cada mes suma mucho.',
    ],
    fondo=[
        ('El presupuesto', r'''<p>Un <b>presupuesto</b> recoge ingresos y gastos previstos. Los gastos <b>fijos</b> se repiten (tarifa del móvil, bono de transporte); los <b>variables</b> cambian (salidas, ropa). Conviene distinguir <b>necesidades</b> de <b>caprichos</b> y anotar todo durante un mes: los pequeños gastos diarios suman más de lo que parece.</p>'''),
        ('El ahorro', r'''<p>Ahorrar es reservar parte de los ingresos para el futuro. Funciona mejor con un <b>objetivo</b> concreto (cuánto, para qué y cuándo) y apartando el dinero al recibirlo. Una guía orientativa es la regla <b>50/30/20</b>: necesidades, caprichos y ahorro. El <b>fondo de emergencia</b> cubre imprevistos sin endeudarse.</p>'''),
        ('Consumo responsable', r'''<p>Antes de comprar, pregúntate si lo necesitas, compara precios y calidad, y piensa en el impacto ambiental. Cuidado con las compras impulsivas en internet, las suscripciones que se renuevan solas y las compras dentro de videojuegos. Como consumidor tienes derechos: información veraz, garantía y posibilidad de reclamar (hoja de reclamaciones, oficinas de consumo).</p>
<div class="box trap"><b>Cuidado</b> Los pequeños gastos repetidos son los que más descuadran un presupuesto: 2 € al día son más de 700 € al año.</div>'''),
    ],
    reel='ee4-t8-presupuesto', sim=('presupuesto', 'Mi presupuesto', 'Escribe tus ingresos y reparte entre necesidades, caprichos y ahorro: verás si cuadra y cuánto reunirías en un año.'),
    ejemplos=[
        dict(t='Presupuesto', enun='Recibes 50 € al mes. Gastas 15 € en transporte, 20 € en ocio y 5 € en material. ¿Cuánto ahorras y qué porcentaje?',
             sol='<p>50 − 40 = 10 € → 20 %.</p><p class="sol-ok">10 €, un 20 %.</p>'),
        dict(t='Objetivo', enun='Quieres comprar una bicicleta de 240 € en 8 meses. ¿Cuánto debes ahorrar al mes?',
             sol='<p>240 / 8 = 30 € al mes.</p><p class="sol-ok">30 € mensuales.</p>'),
        dict(t='Pequeños gastos', enun='Compras un refresco de 1,50 € cada día de clase (unos 175 al año). ¿Cuánto gastas?',
             sol='<p>1,50 · 175 = 262,50 €.</p><p class="sol-ok">262,50 € al año.</p>'),
    ],
    test=[
        dict(q='Un gasto fijo es…', o=[
            ('la tarifa mensual del móvil', True, 'Se repite igual.'),
            ('una entrada de cine', False, 'Variable.'),
            ('un regalo de cumpleaños', False, 'Ocasional.'),
            ('una camiseta', False, 'Variable.')]),
        dict(q='En la regla 50/30/20, el 20 % es para…', o=[
            ('ahorro', True, 'Págate a ti primero.'),
            ('necesidades', False, 'Es el 50 %.'),
            ('caprichos', False, 'Es el 30 %.'),
            ('impuestos', False, 'No.')]),
        dict(q='El fondo de emergencia sirve para…', o=[
            ('afrontar imprevistos sin endeudarse', True, 'Una avería, una multa…'),
            ('irse de vacaciones', False, 'Eso es un objetivo de ahorro.'),
            ('invertir en bolsa', False, 'No.'),
            ('pagar caprichos', False, 'No.')]),
        dict(q='Un buen objetivo de ahorro es…', o=[
            ('concreto: cantidad, fin y plazo', True, 'Así es medible.'),
            ('«ahorrar algo»', False, 'Demasiado vago.'),
            ('gastar todo y ver qué sobra', False, 'Suele no sobrar.'),
            ('pedir prestado', False, 'No.')]),
    ],
    trucos=['Ahorra al cobrar, no al final del mes.', 'Anota todo durante un mes.', 'Antes de comprar, espera 24 horas.'],
    errores=['Olvidar los pequeños gastos.', 'Confundir necesidad y capricho.', 'No tener objetivo de ahorro.'],
    videos=[('AsIub8Z67_k', 'Educación financiera «Tu dinero y tú»: el presupuesto', 'Asociación Española de Banca')],
    mas=r'''<p>Haz una hoja de cálculo con tus ingresos y gastos de un mes y una gráfica de sectores. ¿Qué gasto te sorprende más?</p>''',
)
