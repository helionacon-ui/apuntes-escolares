from svgs import *
from ._fig import tabla, caja


def figs():
    rows = [('Liquidez', 'AC / PC · ≈ 1,5-2', AC), ('Tesorería', '(realizable + disponible) / PC · ≈ 1', C3), ('Disponibilidad', 'disponible / PC · ≈ 0,1-0,3', C2),
            ('Garantía', 'activo / pasivo · > 1,5', C6), ('Endeudamiento', 'pasivo / (PN + pasivo) · ≈ 0,4-0,6', C4), ('R. económica', 'BAII / activo × 100', C5), ('R. financiera', 'BN / PN × 100', C5)]
    f1 = tabla(rows, x2=135, size=12, label='Principales ratios')
    W, H = 470, 200
    b = ''
    sit = [('Estabilidad total', 'todo es PN', 'sin deudas', C6), ('Equilibrio', 'FM > 0', 'normal', AC), ('Desequilibrio', 'FM < 0', 'concurso', C4), ('Quiebra técnica', 'PN < 0', 'debe más de lo que tiene', C5)]
    sit[3] = ('Quiebra técnica', 'PN < 0', 'debe más de', C5)
    for k, (t, a, d, c) in enumerate(sit):
        x = 8 + k * 116
        b += caja(x, 20, 108, 150, t, [a, d] + (['lo que tiene'] if k == 3 else []), c, 10.5)
    b += txt(235, 192, 'De mejor a peor situación patrimonial', MU, 11, 'middle')
    f2 = svg(W, H, b, 'Situaciones patrimoniales')
    return [('Los ratios más usados', f1, 'Los valores orientativos dependen del sector: un supermercado cobra al contado y puede tener poca liquidez sin problema.'),
            ('Situaciones patrimoniales', f2, 'El fondo de maniobra positivo indica que el activo corriente cubre las deudas a corto.')]


