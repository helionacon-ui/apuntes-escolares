from svgs import *
from ._fig import poly, tabla


def figs():
    # Vistas de una pieza en L con cotas (método europeo)
    s = 2
    W, H = 440, 270
    b = arrow_defs()
    # alzado (arriba izquierda): L de 60 x 40, con escalón 30 x 20
    ox, oy = 40, 120
    alz = [(ox, oy), (ox + 60 * s, oy), (ox + 60 * s, oy - 20 * s), (ox + 30 * s, oy - 20 * s), (ox + 30 * s, oy - 40 * s), (ox, oy - 40 * s)]
    b += poly(alz, FG, 2, AC, .08) + txt(ox + 60, oy + 14, 'ALZADO', MU, 10, 'middle', True)
    # perfil izquierdo a la derecha (europeo): profundidad 30
    px = ox + 60 * s + 40
    b += poly([(px, oy), (px + 30 * s, oy), (px + 30 * s, oy - 40 * s), (px, oy - 40 * s)], FG, 2, AC, .08)
    b += txt(px + 30, oy + 14, 'PERFIL IZQ.', MU, 10, 'middle', True)
    # planta debajo
    py = oy + 30
    b += poly([(ox, py), (ox + 60 * s, py), (ox + 60 * s, py + 30 * s), (ox, py + 30 * s)], FG, 2, AC, .08)
    b += line(ox + 30 * s, py, ox + 30 * s, py + 30 * s, FG, 2) + txt(ox + 60, py + 30 * s + 14, 'PLANTA', MU, 10, 'middle', True)
    # cotas
    def cota(x1, y1, x2, y2, t, dx=0, dy=-6, rot=False):
        c = line(x1, y1, x2, y2, C4, 1, arrow=True) + line(x2, y2, x1, y1, C4, 1, arrow=True)
        return c + txt((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, t, C4, 11, 'middle', True)
    b += cota(ox, oy - 40 * s - 12, ox + 60 * s, oy - 40 * s - 12, '60')
    b += cota(ox - 12, oy, ox - 12, oy - 40 * s, '40', -12, 4)
    b += cota(ox + 30 * s, oy - 20 * s - 12, ox + 60 * s, oy - 20 * s - 12, '30')
    b += cota(ox + 60 * s + 12, oy, ox + 60 * s + 12, oy - 20 * s, '20', 12, 4)
    b += cota(px, oy - 40 * s - 12, px + 30 * s, oy - 40 * s - 12, '30')
    b += txt(330, 230, 'Sistema europeo (primer diedro):', FG, 11, 'middle', True) + txt(330, 246, 'la planta debajo del alzado,', MU, 11, 'middle') + txt(330, 262, 'el perfil izquierdo a la derecha', MU, 11, 'middle')
    f1 = svg(W, H, b, 'Vistas normalizadas de una pieza escalonada con acotación según el sistema europeo')
    rows = [('Escala', 'E = dibujo : realidad (1:50 reduce; 2:1 amplía)', AC), ('Líneas', 'gruesa: contorno · fina: cotas · trazos: ocultas', C4),
            ('Acotación', 'cada medida una vez, en la vista más clara', C6), ('Cortes', 'rayado a 45°, plano de corte indicado', C3),
            ('Formatos', 'serie A: A4 = 210 × 297 mm', C5), ('CAD', 'capas, bloques, cotas asociativas', MU)]
    f2 = tabla(rows, x2=110, size=11.5, label='Normas básicas de dibujo técnico (UNE-EN ISO)')
    return [('Vistas y cotas', f1, 'Tres vistas bastan para una pieza sencilla. Las cotas en milímetros, sin unidad escrita, y cada una en una sola vista.'),
            ('Normalización en un vistazo', f2, 'Las normas UNE-EN ISO hacen que un plano se entienda igual en cualquier taller del mundo.')]


T = dict(
    n=12, id='normalizacion', titulo='Normalización: vistas, cortes, acotación, escalas y CAD', bloque='Normalización y CAD', saberes=['C1', 'D1'],
    objetivo='Representar piezas con las vistas normalizadas necesarias, aplicar cortes y secciones, acotar según las normas UNE-EN ISO, trabajar con escalas y conocer las herramientas básicas de CAD.',
    flash=[
        'Sistema europeo (primer diedro): planta debajo del alzado; perfil izquierdo a la derecha. Americano: al revés.',
        'Vistas necesarias y suficientes: normalmente alzado, planta y un perfil.',
        'Acotación: líneas de cota y auxiliares finas, flechas cerradas, cifras encima en mm; sin repetir cotas.',
        'Cortes: el plano de corte se indica con línea de trazo y punto, gruesa en los extremos; material cortado rayado a 45°.',
        'Escala = dibujo / realidad. Formatos serie A (A4 = 210 × 297 mm).',
    ],
    cero=[
        'Un plano técnico es un idioma: quien lo lea en Cartagena o en Japón debe entender lo mismo.',
        'Por eso hay normas que fijan cómo se colocan las vistas, qué grosor tiene cada línea y cómo se escriben las medidas.',
        'Hoy casi todo se dibuja con ordenador (CAD), pero las reglas son las mismas que a mano.',
    ],
    fondo=[
        ('Vistas', r'''<p>Una pieza se proyecta ortogonalmente sobre las caras de un cubo que la envuelve: alzado, planta, perfiles, vista inferior y posterior. En el <b>sistema europeo</b> (primer diedro, el usado en España), la planta se dibuja <b>debajo</b> del alzado y el perfil izquierdo a la <b>derecha</b>; en el <b>americano</b> (tercer diedro), la planta va encima y el perfil izquierdo a la izquierda. Se elige como alzado la vista que mejor describe la forma, y se dibujan solo las vistas <b>necesarias y suficientes</b>. Las aristas ocultas, con trazos finos; los ejes de simetría, con trazo y punto fino. Las vistas particulares, auxiliares y de detalle completan piezas complejas.</p>'''),
        ('Cortes, secciones y acotación', r'''<p>Un <b>corte</b> imagina la pieza cortada por un plano y retirada la parte delantera, para mostrar el interior. Se indica el plano con línea de trazo y punto (gruesa en los extremos) y letras (A-A); las zonas macizas cortadas se <b>rayan</b> con líneas finas a 45°. Tipos: total, medio corte (piezas simétricas), parcial, quebrado. Una <b>sección</b> muestra solo lo que está en el plano. No se cortan longitudinalmente nervios, tornillos ni ejes macizos. En la <b>acotación</b> (UNE-EN ISO 129) se usan líneas de cota y auxiliares finas, flechas o trazos oblicuos, cifras en mm sin unidad, legibles desde abajo o desde la derecha. Cada dimensión se acota una sola vez, en la vista donde se vea mejor; símbolos: ⌀ diámetro, R radio, □ cuadrado. Sistemas: en serie, en paralelo, combinada, por coordenadas.</p>'''),
        ('Escalas, formatos y CAD', r'''<p>La <b>escala</b> es la razón entre la medida en el dibujo y la real: 1:100 (reducción, arquitectura), 1:1 (natural), 5:1 (ampliación, piezas pequeñas). Escalas normalizadas: 1:2, 1:5, 1:10, 1:20, 1:50… Los <b>formatos</b> de la serie A parten del A0 (1 m²) con proporción 1:√2; el A4 mide 210 × 297 mm. El <b>cajetín</b> recoge título, escala, autor y método de proyección. Los programas <b>CAD</b> (2D y 3D) trabajan con capas, órdenes de dibujo y modificación, referencias a objetos, bloques y cotas asociativas, y generan las vistas a partir de un modelo 3D. Hay opciones gratuitas como FreeCAD o LibreCAD.</p>
<div class="box trap"><b>Cuidado</b> En la PAU no se escribe «mm» junto a las cifras de cota y no se acota sobre aristas ocultas.</div>'''),
    ],
    reel='d-t12-normalizacion', sim=('escala', 'Calculadora de escalas', 'Introduce una medida real o del plano y elige la escala: el simulador hace la conversión, recomienda el formato y muestra la escala gráfica.'),
    ejemplos=[
        dict(t='Calcula', enun=r'''<p>En un plano a escala 1:50, una pared mide 84 mm. ¿Cuánto mide en realidad?</p>''',
             sol=r'''<p>Real = 84 · 50 = 4200 mm = <b>4,2 m</b>.</p>'''),
        dict(t='Calcula', enun=r'''<p>Una pieza de 12 mm se dibuja a escala 5:1. ¿Cuánto mide en el plano?</p>''',
             sol=r'''<p>Dibujo = 12 · 5 = <b>60 mm</b>. Es una escala de ampliación.</p>'''),
        dict(t='Razona', enun=r'''<p>¿Cuándo conviene un medio corte?</p>''',
             sol=r'''<p>En piezas <b>simétricas</b>: media vista muestra el exterior y la otra mitad, cortada, el interior. Así se ahorra una vista. El eje de simetría separa las dos mitades y no se dibujan aristas ocultas en la parte sin cortar.</p>'''),
    ],
    test=[
        dict(q='En el sistema europeo la planta se dibuja…', o=[('Debajo del alzado', True, 'Primer diedro.'), ('Encima del alzado', False, 'Americano.'), ('A la derecha', False, 'No.'), ('Donde quepa', False, 'No.')]),
        dict(q='Escala 1:20: 1 cm del plano son…', o=[('20 cm reales', True, 'Reducción.'), ('2 cm', False, 'No.'), ('0,05 cm', False, 'Al revés.'), ('20 m', False, 'No.')]),
        dict(q='El rayado de un corte se hace…', o=[('Con líneas finas a 45°', True, 'Norma general.'), ('Con líneas gruesas', False, 'No.'), ('En las aristas ocultas', False, 'No.'), ('Con trazo y punto', False, 'Eso es el plano de corte.')]),
        dict(q='El formato A4 mide…', o=[('210 × 297 mm', True, 'Proporción 1:√2.'), ('297 × 420 mm', False, 'A3.'), ('200 × 300 mm', False, 'No.'), ('148 × 210 mm', False, 'A5.')]),
    ],
    trucos=['Gira mentalmente la pieza: el alzado es la vista con más información.', 'Acota por grupos: primero las medidas totales, luego las de cada detalle.', 'En las escalas, piensa «dibujo : realidad» y multiplica o divide.'],
    errores=['Colocar las vistas en sistema americano sin indicarlo.', 'Repetir una cota en dos vistas.', 'Rayar los nervios cortados longitudinalmente.'],
    videos=[('YW7nQXzoqyo', 'Normas de acotación', 'EDUCALE . COM')],
    mas=r'''<p>Descarga gratis <a href="https://www.freecad.org/" rel="noopener" target="_blank">FreeCAD</a> (3D) o <a href="https://librecad.org/" rel="noopener" target="_blank">LibreCAD</a> (2D), programas libres que no necesitan cuenta, y dibuja las vistas de una pieza sencilla de tu casa.</p>''',
)
