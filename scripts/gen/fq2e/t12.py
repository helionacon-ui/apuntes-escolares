from svgs import *
from ._fig import tabla


def figs():
    cols = ['#d7301f', '#e34a33', '#f16913', '#fd8d3c', '#fdae6b', '#e6c229', '#b8d63b', '#4daf4a', '#41ab5d', '#2b8cbe', '#3f6fb5', '#5e4fa2', '#6a3d9a', '#54278f', '#3f007d']
    b = ''
    for i in range(15):
        b += f'<rect x="{15 + i * 27}" y="50" width="27" height="30" fill="{cols[i]}" opacity=".85"/>' + txt(28 + i * 27, 96, str(i), FG, 11, 'middle')
    ej = [(2.4, 'limón'), (2.9, 'vinagre'), (7, 'agua pura'), (8.1, 'mar'), (12.5, 'lejía')]
    for k, (p, t) in enumerate(ej):
        x = 15 + p * 27 + 13
        b += line(x, 46, x, 38 - (k % 3) * 11, FG, 1) + txt(x, 34 - (k % 3) * 11, t, FG, 11, 'middle', True)
    b += txt(15, 118, 'ácido', '#d7301f', 12, 'start', True) + txt(217, 118, 'neutro', '#4daf4a', 12, 'middle', True) + txt(420, 118, 'básico', '#54278f', 12, 'end', True)
    f1 = svg(440, 128, b, 'Escala de pH con ejemplos')
    rows = [('Neutralización', 'ácido + base → sal + agua (HCl + NaOH)', AC), ('Combustión', 'combustible + O₂ → CO₂ + H₂O + energía', C4), ('Lluvia ácida', 'SO₂ y NOₓ forman ácidos en la atmósfera', C2),
            ('Efecto invernadero', 'aumento del CO₂ de las combustiones', C5), ('Oxidación', 'el hierro se oxida con aire y humedad', MU)]
    f2 = tabla(rows, x2=140, size=12.5, label='Reacciones de interés')
    return [('pH', f1, 'pH menor que 7 ácido; 7 neutro; mayor que 7 básico.'),
            ('Reacciones de interés', f2, 'Química con impacto en la vida diaria y el ambiente.')]


