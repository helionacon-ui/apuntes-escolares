from svgs import *
from ._fig import tabla
import math


def figs():
    b = ''
    cx, cy, r = 130, 105, 72
    fases = [('G1', 0, 150, AC), ('S', 150, 250, C4), ('G2', 250, 310, C6), ('M', 310, 360, C5)]
    for n, a1, a2, c in fases:
        x1, y1 = cx + r * math.cos(math.radians(a1 - 90)), cy + r * math.sin(math.radians(a1 - 90))
        x2, y2 = cx + r * math.cos(math.radians(a2 - 90)), cy + r * math.sin(math.radians(a2 - 90))
        big = 1 if a2 - a1 > 180 else 0
        b += f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 {big} 1 {x2:.1f},{y2:.1f}" fill="none" stroke="{c}" stroke-width="16"/>'
        am = math.radians((a1 + a2) / 2 - 90)
        b += txt(cx + (r + 26) * math.cos(am), cy + (r + 26) * math.sin(am) + 5, n, c, 13, 'middle', True)
    b += txt(cx, cy - 4, 'Interfase', FG, 12.5, 'middle', True) + txt(cx, cy + 14, 'G1 + S + G2', MU, 11)
    b += txt(360, 40, 'Cantidad de ADN', FG, 12, 'middle', True)
    P = [(290, 140), (325, 140), (350, 80), (390, 80), (410, 140), (430, 140)]
    b += f'<polyline points="{" ".join(f"{x},{y}" for x, y in P)}" fill="none" stroke="{C4}" stroke-width="3"/>'
    b += line(288, 150, 435, 150, MU, 1) + txt(305, 166, 'G1', AC, 10.5) + txt(338, 166, 'S', C4, 10.5) + txt(370, 166, 'G2', C6, 10.5) + txt(410, 166, 'M', C5, 10.5)
    b += txt(284, 144, '2c', MU, 10.5, 'end') + txt(284, 84, '4c', MU, 10.5, 'end')
    f1 = svg(450, 190, b, 'Ciclo celular con interfase G1, S, G2 y mitosis, y gráfica de la cantidad de ADN que se duplica en la fase S')
    rows = [('Divisiones', 'mitosis: 1 · meiosis: 2 seguidas, con una sola replicación', AC),
            ('Células hijas', 'mitosis: 2 diploides iguales · meiosis: 4 haploides distintas', C4),
            ('Sobrecruzamiento', 'solo en la profase I de la meiosis', C6),
            ('Qué se separa', 'mitosis: cromátidas · meiosis I: homólogos · meiosis II: cromátidas', C3),
            ('Función', 'mitosis: crecer y reparar · meiosis: gametos y variabilidad', C5)]
    f2 = tabla(rows, x2=140, size=11.5, label='Diferencias entre mitosis y meiosis')
    return [('El ciclo celular', f1, 'El ADN se duplica en la fase S; cada cromosoma pasa a tener dos cromátidas hermanas.'),
            ('Mitosis frente a meiosis', f2, 'La meiosis reduce a la mitad el número de cromosomas y mezcla la información genética.')]


