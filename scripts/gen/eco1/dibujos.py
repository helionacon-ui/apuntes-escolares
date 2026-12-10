from dib import *
from eco4e.dibujos import D as E4


def _t2():
    s = balanza(130, 60, 'coste', 'beneficio', 0, MU, 180)
    s += caja(280, 20, 220, 170, 'Decidir', ['coste de oportunidad:', 'lo que dejas de hacer', 'incentivos: premios', 'sesgos: atajos que', 'nos engañan'], C3, 12)
    return lienzo(520, 210, s, 'Cómo decidimos')


def _t3():
    s = ejes(40, 20, 240, 170, 'cantidad', 'coste')
    s += fn_curva(50, 30, 220, 150, lambda q: 6 / q + q, (.5, 6), (0, 12.5), AC)
    s += T(160, 155, 'coste medio', AC, 12, 'middle', True)
    s += caja(300, 20, 200, 170, 'Producir', ['factores: tierra,', 'trabajo y capital', 'productividad =', 'producción / horas', 'costes fijos y variables'], C3, 12)
    return lienzo(520, 215, s, 'La producción')


def _t5():
    s = ejes(60, 20, 190, 170, 'cantidad', 'precio')
    s += L(75, 40, 120, 180, C5, 3) + T(122, 60, 'rígida (pan)', C5, 12, 'start', True)
    s += L(75, 150, 240, 175, C2, 3) + T(240, 145, 'elástica', C2, 12, 'end', True)
    s += caja(280, 20, 220, 170, 'Elasticidad', ['cuánto cambia la cantidad', 'si cambia el precio', '> 1: elástica', '< 1: rígida'], C3, 12)
    return lienzo(520, 215, s, 'Elasticidad')


def _t6():
    s = ''
    for k in range(6):
        s += casa(30 + k * 38, 40, 30, 26, C2)
    s += T(130, 110, 'competencia: muchas empresas', C2, 12, 'middle', True)
    s += casa(110, 130, 60, 48, C5) + T(140, 200, 'monopolio: una sola', C5, 12, 'middle', True)
    s += caja(290, 20, 210, 170, 'Fallos de mercado', ['contaminación', 'bienes públicos', 'información desigual', 'poder de mercado'], C3, 12)
    return lienzo(520, 215, s, 'Tipos de mercado')


def _t8():
    s = tarta(110, 110, 80, [.76, .12, .12], [C2, C5, GR])
    s += T(110, 210, 'población activa (ejemplo)', MU, 12, 'middle', True)
    s += etiqueta(250, 60, 'ocupados', C2) + etiqueta(250, 100, 'parados', C5) + etiqueta(250, 140, 'inactivos', GR)
    s += caja(330, 20, 170, 170, 'Paro', ['tasa de paro =', 'parados / activos', '× 100', 'friccional, cíclico,', 'estructural'], C3, 12)
    return lienzo(520, 220, s, 'El mercado de trabajo')


def _t11():
    s = globo(100, 110, 70, C2) + flecha(170, 70, 280, 70, C4, 2.6, 'exportar', 0, 12) + flecha(280, 140, 170, 140, C6, 2.6, 'importar', 0, 12)
    s += caja(300, 20, 200, 170, 'Comercio', ['ventaja comparativa', 'aranceles', 'globalización', 'Cartagena: puerto', 'y refinería'], C3, 12)
    return lienzo(520, 210, s, 'Comercio internacional')


D = {1: E4[2], 2: ('Decidir', _t2(), 'Cada decisión compara costes y beneficios.'), 3: ('Producir', _t3(), 'Al producir más, el coste medio primero baja.'),
     4: E4[3], 5: ('Elasticidad', _t5(), 'Unos productos responden mucho al precio y otros poco.'), 6: ('Mercados', _t6(), 'De muchas empresas a una sola.'),
     7: E4[5], 8: ('Trabajo', _t8(), 'La tasa de paro mide los parados sobre los activos.'), 9: E4[6], 10: E4[7],
     11: ('Comercio', _t11(), 'Los países se especializan y comercian.'), 12: E4[8]}
