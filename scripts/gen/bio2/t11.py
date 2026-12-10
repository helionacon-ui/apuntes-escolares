from svgs import *
from ._fig import tabla


def figs():
    b = arrow_defs()
    pasos = [('1 · Desnaturalización', '≈ 95 °C: se separan las cadenas', C4, 20),
             ('2 · Hibridación', '≈ 50-65 °C: se unen los cebadores', AC, 160),
             ('3 · Extensión', '≈ 72 °C: la Taq polimerasa copia', C6, 300)]
    for t, s, c, x in pasos:
        b += f'<rect x="{x}" y="20" width="124" height="58" rx="10" fill="{c}" opacity=".14" stroke="{c}"/>' + txt(x + 62, 42, t, c, 11.5, 'middle', True) + txt(x + 62, 60, s.split(':')[0], FG, 10.5) + txt(x + 62, 72, s.split(':')[1].strip(), MU, 9.5)
    b += line(144, 49, 158, 49, FG, 2, arrow=True) + line(284, 49, 298, 49, FG, 2, arrow=True)
    b += f'<path d="M362,80 C362,120 82,120 82,82" fill="none" stroke="{MU}" stroke-width="1.6" stroke-dasharray="5 4" marker-end="url(#arg)"/>' + txt(222, 128, 'se repite 25-35 veces', MU, 11, 'middle', True)
    for n in range(6):
        x = 40 + n * 66
        h = 3 * 2 ** n
        b += f'<rect x="{x}" y="{200 - min(h, 44)}" width="40" height="{min(h, 44)}" fill="{C5}" opacity=".7"/>' + txt(x + 20, 214, f'{2 ** n}', FG, 11, 'middle', True)
    b += txt(220, 146, 'copias tras cada ciclo: se duplican (2ⁿ)', C5, 11.5, 'middle', True)
    f1 = svg(440, 222, b, 'Los tres pasos de un ciclo de PCR y el número de copias, que se duplica en cada ciclo')
    rows = [('Bacterias', 'yogur y queso, antibióticos, insulina recombinante, depuradoras', C4),
            ('Levaduras', 'pan, vino y cerveza; vacunas recombinantes', AC),
            ('Hongos', 'penicilina (Penicillium), enzimas industriales', C6),
            ('Virus', 'vectores para terapia génica y vacunas', C3),
            ('Biorremediación', 'microorganismos que degradan petróleo y contaminantes', C5),
            ('Agricultura', 'plantas transgénicas, Bt, biofertilizantes', MU)]
    f2 = tabla(rows, x2=140, size=11.5, label='Microorganismos y sus aplicaciones biotecnológicas')
    return [('Una fotocopiadora de ADN', f1, 'Tras 30 ciclos, una sola molécula puede dar más de mil millones de copias.'),
            ('Microorganismos útiles', f2, 'La biotecnología usa seres vivos o sus moléculas para obtener productos y servicios.')]


