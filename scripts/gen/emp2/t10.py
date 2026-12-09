from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 460, 230
    b = arrow_defs()
    y0 = 120
    b += line(30, y0, 440, y0, FG, 2)
    fl = [(0, -50000, C5), (1, 20000, C6), (2, 25000, C6), (3, 15000, C6)]
    for k, v, c in fl:
        x = 50 + k * 125
        b += f'<circle cx="{x}" cy="{y0}" r="4" fill="{FG}"/>' + txt(x, y0 + (60 if v < 0 else -60) + (14 if v < 0 else -6), f'{v:+,}'.replace(',', ' ').replace('+', '+').replace('-', '−') + ' €', c, 12, 'middle', True)
        h = 40 if v > 0 else 40
        b += line(x, y0 + (0 if v > 0 else 4), x, y0 - h if v > 0 else y0 + h, c, 3, None, True)
        b += txt(x, y0 + (18 if v > 0 else -10), f'año {k}', MU, 10.5, 'middle')
    b += txt(230, 220, 'VAN = −D + Q₁/(1+k) + Q₂/(1+k)² + Q₃/(1+k)³', AC, 12.5, 'middle', True)
    f1 = svg(W, H, b, 'Flujos de caja de una inversión')
    rows = [('Propia interna', 'reservas, amortizaciones (autofinanciación)', C6), ('Propia externa', 'capital de socios, subvenciones', C3),
            ('Ajena a largo', 'préstamos, empréstitos, leasing', C4), ('Ajena a corto', 'proveedores, crédito, descuento, factoring', C5)]
    f2 = tabla(rows, x2=140, size=12, label='Fuentes de financiación')
    return [('Una inversión en el tiempo', f1, 'Se paga hoy (año 0) y se cobra en el futuro: para comparar hay que actualizar los cobros al momento actual.'),
            ('Fuentes de financiación', f2, 'La financiación propia no hay que devolverla; la ajena sí, con intereses.')]