T = dict(
    n=6, id='ciclo', titulo='Ciclo celular, mitosis y meiosis', bloque='Biología celular', saberes=['C2'],
    objetivo='Describir las fases del ciclo celular, la mitosis y la citocinesis, la meiosis y su papel en la variabilidad genética, y calcular cromosomas y cantidad de ADN en cada fase.',
    flash=[
        'Ciclo: interfase (G1, S, G2) y fase M (mitosis + citocinesis). En S se replica el ADN.',
        'Mitosis: profase, metafase, anafase y telofase. Se separan cromátidas hermanas.',
        'Citocinesis: estrangulamiento en animales; fragmoplasto y nueva pared en vegetales.',
        'Meiosis I (reduccional): se separan los homólogos. Meiosis II (ecuacional): se separan las cromátidas.',
        'Variabilidad: sobrecruzamiento (profase I) y reparto al azar de los homólogos (anafase I).',
    ],
    cero=[
        'Tus células se dividen constantemente para que crezcas y para reparar heridas. Antes de dividirse copian todo su ADN.',
        'La mitosis reparte una copia exacta a cada célula hija: es como fotocopiar un libro.',
        'La meiosis fabrica óvulos y espermatozoides con la mitad de cromosomas y mezcla la información: por eso los hermanos no son idénticos.',
    ],
    fondo=[
        ('Ciclo celular y su control', r'''<p>El <b>ciclo celular</b> va desde que una célula nace hasta que se divide. En <b>G1</b> crece y fabrica proteínas; en <b>S</b> replica el ADN y cada cromosoma pasa a tener dos <b>cromátidas hermanas</b> unidas por el centrómero; en <b>G2</b> se prepara para dividirse. Algunas células salen del ciclo a <b>G0</b> (neuronas). El ciclo está regulado por <b>puntos de control</b> en los que proteínas (ciclinas y quinasas) comprueban que todo va bien; si fallan los genes que controlan estos puntos, la célula se divide sin control y puede originar un <b>cáncer</b>.</p>'''),
        ('Mitosis y citocinesis', r'''<p><b>Profase</b>: la cromatina se condensa en cromosomas, desaparece el nucléolo, se rompe la envoltura nuclear y se forma el huso acromático. <b>Metafase</b>: los cromosomas se alinean en la placa ecuatorial unidos a los microtúbulos por los cinetocoros. <b>Anafase</b>: se separan las cromátidas hermanas hacia polos opuestos. <b>Telofase</b>: se forman dos núcleos, reaparece la envoltura y la cromatina se descondensa. En la <b>citocinesis</b> la célula animal se divide por estrangulamiento (anillo de actina y miosina) y la vegetal construye una nueva pared desde el centro (fragmoplasto, con vesículas del Golgi).</p>'''),
        ('Meiosis', r'''<p>Dos divisiones tras una sola replicación. En la <b>profase I</b> los cromosomas homólogos se aparean (sinapsis, formando bivalentes o tétradas) e intercambian fragmentos: <b>sobrecruzamiento</b> (quiasmas). En la <b>metafase I</b> los bivalentes se colocan en el ecuador con orientación aleatoria, y en la <b>anafase I</b> se separan los <b>homólogos</b>: las células pasan de 2n a n. La <b>meiosis II</b> es como una mitosis: se separan las cromátidas. Resultado: cuatro células haploides genéticamente distintas. En humanos (2n = 46), solo por el reparto al azar de los homólogos hay 2²³ (más de 8 millones) combinaciones posibles en los gametos, sin contar el sobrecruzamiento.</p>
<div class="box trap"><b>Cuidado</b> «n» cuenta juegos de cromosomas; «c» cuenta cantidad de ADN. Una célula en G2 es 2n pero tiene 4c.</div>'''),
    ],
    reel='b-t6-ciclo', sim=('ciclo', 'Cromosomas y ADN fase a fase', 'Avanza por las fases de la mitosis o de la meiosis de una célula con 2n = 4 y mira cuántos cromosomas, cuántas cromátidas y cuánto ADN hay en cada momento.'),
    ejemplos=[
        dict(t='Problema', enun=r'''<p>Una célula de una especie con 2n = 8 tiene 10 pg de ADN en G1. ¿Cuántos cromosomas y cuánto ADN tendrá en G2, en la metafase mitótica, en cada célula tras la meiosis I y en cada gameto?</p>''',
             sol=r'''<p><b>G2</b>: 8 cromosomas (con dos cromátidas), 20 pg. <b>Metafase mitótica</b>: igual, 8 cromosomas y 20 pg. <b>Tras la meiosis I</b>: 4 cromosomas (aún con dos cromátidas), 10 pg. <b>Gameto</b>: 4 cromosomas de una cromátida, 5 pg.</p>'''),
        dict(t='Interpreta', enun=r'''<p>En una preparación de punta de raíz de cebolla se ve una célula con los cromosomas alineados en el centro. ¿En qué fase está? ¿Puede ser una meiosis?</p>''',
             sol=r'''<p>Está en <b>metafase</b>. No es una meiosis: la punta de la raíz es un <b>meristemo</b>, tejido de crecimiento cuyas células se dividen por mitosis. La meiosis solo se da en las células que forman esporas o gametos.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>Explica dos procesos de la meiosis que generan variabilidad genética.</p>''',
             sol=r'''<p>1) El <b>sobrecruzamiento</b> en la profase I: cromátidas de cromosomas homólogos intercambian fragmentos y se forman combinaciones nuevas de alelos. 2) La <b>segregación al azar</b> de los homólogos en la anafase I: cada par se orienta de forma independiente, de modo que cada gameto recibe una mezcla distinta de cromosomas paternos y maternos.</p>'''),
    ],
    test=[
        dict(q='¿En qué fase se replica el ADN?', o=[
            ('S', True, 'Síntesis.'),
            ('G1', False, 'Crecimiento.'),
            ('Metafase', False, 'El ADN ya está duplicado.'),
            ('Anafase', False, 'No.')]),
        dict(q='En la anafase I de la meiosis se separan…', o=[
            ('Los cromosomas homólogos', True, 'Por eso es reduccional.'),
            ('Las cromátidas hermanas', False, 'Eso ocurre en la anafase II y en la mitosis.'),
            ('Los centriolos', False, 'No.'),
            ('Las histonas', False, 'No.')]),
        dict(q='El sobrecruzamiento ocurre en…', o=[
            ('La profase I', True, 'Entre homólogos apareados.'),
            ('La profase de la mitosis', False, 'En la mitosis no hay apareamiento.'),
            ('La interfase', False, 'No.'),
            ('La telofase II', False, 'No.')]),
        dict(q='Una célula humana en G2 tiene…', o=[
            ('46 cromosomas con dos cromátidas cada uno', True, '2n y 4c.'),
            ('92 cromosomas', False, 'Las cromátidas no son cromosomas separados.'),
            ('23 cromosomas', False, 'Eso es un gameto.'),
            ('46 cromosomas de una cromátida', False, 'Eso es G1.')]),
    ],
    trucos=['PMAT: profase, metafase, anafase, telofase.', 'Meiosis I separa parejas; meiosis II separa gemelas.', 'Haz una tabla n / c / cromátidas para cada fase.'],
    errores=['Confundir número de cromosomas con cantidad de ADN.', 'Decir que en la mitosis hay sobrecruzamiento.', 'Contar cromátidas como cromosomas.'],
    videos=[('RIAsM6lLhFM', 'División celular', 'HISTOLOGÍA, EMBRIOLOGÍA Y GENÉTICA HUMANAS'), ('_GmG2s_dGOM', 'Meiosis. El ciclo celular', 'ARRIBA LA CIENCIA')],
    mas=r'''<p>El <a href="https://learn.genetics.utah.edu/" rel="noopener" target="_blank">Genetic Science Learning Center</a> de la Universidad de Utah (en inglés) tiene animaciones claras de la mitosis, la meiosis y el control del ciclo celular.</p>''',
)
