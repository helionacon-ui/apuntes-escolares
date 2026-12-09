from svgs import *
import math

EI = [1312, 2372, 520, 900, 801, 1086, 1402, 1314, 1681, 2081, 496, 738, 578, 787, 1012, 1000, 1251, 1521, 419, 590]
SYM = ['H', 'He', 'Li', 'Be', 'B', 'C', 'N', 'O', 'F', 'Ne', 'Na', 'Mg', 'Al', 'Si', 'P', 'S', 'Cl', 'Ar', 'K', 'Ca']


def figs():
    P = Plot(410, 270, (0, 21), (0, 2600), 38).axes([2, 10, 18], [500, 1000, 1500, 2000, 2500], 'Z', 'EI (kJ/mol)')
    pts = [(z + 1, e) for z, e in enumerate(EI)]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        P.seg(x1, y1, x2, y2, AC, 2.5)
    for z, e in pts:
        P.dot(z, e, C4 if SYM[z - 1] in ('He', 'Ne', 'Ar') else AC, 3.5)
    for s in ('He', 'Ne', 'Ar', 'Li', 'Na', 'K'):
        z = SYM.index(s) + 1
        P.label(z, EI[z - 1] + (90 if s in ('He', 'Ne', 'Ar') else -150), s, C4 if s in ('He', 'Ne', 'Ar') else C6, 13, bold=True)
    f1 = P.render('Primera energía de ionización frente al número atómico: picos en los gases nobles y mínimos en los alcalinos')
    b = arrow_defs()
    b += f'<rect x="40" y="40" width="330" height="160" rx="10" fill="{AC}" opacity=".08" stroke="{AC}"/>'
    b += line(60, 215, 350, 215, C4, 3, arrow=True) + txt(205, 235, 'EI, AE y electronegatividad aumentan →', C4, 13, bold=True)
    b += line(25, 50, 25, 195, C6, 3, arrow=True) + txt(55, 125, 'el radio aumenta hacia abajo ↓', C6, 13, bold=True, anchor='start')
    b += txt(360, 70, 'F', FG, 22, bold=True, anchor='end') + txt(360, 92, 'el más electronegativo', MU, 11, anchor='end')
    b += txt(60, 185, 'Cs', FG, 22, bold=True, anchor='start') + txt(60, 165, 'el más grande y metálico', MU, 11, anchor='start')
    f2 = svg(410, 250, f'<g transform="translate(0,0)">{b}</g>', 'Tendencias de las propiedades periódicas en la tabla')
    return [('Energía de ionización', f1, 'Los gases nobles (capas completas) cuestan mucho de ionizar; los alcalinos (un electrón suelto) muy poco.'),
            ('Tendencias', f2, 'En un periodo, más protones atraen más a los electrones: el átomo encoge y retiene más sus electrones. En un grupo, más capas: más grande.')]