T = dict(
    n=12, id='acidos-combustion', titulo='Ácidos, bases y combustiones', bloque='El cambio', saberes=['E2'],
    objetivo='Reconocer ácidos y bases por sus propiedades y su pH, escribir reacciones de neutralización y de combustión, y analizar su importancia en la vida cotidiana, la industria y el medio ambiente.',
    flash=[
        'Ácidos: liberan H⁺ en agua; sabor agrio; pH menor que 7.',
        'Bases: liberan OH⁻; tacto jabonoso; pH mayor que 7.',
        'Neutralización: ácido + base → sal + agua.',
        'Combustión: combustible + O₂ → CO₂ + H₂O + energía.',
        'Impactos: lluvia ácida, efecto invernadero; alternativas renovables.',
    ],
    cero=[
        'El limón y el vinagre son ácidos; el jabón y la lejía, básicos.',
        'El pH mide lo ácida o básica que es una sustancia.',
        'Al quemar combustibles se libera energía y CO₂.',
    ],
    fondo=[
        ('Ácidos y bases', r'''<p>Según Arrhenius, un <b>ácido</b> libera iones H⁺ en agua (HCl → H⁺ + Cl⁻) y una <b>base</b> libera OH⁻ (NaOH → Na⁺ + OH⁻). El <b>pH</b> va de 0 a 14: menor que 7 ácido, 7 neutro, mayor que 7 básico. Se mide con indicadores (papel indicador, fenolftaleína, la col lombarda) o con un pH-metro. Nunca se prueban ni se tocan para identificarlos en el laboratorio.</p>'''),
        ('Neutralización', r'''<p>Un ácido y una base reaccionan y forman una <b>sal</b> y <b>agua</b>: HCl + NaOH → NaCl + H₂O. Aplicaciones: los antiácidos (bicarbonato, hidróxido de magnesio) neutralizan el exceso de ácido del estómago; la cal corrige suelos ácidos en agricultura.</p>'''),
        ('Combustión y ambiente', r'''<p>En una <b>combustión</b> un combustible reacciona con oxígeno y desprende energía: C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O. Los combustibles fósiles emiten <b>CO₂</b>, principal gas responsable del aumento del efecto invernadero; el azufre y el nitrógeno producen óxidos que causan <b>lluvia ácida</b>. Si falta oxígeno se forma monóxido de carbono (CO), muy tóxico: por eso los calentadores necesitan ventilación. La Región de Murcia tiene muchas horas de sol: la energía solar fotovoltaica es una alternativa sin combustión.</p>
<div class="box trap"><b>Cuidado</b> Nunca mezcles lejía con amoniaco o con salfumán (ácido clorhídrico): se liberan gases tóxicos.</div>'''),
    ],
    reel='fq2-t12-acidos', sim=('ph', 'Escala de pH', 'Elige una sustancia cotidiana y mira dónde cae en la escala de pH y qué significa.'),
    ejemplos=[
        dict(t='Neutralización', enun='Escribe la reacción entre el ácido nítrico (HNO₃) y el hidróxido de potasio (KOH).',
             sol='<p>HNO₃ + KOH → KNO₃ + H₂O (nitrato de potasio y agua).</p><p class="sol-ok">Sal + agua.</p>'),
        dict(t='Combustión', enun='Ajusta la combustión del metano.',
             sol='<p>CH₄ + 2 O₂ → CO₂ + 2 H₂O.</p><p class="sol-ok">1, 2, 1, 2.</p>'),
        dict(t='pH', enun='Una disolución tiene pH 3 y otra pH 5. ¿Cuál es más ácida y cuántas veces?',
             sol='<p>La de pH 3; cada unidad es un factor 10, así que tiene 100 veces más H⁺.</p><p class="sol-ok">pH 3, 100 veces.</p>'),
    ],
    test=[
        dict(q='Una sustancia con pH 11 es…', o=[
            ('básica', True, 'Mayor que 7.'),
            ('ácida', False, 'Menor que 7.'),
            ('neutra', False, 'pH 7.'),
            ('un gas', False, 'No.')]),
        dict(q='En una neutralización se forma…', o=[
            ('sal y agua', True, 'Ácido + base.'),
            ('CO₂ y agua', False, 'Combustión.'),
            ('solo agua', False, 'Falta la sal.'),
            ('oxígeno', False, 'No.')]),
        dict(q='La combustión incompleta produce un gas tóxico:', o=[
            ('monóxido de carbono (CO)', True, 'Por falta de oxígeno.'),
            ('oxígeno', False, 'No.'),
            ('nitrógeno', False, 'No.'),
            ('vapor de agua', False, 'No es tóxico.')]),
        dict(q='La lluvia ácida se debe a…', o=[
            ('óxidos de azufre y nitrógeno', True, 'Forman ácidos con el agua.'),
            ('el ozono', False, 'No.'),
            ('el vapor de agua', False, 'No.'),
            ('el CO de los bosques', False, 'No.')]),
    ],
    trucos=['Ácido = H delante (HCl, H₂SO₄); base = OH detrás (NaOH).', 'pH: cada número es ×10.', 'Combustión completa: siempre CO₂ + H₂O.'],
    errores=['Pensar que un pH alto es más ácido.', 'Olvidar el agua en la neutralización.', 'Mezclar productos de limpieza.'],
    videos=[('SAES8kiZX6U', '¿Qué es el pH? Escala de pH con ejemplos', 'A Cierta Ciencia')],
    mas=r'''<p>Prepara un indicador casero hirviendo col lombarda y pruébalo con vinagre, agua y bicarbonato: anota los colores.</p>''',
)
