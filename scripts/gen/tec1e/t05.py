from svgs import *
from ._fig import tabla


def res_h(x, y, n, c):
    return f'<rect x="{x - 24}" y="{y - 8}" width="48" height="16" fill="var(--bg,#fff)" stroke="{c}" stroke-width="2"/>' + txt(x, y - 14, n, c, 12, 'middle', True)


def res_v(x, y, n, c):
    return f'<rect x="{x - 8}" y="{y - 24}" width="16" height="48" fill="var(--bg,#fff)" stroke="{c}" stroke-width="2"/>' + txt(x + 14, y + 4, n, c, 12, 'start', True)


def circuito():
    b = arrow_defs()
    b += line(40, 40, 360, 40, FG, 2) + line(40, 160, 360, 160, FG, 2) + line(40, 40, 40, 88, FG, 2) + line(40, 112, 40, 160, FG, 2)
    b += line(250, 40, 250, 160, FG, 2) + line(360, 40, 360, 160, FG, 2)
    b += line(26, 88, 54, 88, FG, 3) + line(32, 112, 48, 112, FG, 3) + txt(20, 92, '+', C4, 13, 'end', True) + txt(64, 104, '12 V', C4, 12, 'start', True)
    b += res_h(140, 40, 'R₁ = 4 Ω', AC) + res_v(250, 100, 'R₂ = 6 Ω', C2) + res_v(360, 100, 'R₃ = 12 Ω', C3)
    b += f'<circle cx="250" cy="40" r="4" fill="{FG}"/><circle cx="250" cy="160" r="4" fill="{FG}"/>'
    b += line(70, 30, 100, 30, C4, 1.4, arrow=True) + txt(85, 24, 'I = 1,5 A', C4, 11, 'middle', True)
    return svg(430, 180, b, 'Circuito mixto')


def figs():
    rows = [('Tensión (V)', 'voltio · «empuje» de la pila', AC), ('Intensidad (I)', 'amperio · carga que pasa por segundo', C2), ('Resistencia (R)', 'ohmio · oposición al paso', C3),
            ('Ley de Ohm', 'V = I · R', C4), ('Serie', 'R = R₁ + R₂ · misma I', C5), ('Paralelo', '1/R = 1/R₁ + 1/R₂ · misma V', C6)]
    return [('Circuito mixto', circuito(), 'R₂ y R₃ en paralelo equivalen a 6 · 12 / 18 = 4 Ω; en serie con R₁ dan 8 Ω. I = 12 / 8 = 1,5 A.'),
            ('Magnitudes y leyes', tabla(rows, x2=140, size=12, label='Magnitudes y leyes eléctricas'), 'Con la ley de Ohm y las reglas de serie y paralelo se resuelven los circuitos de este curso.')]