T = dict(
    n=10, id='inversion', titulo='Inversión y financiación', bloque='Inversión, financiación y contabilidad', saberes=['D1'],
    objetivo='Seleccionar inversiones con el plazo de recuperación, el VAN y la TIR, interpretar sus resultados y clasificar las fuentes de financiación de la empresa según su procedencia y plazo.',
    flash=[
        'Inversión: desembolso hoy (D) a cambio de flujos de caja futuros (Q₁, Q₂…).',
        'Plazo de recuperación (payback): tiempo para recuperar D sumando flujos. Método estático: no tiene en cuenta el valor del dinero en el tiempo.',
        'VAN = −D + ∑ Qₜ / (1 + k)ᵗ. Si VAN > 0, la inversión es rentable; entre varias, la de mayor VAN.',
        'TIR: tipo de descuento que hace VAN = 0. Se acepta si TIR > k (coste del dinero).',
        'Financiación: propia (interna: autofinanciación; externa: capital, subvenciones) y ajena (a largo: préstamo, empréstito, leasing; a corto: proveedores, crédito, descuento, factoring).',
    ],
    cero=[
        'Invertir es gastar hoy para ganar en el futuro: una máquina, una tienda nueva.',
        'Un euro hoy vale más que un euro dentro de tres años, porque podrías invertirlo y cobrar intereses.',
        'Por eso, para comparar, hay que «traer» los euros futuros al presente: eso es actualizar.',
    ],
    fondo=[
        ('La inversión', r'''<p>Una <b>inversión</b> es la compra de bienes que la empresa usará durante varios años (inversión productiva) o de activos financieros. Se caracteriza por el <b>desembolso inicial</b> (D), los <b>flujos netos de caja</b> (cobros − pagos de cada año, Qₜ), la <b>duración</b> y el <b>valor residual</b>. Los métodos de selección <b>estáticos</b> no tienen en cuenta que el dinero cambia de valor con el tiempo; los <b>dinámicos</b> sí, actualizando los flujos con un tipo de descuento k (coste del capital o rentabilidad de otra alternativa).</p>'''),
        ('Plazo de recuperación', r'''<p>El <b>plazo de recuperación</b> o payback es el tiempo que tarda la inversión en recuperar el desembolso inicial sumando los flujos de caja. Si un año solo se necesita una parte del flujo, se calcula la fracción (suponiendo flujos repartidos uniformemente): fracción = lo que falta / flujo de ese año, y se pasa a meses multiplicando por 12. Es sencillo y mide la <b>liquidez</b> y el riesgo, pero no tiene en cuenta el valor del dinero en el tiempo ni los flujos posteriores a la recuperación.</p>'''),
        ('VAN y TIR', r'''<p>El <b>valor actual neto</b> suma todos los flujos actualizados al momento cero: <b>VAN = −D + Q₁/(1+k) + Q₂/(1+k)² + … + Qₙ/(1+k)ⁿ</b>. Si el VAN es <b>positivo</b>, la inversión genera más de lo que cuesta el dinero y es rentable; si es negativo, no; entre varias, se elige la de mayor VAN. La <b>tasa interna de rentabilidad</b> (TIR o r) es el tipo de descuento que anula el VAN: −D + ∑ Qₜ/(1+r)ᵗ = 0. Mide la rentabilidad relativa del proyecto; se acepta si <b>TIR > k</b>. Con dos años se resuelve una ecuación de segundo grado haciendo x = 1 + r. Al subir k, el VAN baja.</p>'''),
        ('Fuentes de financiación', r'''<p>Según la <b>propiedad</b>: <b>propia</b> (pertenece a la empresa, no se devuelve) y <b>ajena</b> (deudas con terceros). Según la <b>procedencia</b>: <b>interna</b> o autofinanciación (reservas o beneficios no repartidos, amortizaciones y provisiones) y <b>externa</b> (aportaciones de socios en ampliaciones de capital, subvenciones, préstamos…). Según el <b>plazo</b>: a <b>largo</b> (más de un año: capital, reservas, préstamos a largo, <b>empréstitos</b> u obligaciones, <b>leasing</b>: alquiler con opción de compra) y a <b>corto</b> (crédito de <b>proveedores</b>, <b>crédito bancario</b> o póliza, <b>descuento de efectos</b>: el banco adelanta el cobro de letras, <b>factoring</b>: se venden los derechos de cobro). La <b>financiación alternativa</b> incluye el crowdfunding, los business angels y el capital riesgo. La regla de equilibrio: el activo no corriente debe financiarse con recursos a largo plazo.</p>
<div class="box trap"><b>Cuidado</b> La amortización es autofinanciación: es un gasto que no supone un pago, así que el dinero se queda en la empresa.</div>'''),
    ],
    reel='e-t10-inversion', sim=('van', 'Calculadora de VAN, TIR y payback', 'Introduce el desembolso, tres flujos de caja y el tipo de descuento: el simulador calcula el VAN, la TIR, el plazo de recuperación y te dice si la inversión conviene.'),
    ejemplos=[
        dict(t='VAN y payback', enun=r'''<p>Un restaurante de Murcia estudia reformar su terraza: desembolso de 50 000 € y flujos de 20 000, 25 000 y 15 000 € en los tres años siguientes. Con k = 5 %, calcula el VAN y el plazo de recuperación.</p>''',
             sol=r'''<p>VAN = −50 000 + 20 000/1,05 + 25 000/1,05² + 15 000/1,05³ = −50 000 + 19 047,62 + 22 675,74 + 12 957,56 = <b>4 680,92 €</b> > 0: <b>rentable</b>. Payback: tras 2 años lleva 45 000 €; faltan 5 000 de los 15 000 del tercer año: 5 000/15 000 = 1/3 de año = 4 meses. <b>2 años y 4 meses</b>. (Su TIR es aproximadamente un 10,1 %, mayor que el 5 %.)</p>'''),
        dict(t='TIR con dos años', enun=r'''<p>Una inversión exige 10 000 € y genera 6 000 € el primer año y 5 500 € el segundo. Calcula la TIR. ¿Conviene si el dinero cuesta un 8 %?</p>''',
             sol=r'''<p>−10 000 + 6 000/x + 5 500/x² = 0, con x = 1 + r. Multiplicando por x²: 10 000x² − 6 000x − 5 500 = 0 → x = (6 000 + √(36·10⁶ + 220·10⁶)) / 20 000 = (6 000 + 16 000) / 20 000 = 1,1. <b>TIR = 10 %</b>. Como 10 % > 8 %, <b>conviene</b>.</p>'''),
        dict(t='Criterios distintos', enun=r'''<p>Compara el proyecto anterior de 50 000 € con otro B: desembolso 60 000 € y flujos 10 000, 30 000 y 40 000 €. Usa payback y VAN (k = 5 %).</p>''',
             sol=r'''<p>B: payback: tras 2 años lleva 40 000 €; faltan 20 000 de 40 000: medio año. <b>2,5 años</b> (peor que A, 2 años y 4 meses). VAN B = −60 000 + 9 523,81 + 27 210,88 + 34 553,50 ≈ <b>11 288,20 €</b> (mejor que A, 4 680,92 €). Por <b>payback</b> se elige A (recupera antes); por <b>VAN</b>, B (más riqueza). El VAN es mejor criterio porque usa todos los flujos y el valor del dinero en el tiempo.</p>'''),
    ],
    test=[
        dict(q='Una inversión es rentable según el VAN si…', o=[
            ('VAN > 0', True, 'Genera más de lo que cuesta el dinero.'),
            ('VAN < 0', False, 'No.'),
            ('VAN = k', False, 'No tiene sentido.'),
            ('El payback es menor que 1', False, 'No.')]),
        dict(q='La TIR es…', o=[
            ('El tipo de descuento que hace VAN = 0', True, 'Definición.'),
            ('El coste del préstamo', False, 'Eso es k.'),
            ('El tiempo de recuperación', False, 'Payback.'),
            ('El beneficio neto', False, 'No.')]),
        dict(q='El leasing es…', o=[
            ('Financiación ajena a largo: alquiler con opción de compra', True, 'Correcto.'),
            ('Venta de facturas a una entidad', False, 'Factoring.'),
            ('Autofinanciación', False, 'No.'),
            ('Una subvención', False, 'No.')]),
        dict(q='Las reservas son financiación…', o=[
            ('Propia e interna', True, 'Beneficios no repartidos.'),
            ('Ajena y externa', False, 'No.'),
            ('Propia y externa', False, 'Eso es el capital.'),
            ('Ajena a corto', False, 'No.')]),
    ],
    trucos=['VAN: actualiza cada flujo con su potencia: año 1, 1,05; año 2, 1,05²…', 'Payback: acumula flujos; la fracción del último año × 12 da meses.', 'Si te piden TIR con dos años, cambia x = 1 + r y resuelve la cuadrática.'],
    errores=['Olvidar restar el desembolso inicial en el VAN.', 'Dividir todos los flujos entre (1 + k) sin elevar al año.', 'Decir que el payback tiene en cuenta el valor del dinero en el tiempo.'],
    videos=[('HtwXQ_lG8sw', 'VAN y TIR de 2.º de Bachillerato: teoría', 'Alfredo Economía'), ('89rx0FmJerc', 'Ejercicio de VAN, TIR y payback', 'Alfredo Economía'), ('HeE0-xPpJRo', 'Fuentes de financiación según su procedencia', 'Economía Desde Casa')],
    mas=r'''<p>El <a href="https://www.bde.es/" rel="noopener" target="_blank">Banco de España</a> publica los tipos de interés de los préstamos a empresas. Úsalos como k y repite el ejemplo del restaurante: ¿sigue siendo rentable si el dinero cuesta un 8 %?</p>''',
)
