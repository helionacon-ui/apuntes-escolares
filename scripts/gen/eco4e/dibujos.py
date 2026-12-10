from dib import *


def _t1():
    s = bombilla(70, 80, 1.1) + T(70, 170, 'idea', AM, 13, 'middle', True)
    s += cadena(150, 40, ['Detectar|problema', 'Idear|soluciones', 'Probar', 'Mejorar'], None, 80, 56, 12, 12)
    s += T(330, 140, 'creatividad: muchas ideas, luego elegir', MU, 13, 'middle', True)
    s += T(330, 170, 'también se emprende en el barrio o en clase', C6, 13, 'middle', True)
    return lienzo(520, 190, s, 'Emprender y crear')


def _t2():
    s = R(30, 40, 200, 120, C6, C6, .08, 6) + T(130, 30, 'tiempo: 2 horas', MU, 13, 'middle', True)
    s += R(30, 40, 120, 120, AC, AC, .2, 6, 0) + T(90, 105, 'estudiar', AC, 14, 'middle', True) + T(190, 105, 'jugar', C6, 13, 'middle', True)
    s += T(130, 190, 'coste de oportunidad: lo que dejas', C4, 13, 'middle', True)
    s += caja(270, 30, 230, 140, 'Agentes', ['familias: consumen, trabajan', 'empresas: producen', 'sector público: servicios', 'e impuestos'], C3, 12)
    return lienzo(520, 205, s, 'Escasez y elección')


def _t3():
    s = ejes(60, 20, 240, 170, 'cantidad', 'precio')
    s += L(80, 40, 280, 170, C2, 3) + L(80, 170, 280, 40, C4, 3)
    s += C(180, 105, 6, FG, FG) + L(60, 105, 180, 105, MU, 1.2, '4 4') + L(180, 105, 180, 190, MU, 1.2, '4 4')
    s += T(280, 160, 'demanda', C2, 13, 'end', True) + T(286, 44, 'oferta', C4, 13, 'start', True) + T(192, 98, 'equilibrio', FG, 13, 'start', True)
    s += T(420, 80, 'poco y deseado:', MU, 13, 'middle', True) + T(420, 102, 'el precio sube', C4, 14, 'middle', True)
    return lienzo(520, 215, s, 'Oferta y demanda')


def _t4():
    s = cadena(20, 30, [('Comprar', C4), ('Producir', AC), ('Vender', C6)], None, 110, 46, 30, 14) + T(230, 104, 'recursos humanos y finanzas', MU, 12, 'middle', True)
    s += caja(20, 120, 230, 70, 'Autónomo', ['responde con todo'], C5, 13) + caja(270, 120, 230, 70, 'Sociedad limitada', ['responde con lo aportado'], C2, 13)
    return lienzo(520, 205, s, 'Funciones y formas de empresa')


def _t5():
    s = grafico_barras(30, 30, 230, 130, [96, 98, 101, 104], ['año 1', 'año 2', 'año 3', 'año 4'], [C2] * 4, 110)
    s += T(150, 198, 'PIB: todo lo producido en un año', MU, 12, 'middle', True)
    s += persona(330, 40, C6, .8) + persona(370, 40, C6, .8) + persona(410, 40, C6, .8) + persona(450, 40, C5, .8)
    s += T(390, 140, 'población activa', FG, 13, 'middle', True) + T(390, 162, 'paro = buscan y no encuentran', C5, 12, 'middle', True)
    return lienzo(520, 210, s, 'Producción y empleo')


def _t6():
    s = monedas_pila(60, 70, 5) + T(70, 126, '10 €', AM, 14, 'middle', True)
    s += R(140, 40, 90, 70, C6, C6, .15, 6) + T(185, 70, '5 barras', C6, 13, 'middle', True) + T(185, 92, 'de pan', C6, 13, 'middle', True)
    s += flecha(240, 75, 290, 75, C5, 2.4, 'inflación') + R(300, 40, 90, 70, C5, C5, .15, 6) + T(345, 70, '4 barras', C5, 13, 'middle', True) + T(345, 92, 'de pan', C5, 13, 'middle', True)
    s += T(260, 150, 'si suben los precios, el mismo dinero compra menos', FG, 13, 'middle', True)
    s += T(450, 70, 'banco:', MU, 12, 'middle', True) + T(450, 90, 'guarda y presta', MU, 12, 'middle', True)
    return lienzo(520, 170, s, 'Dinero e inflación')


def _t7():
    s = cadena(20, 40, [('impuestos', AM), ('Estado', AC), ('servicios', C6)], None, 120, 46, 40, 14)
    s += P('M440 90q0 50 -200 50t-200 -50', MU, 1.6, dash='5 4', flecha=True) + T(260, 160, 'IRPF al ganar · IVA al comprar', FG, 13, 'middle', True)
    s += T(260, 186, 'sanidad, educación, carreteras', MU, 12, 'middle', True)
    return lienzo(520, 200, s, 'El circuito de los impuestos')