T = dict(
    n=2, id='tabla-periodica', titulo='Tabla periódica y propiedades periódicas', bloque='Estructura de la materia', saberes=['A3', 'A2'],
    objetivo='Situar un elemento en la tabla a partir de su configuración y justificar cómo varían el radio, la energía de ionización, la afinidad electrónica y la electronegatividad.',
    flash=[
        'Periodo = último nivel \\(n\\); grupo = electrones de valencia (s y p: 1, 2, 13–18).',
        'Radio: aumenta hacia abajo y hacia la izquierda.',
        'Energía de ionización, afinidad electrónica y electronegatividad: aumentan hacia arriba y hacia la derecha.',
        'Iones isoelectrónicos: más protones ⇒ menor radio (O²⁻ &gt; F⁻ &gt; Na⁺ &gt; Mg²⁺).',
        'Carga nuclear efectiva \\(Z_{ef}=Z-\\sigma\\): explica casi todas las tendencias.',
    ],
    cero=[
        'La tabla periódica no es una lista ordenada al azar: los elementos de una misma columna tienen la misma configuración en su última capa y por eso se comportan de forma parecida.',
        'Las propiedades cambian de forma regular. Un átomo de la derecha (como el flúor o el cloro) tiene muchos protones y pocas capas: atrae mucho los electrones y tiende a ganarlos. Uno de la izquierda (sodio, potasio) los pierde con facilidad.',
        'Saber esto permite predecir qué tipo de enlace formarán dos elementos o qué iones son más estables, sin memorizar nada más.',
    ],
    fondo=[
        ('Configuración y posición', r'''<p>Bloque s: grupos 1–2; bloque p: 13–18; bloque d: metales de transición (3–12); bloque f: lantánidos y actínidos.</p><p>Ejemplo: \([\mathrm{Ar}]\,3d^{10}4s^24p^5\): periodo 4, bloque p, 7 electrones de valencia ⇒ grupo 17 (bromo).</p>'''),
        ('Radio atómico e iónico', r'''<p>En un periodo, \(Z_{ef}\) aumenta y los electrones se acercan al núcleo: el radio disminuye. En un grupo, cada periodo añade una capa: el radio aumenta.</p><p>Los cationes son más pequeños que su átomo; los aniones, más grandes.</p>
<div class="box key"><b>Idea clave</b> En especies isoelectrónicas (mismo número de electrones) manda el número de protones: a más protones, menor radio.</div>'''),
        ('Energía de ionización, afinidad y electronegatividad', r'''<p><b>EI</b>: energía para arrancar un electrón de un átomo gaseoso. <b>AE</b>: energía que se intercambia al captarlo. <b>Electronegatividad</b>: tendencia a atraer los electrones de un enlace (escala de Pauling, máximo F = 4,0).</p>
<div class="box trap"><b>Cuidado</b> Hay pequeñas irregularidades: la EI del O es menor que la del N (2p⁴ tiene un electrón emparejado que se repele) y la del B menor que la del Be.</div>'''),
    ],
    reel='q-t2-periodica', sim=('periodica', 'Explora las propiedades periódicas', 'Elige la propiedad (energía de ionización o electronegatividad) y pasa por los 36 primeros elementos: verás los picos y las tendencias.'),
    ejemplos=[
        dict(t='¿Qué elemento es?', enun=r'Un elemento tiene Z = 35. Escribe su configuración y sitúalo en la tabla.',
             sol=r'''<p>\([\mathrm{Ar}]\,3d^{10}4s^24p^5\): periodo 4, grupo 17 (halógenos). Es el bromo; tiende a ganar un electrón (Br⁻).</p><p class="sol-ok">Bromo, periodo 4, grupo 17.</p>'''),
        dict(t='Ordenar propiedades', enun=r'Ordena Na, Mg y Cl según su radio y su primera energía de ionización.',
             sol=r'''<p>Los tres son del periodo 3; \(Z_{ef}\) crece de izquierda a derecha.</p><p class="sol-ok">Radio: Na &gt; Mg &gt; Cl. EI: Cl &gt; Mg &gt; Na.</p>'''),
        dict(t='Iones isoelectrónicos', enun=r'Compara el tamaño de F⁻ y O²⁻ (PAU de Murcia 2025, convocatoria extraordinaria).',
             sol=r'''<p>Ambos tienen 10 electrones (\(1s^22s^22p^6\)). El F⁻ tiene 9 protones y el O²⁻ solo 8: el núcleo del flúor atrae más a la misma nube.</p><p class="sol-ok">O²⁻ es mayor que F⁻.</p>'''),
    ],
    test=[
        dict(q='¿Cuál tiene mayor energía de ionización?', o=[
            ('Ne', True, 'Gas noble del periodo 2: capa completa.'),
            ('Na', False, 'Alcalino: la más baja.'),
            ('Mg', False, 'Menor que la del Ne.'),
            ('K', False, 'Aún menor que el Na.')]),
        dict(q='¿Cuál es el ion más pequeño?', o=[
            ('Mg²⁺', True, '12 protones para 10 electrones.'),
            ('Na⁺', False, '11 protones.'),
            ('F⁻', False, '9 protones.'),
            ('O²⁻', False, '8 protones: el mayor.')]),
        dict(q='Un elemento con configuración [Ne] 3s² está en…', o=[
            ('Periodo 3, grupo 2', True, 'n = 3 y 2 electrones s: magnesio.'),
            ('Periodo 2, grupo 3', False, 'Mira el último nivel.'),
            ('Periodo 3, grupo 12', False, 'No tiene electrones d.'),
            ('Periodo 2, grupo 2', False, 'El último nivel es el 3.')]),
        dict(q='La electronegatividad…', o=[
            ('Es máxima en el flúor', True, 'Arriba a la derecha (sin gases nobles).'),
            ('Aumenta hacia abajo en un grupo', False, 'Disminuye.'),
            ('Es máxima en el cesio', False, 'Es de las mínimas.'),
            ('Es igual en todo un periodo', False, 'Aumenta hacia la derecha.')]),
    ],
    trucos=['Dibuja una flecha diagonal hacia el flúor: casi todo crece en esa dirección (menos el radio).', 'Para isoelectrónicos cuenta solo protones.', 'Justifica siempre con \\(Z_{ef}\\) y con el número de capas.'],
    errores=['Decir que el radio aumenta hacia la derecha.', 'Incluir los gases nobles al comparar electronegatividades.', 'Olvidar que un anión es mayor que su átomo.'],
    videos=[('ZSjM9K_pB9Y', 'Propiedades periódicas: energía de ionización, afinidad, electronegatividad y radio', 'Academia Alcover'),
            ('alHcrYWfQns', 'Repaso rápido de propiedades periódicas', 'Al fin entendí')],
    mas=r'''<p>Mendeléiev dejó huecos en su tabla de 1869 y predijo las propiedades de elementos aún desconocidos, como el galio y el germanio. Cuando se descubrieron, encajaban casi a la perfección.</p>''',
)