T = dict(
    n=11, id='biotecnologia', titulo='Microorganismos y biotecnología', bloque='Biotecnología', saberes=['E1'],
    objetivo='Describir bacterias, virus y otros microorganismos, explicar las técnicas de ingeniería genética (enzimas de restricción, vectores, PCR, CRISPR) y valorar sus aplicaciones en salud, agricultura, industria y medio ambiente.',
    flash=[
        'Bacterias: procariotas; se reproducen por bipartición; intercambian genes por conjugación, transformación y transducción.',
        'Virus: acelulares, ADN o ARN y cápsida; ciclo lítico y lisogénico. Retrovirus (VIH): transcriptasa inversa.',
        'ADN recombinante: enzimas de restricción cortan, ligasa une, un vector (plásmido) introduce el gen en una bacteria.',
        'PCR: desnaturalización, hibridación de cebadores y extensión con polimerasa termoestable (Taq). Copias = 2ⁿ.',
        'CRISPR-Cas9: un ARN guía lleva a la enzima Cas9 a cortar un punto exacto del ADN para editarlo.',
    ],
    cero=[
        'Las bacterias, los hongos microscópicos y los virus están en todas partes. Muchos nos hacen daño, pero muchísimos más nos son útiles.',
        'Con la ingeniería genética podemos cortar un gen humano, por ejemplo el de la insulina, y meterlo en una bacteria para que lo fabrique.',
        'La PCR copia un trozo de ADN millones de veces en pocas horas: se usa para diagnosticar enfermedades y en la investigación forense.',
    ],
    fondo=[
        ('Los microorganismos', r'''<p>Las <b>bacterias</b> son procariotas con gran diversidad metabólica: fotosintéticas, quimiosintéticas, heterótrofas saprófitas, simbióticas o parásitas. Se reproducen por <b>bipartición</b> y aumentan su variabilidad por <b>conjugación</b> (pasan plásmidos por un pili), <b>transformación</b> (captan ADN del medio) y <b>transducción</b> (un virus transporta genes). Las <b>arqueas</b> viven a menudo en ambientes extremos, como las balsas de las salinas. Los <b>hongos</b> (levaduras y mohos) y los <b>protozoos</b> y algas unicelulares son eucariotas. Los <b>virus</b> no son células: tienen un ácido nucleico (ADN o ARN), una <b>cápsida</b> de proteínas y a veces una envoltura; solo se multiplican dentro de una célula. En el <b>ciclo lítico</b> se multiplican y la destruyen; en el <b>lisogénico</b> su ADN se integra en el de la célula y permanece latente. Los <b>retrovirus</b> (VIH) copian su ARN en ADN con la <b>transcriptasa inversa</b>. Los <b>priones</b> son proteínas mal plegadas infecciosas.</p>'''),
        ('Ingeniería genética', r'''<p>Para obtener <b>ADN recombinante</b>: 1) se corta el ADN con <b>enzimas de restricción</b>, que reconocen secuencias concretas (a menudo palindrómicas) y dejan extremos cohesivos; 2) se corta un <b>vector</b> (plásmido bacteriano o virus) con la misma enzima; 3) se unen con la <b>ADN ligasa</b>; 4) se introduce en una célula hospedadora y 5) se seleccionan las que lo han incorporado (por ejemplo, con un gen de resistencia a un antibiótico). Así se produce <b>insulina</b> humana en bacterias desde los años 80. La <b>PCR</b> (Kary Mullis, 1983) amplifica un fragmento con ciclos de temperatura y una polimerasa resistente al calor de la bacteria <i>Thermus aquaticus</i>. La <b>secuenciación</b> lee el orden de las bases. <b>CRISPR-Cas9</b> (Jennifer Doudna y Emmanuelle Charpentier, Nobel de Química 2020, a partir de los trabajos del alicantino <b>Francis Mojica</b> en las salinas de Santa Pola) permite editar genes con precisión.</p>
<div class="box trap"><b>Cuidado</b> En la PCR no se usa helicasa: las cadenas se separan con calor. Y la polimerasa debe ser termoestable.</div>'''),
        ('Aplicaciones y debate ético', r'''<p><b>Salud</b>: fármacos recombinantes (insulina, hormona del crecimiento, factores de coagulación), vacunas, diagnóstico por PCR, terapia génica. <b>Agricultura</b>: plantas transgénicas resistentes a plagas (maíz Bt) o con mejor valor nutritivo; en Murcia, el <b>CEBAS-CSIC</b> investiga cultivos y técnicas para el regadío del sureste. <b>Industria y medio ambiente</b>: enzimas para detergentes, biocombustibles, <b>biorremediación</b> de suelos y aguas contaminados, y depuración de aguas residuales con bacterias. La biotecnología plantea debates sobre seguridad alimentaria, biodiversidad, patentes y la edición de embriones humanos; conviene argumentar con datos.</p>'''),
    ],
    reel='b-t11-biotecnologia', sim=('pcr', 'Termociclador virtual', 'Elige el número de ciclos de PCR y sigue cada paso con su temperatura. El simulador calcula las copias de ADN y te avisa si te equivocas de temperatura.'),
    ejemplos=[
        dict(t='Problema', enun=r'''<p>Se parte de 10 moléculas de ADN y se hacen 20 ciclos de PCR con eficacia del 100 %. ¿Cuántas copias habrá?</p>''',
             sol=r'''<p>Cada ciclo duplica: N = 10 · 2²⁰ = 10 · 1 048 576 ≈ <b>10,5 millones de moléculas</b>. En la práctica la eficacia baja en los últimos ciclos porque se agotan los reactivos.</p>'''),
        dict(t='Diseña', enun=r'''<p>Explica los pasos para que una bacteria fabrique insulina humana.</p>''',
             sol=r'''<p>1) Obtener el gen: a partir del ARNm de insulina, con <b>transcriptasa inversa</b> se fabrica un ADN complementario sin intrones (las bacterias no hacen splicing). 2) Cortar el gen y un <b>plásmido</b> con la misma enzima de restricción. 3) Unirlos con <b>ligasa</b>. 4) Introducir el plásmido recombinante en bacterias (<b>transformación</b>). 5) Seleccionar las bacterias transformadas con un antibiótico y cultivarlas en fermentadores. 6) Purificar la insulina.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>Diferencia el ciclo lítico del lisogénico.</p>''',
             sol=r'''<p>En el <b>lítico</b>, el virus inyecta su ácido nucleico, usa la maquinaria celular para fabricar nuevos virus y la célula estalla (lisis) liberándolos. En el <b>lisogénico</b>, el ADN vírico se integra en el cromosoma bacteriano (<b>profago</b>) y se replica con él sin dañar a la célula; ante ciertos estímulos puede pasar al ciclo lítico.</p>'''),
    ],
    test=[
        dict(q='La transcriptasa inversa…', o=[
            ('Fabrica ADN a partir de ARN', True, 'Retrovirus como el VIH.'),
            ('Fabrica ARN a partir de ADN', False, 'Eso hace la ARN polimerasa.'),
            ('Corta el ADN', False, 'Eso hacen las enzimas de restricción.'),
            ('Une fragmentos de ADN', False, 'Eso hace la ligasa.')]),
        dict(q='En la PCR las cadenas de ADN se separan…', o=[
            ('Por calentamiento a unos 95 °C', True, 'Desnaturalización.'),
            ('Con helicasa', False, 'No se usa.'),
            ('Con enzimas de restricción', False, 'No.'),
            ('Con cebadores', False, 'Los cebadores se unen después.')]),
        dict(q='La conjugación bacteriana consiste en…', o=[
            ('Pasar ADN (plásmidos) de una bacteria a otra por un pili', True, 'Transferencia horizontal.'),
            ('Dividirse en dos', False, 'Eso es la bipartición.'),
            ('Captar ADN libre', False, 'Eso es la transformación.'),
            ('Recibir genes de un virus', False, 'Eso es la transducción.')]),
        dict(q='En la técnica CRISPR-Cas9, ¿qué dirige el corte?', o=[
            ('Un ARN guía complementario de la secuencia diana', True, 'Por eso es tan preciso.'),
            ('Un anticuerpo', False, 'No.'),
            ('La temperatura', False, 'No.'),
            ('Un plásmido', False, 'Puede usarse para introducir el sistema, pero no guía el corte.')]),
    ],
    trucos=['PCR = 95 → 55 → 72, y vuelta a empezar.', 'Corta (restricción), pega (ligasa), mete (vector), elige (marcador).', 'Virus: no son células; necesitan una para multiplicarse.'],
    errores=['Decir que los virus son bacterias o que se curan con antibióticos.', 'Olvidar que el gen eucariota debe ir sin intrones para expresarse en bacterias.', 'Usar helicasa en la PCR.'],
    videos=[('UbCiVFut9iY', 'Biotecnología: temario de 2.º de Bachillerato', 'Estudian3')],
    mas=r'''<p>El <a href="https://www.cebas.csic.es/" rel="noopener" target="_blank">CEBAS-CSIC</a>, en el campus de Espinardo (Murcia), investiga en biología vegetal, suelos y agua. En su web puedes ver en qué proyectos trabaja.</p>''',
)