def _t8():
    s = tarta(110, 100, 80, [.5, .3, .2], [C6, C2, AM])
    s += T(80, 80, '50 %', '#fff', 14, 'middle', True) + T(150, 140, '30 %', '#fff', 13, 'middle', True) + T(150, 66, '20 %', '#fff', 13, 'middle', True)
    s += caja(230, 30, 270, 130, 'Regla 50/30/20', ['necesidades 50 %', 'deseos 30 %', 'ahorro 20 %'], C3, 13)
    return lienzo(520, 195, s, 'Un presupuesto sencillo')


def _t9():
    s = caja(20, 20, 150, 90, 'Guardar', ['cuenta,', 'depósito'], C6, 13) + caja(185, 20, 150, 90, 'Invertir', ['más ganancia,', 'más riesgo'], C3, 13) + caja(350, 20, 150, 90, 'Pedir', ['préstamo', 'con intereses'], C4, 13)
    s += R(60, 130, 400, 50, C5, C5, .1, 8) + T(260, 160, '«ganancia segura y rápida» = señal de fraude', C5, 14, 'middle', True)
    return lienzo(520, 195, s, 'Productos financieros y fraude')


def _t10():
    s = ''
    cells = [('Socios', 0, 0, 1, 2, C3), ('Actividades', 1, 0, 1, 1, AC), ('Recursos', 1, 1, 1, 1, AC), ('Propuesta de valor', 2, 0, 1, 2, C4), ('Relación', 3, 0, 1, 1, C6), ('Canales', 3, 1, 1, 1, C6), ('Clientes', 4, 0, 1, 2, C2)]
    for t, i, j, w, h, c in cells:
        x, y = 20 + i * 96, 20 + j * 60
        s += R(x, y, w * 96, h * 60, c, c, .12, 2, 1.6) + T(x + w * 48, y + 20, t if len(t) < 14 else 'Propuesta', c, 12, 'middle', True)
    s += R(20, 140, 240, 44, C5, C5, .12, 2, 1.6) + T(140, 166, 'Costes', C5, 12, 'middle', True) + R(260, 140, 240, 44, C6, C6, .12, 2, 1.6) + T(380, 166, 'Ingresos', C6, 12, 'middle', True)
    return lienzo(520, 200, s, 'Lienzo del modelo de negocio')


def _t11():
    s = ejes(30, 20, 260, 160, 'unidades', '€')
    s += L(40, 120, 280, 120, C5, 2, '6 4') + L(40, 120, 280, 40, C5, 3) + L(40, 180, 280, 30, C6, 3)
    s += C(178, 94, 6, FG, FG) + T(186, 110, 'umbral', FG, 13, 'start', True)
    s += T(286, 40, 'costes', C5, 12, 'start', True) + T(250, 22, 'ingresos', C6, 12, 'middle', True) + T(286, 124, 'fijos', C5, 12, 'start', True)
    s += T(420, 80, 'a partir del umbral,', MU, 13, 'middle', True) + T(420, 102, 'hay beneficio', C6, 14, 'middle', True)
    return lienzo(520, 210, s, 'Punto muerto o umbral de rentabilidad')


def _t12():
    s = cadena(20, 40, ['Prototipo', 'Probar con|usuarios', 'Mejorar', 'Presentar'], None, 104, 56, 18, 13)
    s += caja(20, 120, 480, 60, 'Sostenible', ['personas · planeta · beneficio'], C6, 13)
    return lienzo(520, 195, s, 'Del prototipo a la presentación')


D = {
    1: ('Emprender', _t1(), 'Detectar un problema y probar soluciones también es emprender.'),
    2: ('Elegir', _t2(), 'Lo que dejas de hacer al elegir es el coste de oportunidad.'),
    3: ('Mercado', _t3(), 'El precio se fija donde se cruzan oferta y demanda.'),
    4: ('Empresa', _t4(), 'Comprar, producir y vender; y elegir bien la forma jurídica.'),
    5: ('Macroeconomía', _t5(), 'El PIB mide lo producido; el paro, quién no encuentra trabajo.'),
    6: ('Inflación', _t6(), 'Con inflación, tu dinero pierde poder de compra.'),
    7: ('Impuestos', _t7(), 'Pagamos impuestos y recibimos servicios públicos.'),
    8: ('Presupuesto', _t8(), 'Primero lo necesario, luego deseos y siempre algo de ahorro.'),
    9: ('Finanzas', _t9(), 'Más rentabilidad suele significar más riesgo; desconfía de lo «seguro y rápido».'),
    10: ('Modelo de negocio', _t10(), 'El lienzo resume en una página cómo funcionará el proyecto.'),
    11: ('Números del proyecto', _t11(), 'Por debajo del umbral hay pérdidas; por encima, beneficio.'),
    12: ('Presentar', _t12(), 'Probar barato antes de invertir mucho.'),
}
