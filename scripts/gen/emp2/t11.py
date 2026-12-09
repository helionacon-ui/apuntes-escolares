from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 440, 290
    b = ''
    s = 250 / 210000
    def bloque(x, y, v, t, c):
        h = v * s
        return caja(x, y, 190, h, t, [f'{v:,} €'.replace(',', ' ')] if h > 34 else [], c, 11), y + h
    y = 30
    b += txt(110, 20, 'ACTIVO', FG, 13, 'middle', True) + txt(330, 20, 'PN + PASIVO', FG, 13, 'middle', True)
    for x, lst in ((15, [(155000, 'Activo no corriente', C3), (55000, 'Activo corriente', C6)]),
                   (235, [(140000, 'Patrimonio neto', AC), (40000, 'Pasivo no corriente', C4), (30000, 'Pasivo corriente', C5)])):
        y = 30
        for v, t, c in lst:
            s_, y = bloque(x, y, v, t, c)
            b += s_
    b2 = b
    f1 = svg(W, H, b2, 'Balance por masas patrimoniales')
    rows = [('Ventas', '300 000', C6), ('− Aprovisionamientos', '120 000', C5), ('− Gastos de personal', '90 000', C5), ('− Amortización', '20 000', C5), ('− Otros gastos', '30 000', C5),
            ('= BAII', '40 000', AC), ('− Gastos financieros', '4 000', C5), ('= BAI', '36 000', AC), ('− Impuesto (25 %)', '9 000', C5), ('= Beneficio neto', '27 000', C6)]
    f2 = tabla(rows, x2=210, size=12, label='Cuenta de pérdidas y ganancias simplificada')
    return [('El balance por masas', f1, 'Activo = patrimonio neto + pasivo. El ejemplo es el del Taller Náutico del ejemplo resuelto (total 210 000 €).'),
            ('La cuenta de pérdidas y ganancias', f2, 'Del resultado de explotación (BAII) al beneficio neto: se restan intereses e impuesto.')]