T = dict(
    n=12, id='analisis', titulo='Análisis económico-financiero: fondo de maniobra, ratios y rentabilidad', bloque='Inversión, financiación y contabilidad', saberes=['D3'],
    objetivo='Calcular e interpretar el fondo de maniobra, los ratios de liquidez, tesorería, garantía y endeudamiento, la rentabilidad económica y financiera y el apalancamiento, y proponer medidas de mejora.',
    flash=[
        'Fondo de maniobra = AC − PC = (PN + PNC) − ANC. Positivo: la empresa puede pagar sus deudas a corto.',
        'Liquidez = AC / PC; tesorería = (realizable + disponible) / PC; disponibilidad = disponible / PC.',
        'Garantía = activo / pasivo exigible; endeudamiento = pasivo / (PN + pasivo) o pasivo / PN.',
        'Rentabilidad económica RE = BAII / activo × 100 (rendimiento de los activos). Rentabilidad financiera RF = BN / PN × 100 (rendimiento para los socios).',
        'Apalancamiento positivo: si RE > coste de la deuda, endeudarse aumenta la RF.',
    ],
    cero=[
        'Analizar una empresa es como hacerle un chequeo médico: se miran varios indicadores.',
        'La liquidez dice si puede pagar a tiempo; la rentabilidad, si gana lo suficiente.',
        'Una empresa rentable puede cerrar por no tener dinero para pagar mañana.',
    ],
    fondo=[
        ('El fondo de maniobra', r'''<p>El <b>fondo de maniobra</b> (FM) es la parte del activo corriente financiada con recursos a largo plazo: <b>FM = AC − PC</b> o, de forma equivalente, <b>FM = (PN + PNC) − ANC</b>. Si es <b>positivo</b>, la empresa tiene un colchón para pagar sus deudas a corto. Si es <b>negativo</b>, parte del activo no corriente se financia con deudas a corto y puede tener problemas de pago (riesgo de <b>concurso de acreedores</b>), aunque en sectores que cobran al contado y pagan a plazo (supermercados) puede ser normal. Situaciones: <b>estabilidad total</b> (sin deudas), <b>equilibrio financiero normal</b> (FM > 0), <b>desequilibrio a corto</b> (FM < 0) y <b>quiebra técnica</b> o desequilibrio total (PN < 0: el activo no cubre las deudas).</p>'''),
        ('Ratios financieros', r'''<p>Un <b>ratio</b> es un cociente entre dos magnitudes. <b>Liquidez</b> = AC / PC (orientativo 1,5-2): capacidad de pagar a corto con todo el activo corriente. <b>Tesorería</b> o prueba ácida = (realizable + disponible) / PC (≈ 1): sin contar existencias, que tardan más en convertirse en dinero. <b>Disponibilidad</b> = disponible / PC (≈ 0,1-0,3): demasiado alto indica dinero ocioso. <b>Garantía</b> = activo / pasivo (> 1,5): cuántos euros de activo hay por euro de deuda; si es menor que 1, quiebra técnica. <b>Endeudamiento</b> = pasivo / (PN + pasivo) (≈ 0,4-0,6) o pasivo / PN. También se analiza la <b>calidad</b> de la deuda: PC / pasivo (cuanto menor, mejor). Los valores orientativos cambian según el sector y el libro: interpreta siempre el resultado.</p>'''),
        ('Rentabilidad y apalancamiento', r'''<p>La <b>rentabilidad económica</b> (RE) mide el rendimiento de todos los activos, sin importar cómo se financian: <b>RE = BAII / activo total × 100</b>. Se puede descomponer en margen (BAII / ventas) × rotación (ventas / activo): se gana vendiendo caro o vendiendo mucho. La <b>rentabilidad financiera</b> (RF) mide el rendimiento para los propietarios: <b>RF = beneficio neto / patrimonio neto × 100</b>. El <b>apalancamiento financiero</b> explica su relación: si la RE es mayor que el coste medio de la deuda, pedir prestado aumenta la RF (apalancamiento positivo); si es menor, la reduce. Por eso endeudarse es útil solo cuando la inversión rinde más de lo que cuesta el préstamo.</p>'''),
        ('Diagnóstico y medidas', r'''<p>Un buen análisis no se queda en calcular: <b>interpreta</b> y <b>propone</b>. Con poca liquidez: ampliar capital, convertir deuda a corto en deuda a largo, vender inmovilizado innecesario, reducir existencias, cobrar antes a los clientes. Con exceso de endeudamiento: ampliar capital, no repartir dividendos (reservas), renegociar deudas. Con baja rentabilidad: subir margen (precios, costes) o rotación (vender más con los mismos activos), deshacerse de activos ociosos.</p>
<div class="box trap"><b>Cuidado</b> La RE usa el BAII y el activo total; la RF, el beneficio neto y el patrimonio neto. No los cruces.</div>'''),
    ],
    reel='e-t12-analisis', sim=('ratios', 'Diagnóstico con ratios', 'Introduce las masas del balance y los resultados: el simulador calcula fondo de maniobra, ratios y rentabilidades y escribe un diagnóstico con medidas de mejora.'),
    ejemplos=[
        dict(t='Fondo de maniobra y ratios', enun=r'''<p>Con el balance de Taller Náutico Cartagena, S. L. (tema 11: ANC 155 000; existencias 25 000; realizable 18 000; disponible 12 000; PN 140 000; PNC 40 000; PC 30 000), calcula el fondo de maniobra y los ratios de liquidez, tesorería, disponibilidad, garantía y endeudamiento.</p>''',
             sol=r'''<p>FM = 55 000 − 30 000 = <b>25 000 €</b> (= 180 000 − 155 000): equilibrio. Liquidez = 55 000 / 30 000 = <b>1,83</b>. Tesorería = 30 000 / 30 000 = <b>1</b>. Disponibilidad = 12 000 / 30 000 = <b>0,4</b> (algo alta: dinero quizá ocioso). Garantía = 210 000 / 70 000 = <b>3</b>. Endeudamiento = 70 000 / 210 000 = <b>0,33</b>. Diagnóstico: buena solvencia y bajo endeudamiento; podría invertir parte de la tesorería.</p>'''),
        dict(t='Rentabilidades', enun=r'''<p>La misma empresa tuvo un BAII de 21 000 €. El préstamo de 40 000 € le costó 2 800 € de intereses y el impuesto es del 25 %. Calcula la RE y la RF y comenta.</p>''',
             sol=r'''<p>RE = 21 000 / 210 000 × 100 = <b>10 %</b>. BAI = 21 000 − 2 800 = 18 200; impuesto = 4 550; BN = <b>13 650 €</b> (el resultado del balance). RF = 13 650 / 140 000 × 100 = <b>9,75 %</b>. Antes de impuestos, BAI / PN = 13 %, mayor que la RE: el préstamo cuesta un 7 % (2 800 / 40 000) y el coste medio de todo el pasivo es un 4 % (2 800 / 70 000), ambos menores que la RE del 10 %, así que el <b>apalancamiento es positivo</b>.</p>'''),
        dict(t='Situación', enun=r'''<p>Una empresa tiene AC = 40 000, PC = 65 000, PN = 20 000 y activo total = 150 000. Diagnostica y propone dos medidas.</p>''',
             sol=r'''<p>FM = 40 000 − 65 000 = <b>−25 000 €</b>: <b>desequilibrio financiero a corto</b>; liquidez = 0,62. Pasivo = 150 000 − 20 000 = 130 000; garantía = 150 000 / 130 000 = 1,15 (baja, aunque no hay quiebra técnica porque el PN es positivo). Medidas: <b>ampliar capital</b> y <b>renegociar la deuda a corto para pasarla a largo plazo</b>; también vender inmovilizado que no use.</p>'''),
    ],
    test=[
        dict(q='Un fondo de maniobra negativo indica…', o=[
            ('Posibles problemas para pagar a corto', True, 'AC < PC.'),
            ('Quiebra técnica', False, 'Eso es PN < 0.'),
            ('Exceso de liquidez', False, 'Al contrario.'),
            ('Rentabilidad negativa', False, 'No tiene que ver.')]),
        dict(q='La rentabilidad financiera es…', o=[
            ('Beneficio neto / patrimonio neto', True, 'Para los socios.'),
            ('BAII / activo', False, 'Económica.'),
            ('AC / PC', False, 'Liquidez.'),
            ('Ventas / activo', False, 'Rotación.')]),
        dict(q='El ratio de tesorería no incluye…', o=[
            ('Las existencias', True, 'Son lo menos líquido del AC.'),
            ('Los clientes', False, 'Sí los incluye.'),
            ('Los bancos', False, 'Sí.'),
            ('El pasivo corriente', False, 'Es el denominador.')]),
        dict(q='Hay apalancamiento positivo cuando…', o=[
            ('RE > coste de la deuda', True, 'La deuda rinde más de lo que cuesta.'),
            ('RF < RE', False, 'Eso es negativo.'),
            ('El FM es positivo', False, 'No es eso.'),
            ('No hay deudas', False, 'Sin deuda no hay apalancamiento.')]),
    ],
    trucos=['Calcula primero las masas y comprueba que cuadran; luego los ratios.', 'Cada ratio, con su interpretación en una frase.', 'Medidas: más capital, deuda a largo, cobrar antes, vender lo que sobra.'],
    errores=['Usar el beneficio neto en la RE.', 'Confundir desequilibrio a corto (FM < 0) con quiebra técnica (PN < 0).', 'Dar un ratio sin decir si es bueno o malo.'],
    videos=[('vlEvMOfp5vY', 'Cómo calcular los ratios financieros y el fondo de maniobra', 'Econosublime'), ('qBcShpyEWrA', 'Cómo calcular la rentabilidad económica y financiera', 'Econosublime')],
    mas=r'''<p>Las empresas depositan sus cuentas anuales en el Registro Mercantil, y muchas grandes empresas cotizadas publican su información financiera en la web de la <a href="https://www.cnmv.es/" rel="noopener" target="_blank">CNMV</a>. Busca el balance de una empresa conocida y calcula su fondo de maniobra.</p>''',
)