T = dict(
    n=5, id='electricidad', titulo='Electricidad: circuitos y ley de Ohm', bloque='Proceso de resolución de problemas', saberes=['A4'],
    objetivo='Relacionar tensión, intensidad y resistencia con la ley de Ohm, resolver circuitos en serie, en paralelo y mixtos, calcular potencia y energía y medir con el polímetro.',
    flash=[
        'V = I · R (voltios, amperios, ohmios).',
        'Serie: se suman las resistencias; misma intensidad.',
        'Paralelo: misma tensión; dos resistencias: R = R₁ · R₂ / (R₁ + R₂).',
        'Potencia P = V · I (vatios). Energía E = P · t (kWh).',
        'Polímetro: voltímetro en paralelo, amperímetro en serie.',
    ],
    cero=[
        'Un circuito necesita un generador, conductores, un receptor y un interruptor.',
        'La corriente solo circula si el circuito está cerrado.',
        'Tres magnitudes lo explican casi todo: tensión, intensidad y resistencia.',
    ],
    fondo=[
        ('Elementos y magnitudes', r'''<p>Un circuito tiene <b>generador</b> (pila, fuente), <b>conductores</b>, <b>receptores</b> (bombilla, motor, LED), elementos de <b>control</b> (interruptor, pulsador, conmutador) y de <b>protección</b> (fusible). La <b>tensión</b> (V) es la energía que da el generador a cada carga; la <b>intensidad</b> (I), la carga que pasa por segundo; la <b>resistencia</b> (R), la oposición al paso. La <b>ley de Ohm</b> las une: V = I · R.</p>'''),
        ('Serie, paralelo y mixto', r'''<p>En <b>serie</b>, los receptores van uno detrás de otro: la intensidad es la misma y las tensiones se reparten; si uno se funde, se apagan todos. En <b>paralelo</b>, cada receptor tiene su propio camino: todos reciben la misma tensión y, si uno falla, los demás siguen (así es la instalación de una casa). Un circuito <b>mixto</b> combina ambos: se resuelve por partes.</p>'''),
        ('Potencia, energía y medida', r'''<p>La <b>potencia</b> P = V · I indica la rapidez con la que se consume energía. La <b>energía</b> E = P · t: un horno de 2 kW durante media hora gasta 1 kWh. El <b>polímetro</b> mide tensión (en paralelo con el elemento), intensidad (en serie) y resistencia (con el circuito desconectado).</p>
<div class="box trap"><b>Cuidado</b> Nunca conectes el amperímetro en paralelo con la pila: provocarías un cortocircuito.</div>'''),
    ],
    reel='te1-t5-electricidad', sim=('circuito', 'Circuito mixto', 'Cambia la tensión y las tres resistencias: verás la resistencia equivalente, la intensidad y la tensión, corriente y potencia de cada una.'),
    ejemplos=[
        dict(t='Ohm', enun='Una bombilla de 6 Ω se conecta a 12 V. ¿Qué intensidad circula?',
             sol='<p>I = V / R = 12 / 6 = 2 A.</p><p class="sol-ok">2 A.</p>'),
        dict(t='Serie', enun='Tres resistencias de 10, 20 y 30 Ω en serie con 12 V. Calcula R total e I.',
             sol='<p>R = 60 Ω. I = 12 / 60 = 0,2 A.</p><p class="sol-ok">0,2 A.</p>'),
        dict(t='Energía', enun='Un aire acondicionado de 1200 W funciona 5 horas en un día de agosto en Murcia. ¿Cuánta energía gasta? ¿Cuánto cuesta a 0,15 €/kWh?',
             sol='<p>E = 1,2 kW × 5 h = 6 kWh. Coste: 6 × 0,15 = 0,90 €.</p><p class="sol-ok">6 kWh, 0,90 €.</p>'),
    ],
    test=[
        dict(q='La unidad de resistencia es…', o=[
            ('el ohmio', True, 'Ω.'),
            ('el voltio', False, 'Tensión.'),
            ('el amperio', False, 'Intensidad.'),
            ('el vatio', False, 'Potencia.')]),
        dict(q='En un circuito en paralelo, todos los receptores tienen…', o=[
            ('la misma tensión', True, 'Por eso así se instalan las casas.'),
            ('la misma intensidad', False, 'Eso en serie.'),
            ('la misma resistencia', False, 'No tiene por qué.'),
            ('la misma potencia', False, 'No tiene por qué.')]),
        dict(q='Dos resistencias de 10 Ω en paralelo equivalen a…', o=[
            ('5 Ω', True, '10 · 10 / 20.'),
            ('20 Ω', False, 'Eso en serie.'),
            ('10 Ω', False, 'No.'),
            ('100 Ω', False, 'No.')]),
        dict(q='El amperímetro se conecta…', o=[
            ('en serie', True, 'Para que pase la corriente por él.'),
            ('en paralelo', False, 'Eso el voltímetro.'),
            ('sin circuito', False, 'Eso el óhmetro.'),
            ('a tierra', False, 'No.')]),
    ],
    trucos=['V = I · R: tapa la que buscas.', 'Serie suma; paralelo, «producto entre suma».', 'kW × h = kWh.'],
    errores=['Mezclar mA y A sin convertir.', 'Sumar resistencias en paralelo.', 'Medir resistencias con el circuito encendido.'],
    videos=[('J3_Q3nFjm7U', 'Circuito serie: ejercicios resueltos de la ley de Ohm', 'CursoTutorial')],
    mas=r'''<p>Mira la etiqueta de cinco aparatos de tu casa, anota su potencia y calcula cuánta energía gastan al mes.</p>''',
)