T = dict(
    n=11, id='patrimonio', titulo='El patrimonio: balance y cuenta de resultados', bloque='Inversión, financiación y contabilidad', saberes=['D2'],
    objetivo='Clasificar los elementos patrimoniales en masas, construir un balance de situación, calcular el patrimonio neto, explicar la amortización y elaborar una cuenta de pérdidas y ganancias simplificada.',
    flash=[
        'Patrimonio: conjunto de bienes, derechos y obligaciones de la empresa. Activo = patrimonio neto + pasivo.',
        'Activo no corriente (más de un año: inmovilizado intangible, material, financiero) y corriente (existencias, realizable, disponible).',
        'Patrimonio neto: capital, reservas, resultado del ejercicio, subvenciones. Pasivo no corriente (deudas a más de un año) y corriente (a un año o menos).',
        'Amortización: pérdida de valor del inmovilizado por uso u obsolescencia. Es un gasto y la amortización acumulada resta en el activo.',
        'Cuenta de PyG: ingresos − gastos de explotación = BAII; − gastos financieros = BAI; − impuesto = beneficio neto.',
    ],
    cero=[
        'El balance es una foto: lo que la empresa tiene y lo que debe en un día concreto.',
        'La cuenta de resultados es una película: lo que ha ganado o perdido durante un año.',
        'Lo que tiene menos lo que debe es lo que realmente es de los dueños: el patrimonio neto.',
    ],
    fondo=[
        ('El patrimonio y las masas', r'''<p>El <b>patrimonio</b> es el conjunto de <b>bienes</b> (cosas: dinero, maquinaria), <b>derechos</b> (lo que le deben: clientes) y <b>obligaciones</b> (lo que debe: préstamos, proveedores). El <b>Plan General de Contabilidad</b> (2007) ordena el balance en masas. <b>Activo no corriente</b>: elementos que permanecen más de un año: <b>inmovilizado intangible</b> (aplicaciones informáticas, patentes), <b>material</b> (terrenos, construcciones, maquinaria, mobiliario, equipos informáticos, elementos de transporte) e <b>inversiones financieras a largo</b>. <b>Activo corriente</b>: se convierte en dinero en menos de un año: <b>existencias</b> (mercaderías, materias primas, productos terminados), <b>realizable</b> (clientes, deudores, efectos comerciales a cobrar) y <b>disponible</b> (caja, bancos).</p>'''),
        ('Patrimonio neto y pasivo', r'''<p>El <b>patrimonio neto</b> es la financiación propia: <b>capital social</b>, <b>reservas</b>, <b>resultado del ejercicio</b> (positivo o negativo) y subvenciones. El <b>pasivo no corriente</b> recoge deudas a más de un año: deudas a largo plazo con entidades de crédito, proveedores de inmovilizado a largo, obligaciones. El <b>pasivo corriente</b>, las deudas a un año o menos: <b>proveedores</b>, acreedores, efectos comerciales a pagar, deudas a corto con bancos, Hacienda Pública acreedora, Seguridad Social acreedora. Se cumple siempre la ecuación <b>Activo = Patrimonio neto + Pasivo</b>, de donde PN = Activo − Pasivo.</p>'''),
        ('La amortización', r'''<p>La <b>amortización</b> recoge la pérdida de valor del inmovilizado por uso, paso del tiempo u obsolescencia. Con el método <b>lineal</b>: cuota anual = (valor de adquisición − valor residual) / años de vida útil. La cuota es un <b>gasto</b> en la cuenta de resultados (no supone pago) y se acumula en la cuenta <b>amortización acumulada</b>, que aparece en el activo con signo <b>negativo</b>, restando al inmovilizado. Los terrenos no se amortizan.</p>'''),
        ('La cuenta de pérdidas y ganancias', r'''<p>Recoge los <b>ingresos</b> y <b>gastos</b> de un ejercicio. El <b>resultado de explotación</b> (BAII, beneficio antes de intereses e impuestos) = ingresos de explotación (ventas, otros ingresos) − gastos de explotación (aprovisionamientos, personal, amortización, servicios exteriores, tributos). El <b>resultado financiero</b> = ingresos financieros − gastos financieros (intereses). <b>BAI = BAII + resultado financiero</b>. El <b>beneficio neto</b> = BAI − impuesto sobre beneficios. En los ejercicios de examen suele indicarse el tipo del impuesto (por ejemplo, 25 %).</p>
<div class="box trap"><b>Cuidado</b> Ingreso no es cobro y gasto no es pago: una venta a crédito es ingreso hoy y cobro dentro de unos meses.</div>'''),
    ],
    reel='e-t11-patrimonio', sim=('masas', '¿A qué masa patrimonial pertenece?', 'Lee cada elemento patrimonial y colócalo en su masa: activo no corriente, existencias, realizable, disponible, patrimonio neto, pasivo no corriente o corriente.'),
    ejemplos=[
        dict(t='Balance', enun=r'''<p>Ordena el balance de Taller Náutico Cartagena, S. L.: construcciones 120 000; maquinaria 60 000; amortización acumulada del inmovilizado 30 000; aplicaciones informáticas 5 000; mercaderías 25 000; clientes 18 000; bancos 12 000; capital 100 000; reservas 26 350; resultado del ejercicio 13 650; préstamo a largo 40 000; proveedores 22 000; Hacienda acreedora 8 000.</p>''',
             sol=r'''<p><b>ANC</b> = 120 000 + 60 000 − 30 000 + 5 000 = <b>155 000</b>. <b>AC</b> = existencias 25 000 + realizable 18 000 + disponible 12 000 = <b>55 000</b>. Activo = <b>210 000 €</b>. <b>PN</b> = 100 000 + 26 350 + 13 650 = <b>140 000</b>. <b>PNC</b> = <b>40 000</b>. <b>PC</b> = 22 000 + 8 000 = <b>30 000</b>. PN + pasivo = <b>210 000 €</b>: cuadra.</p>'''),
        dict(t='Amortización', enun=r'''<p>Una furgoneta cuesta 30 000 €, tiene una vida útil de 5 años y un valor residual de 5 000 €. Calcula la cuota anual y el valor neto contable al final del tercer año.</p>''',
             sol=r'''<p>Cuota = (30 000 − 5 000) / 5 = <b>5 000 €/año</b>. Amortización acumulada tras 3 años = 15 000 €. Valor neto contable = 30 000 − 15 000 = <b>15 000 €</b>.</p>'''),
        dict(t='Cuenta de resultados', enun=r'''<p>Una empresa tiene ventas de 300 000 €, aprovisionamientos 120 000, gastos de personal 90 000, amortización 20 000, otros gastos de explotación 30 000 y gastos financieros 4 000. Impuesto: 25 %. Calcula BAII, BAI y beneficio neto.</p>''',
             sol=r'''<p>BAII = 300 000 − 120 000 − 90 000 − 20 000 − 30 000 = <b>40 000 €</b>. BAI = 40 000 − 4 000 = <b>36 000 €</b>. Impuesto = 0,25 × 36 000 = 9 000 €. Beneficio neto = <b>27 000 €</b>.</p>'''),
    ],
    test=[
        dict(q='Los clientes pertenecen al…', o=[
            ('Activo corriente (realizable)', True, 'Derecho de cobro a corto.'),
            ('Pasivo corriente', False, 'No: nos deben a nosotros.'),
            ('Disponible', False, 'Aún no es dinero.'),
            ('Patrimonio neto', False, 'No.')]),
        dict(q='La amortización acumulada aparece…', o=[
            ('En el activo, restando al inmovilizado', True, 'Signo negativo.'),
            ('En el pasivo corriente', False, 'No es una deuda.'),
            ('En el patrimonio neto', False, 'No.'),
            ('Solo en la memoria', False, 'No.')]),
        dict(q='Si el activo es 500 000 € y el pasivo 200 000 €, el patrimonio neto es…', o=[
            ('300 000 €', True, 'PN = A − P.'),
            ('700 000 €', False, 'No se suma.'),
            ('200 000 €', False, 'No.'),
            ('2,5', False, 'Eso sería un ratio.')]),
        dict(q='El BAII es…', o=[
            ('El resultado de explotación', True, 'Antes de intereses e impuestos.'),
            ('El beneficio neto', False, 'Tras impuestos.'),
            ('Las ventas', False, 'No.'),
            ('El resultado financiero', False, 'No.')]),
    ],
    trucos=['Pregunta por cada elemento: ¿es mío y dura más de un año? ¿Me lo deben? ¿Lo debo, a cuánto plazo?', 'Comprueba siempre que el balance cuadra.', 'PyG: BAII → − intereses → BAI → − impuesto → BN.'],
    errores=['Poner la amortización acumulada en el pasivo.', 'Confundir clientes (activo) con proveedores (pasivo).', 'Calcular el impuesto sobre el BAII en lugar del BAI.'],
    videos=[('1SnJjoUX2FU', 'Introducción a la contabilidad: masas patrimoniales y balance', 'ProfeCarlosRomero')],
    mas=r'''<p>El <a href="https://www.icac.gob.es/" rel="noopener" target="_blank">Instituto de Contabilidad y Auditoría de Cuentas</a> publica el Plan General de Contabilidad. Busca el modelo de balance abreviado para pymes y compáralo con el de esta guía.</p>''',
)
