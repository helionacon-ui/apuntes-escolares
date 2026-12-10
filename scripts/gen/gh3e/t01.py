from svgs import *
from ._fig import tabla


def figs():
    b = ''
    edades = ['0-14', '15-29', '30-44', '45-59', '60-74', '75+']
    pir = [(9, 9), (11, 10), (12, 12), (14, 14), (10, 11), (6, 9)]
    joven = [(22, 21), (16, 16), (11, 11), (7, 7), (4, 4), (1.5, 2)]
    for k, (data, x0, tit) in enumerate([(joven, 110, 'Progresiva (joven)'), (pir, 330, 'Regresiva (envejecida)')]):
        for i, (h, m) in enumerate(data):
            y = 170 - i * 24
            b += f'<rect x="{x0 - h * 4}" y="{y}" width="{h * 4}" height="20" fill="{C2}" opacity=".55"/><rect x="{x0}" y="{y}" width="{m * 4}" height="20" fill="{C4}" opacity=".55"/>'
            if k == 0:
                b += txt(220, y + 14, edades[i], MU, 10.5)
        b += txt(x0, 210, tit, FG, 12.5, 'middle', True)
    b += txt(20, 18, 'hombres', C2, 11, 'start') + txt(420, 18, 'mujeres', C4, 11, 'end')
    f1 = svg(440, 220, b, 'Dos modelos de pirámide de población')
    rows = [('Tasa de natalidad', 'nacimientos / población × 1000 (‰)', AC), ('Tasa de mortalidad', 'defunciones / población × 1000', C2), ('Crecimiento natural', 'natalidad − mortalidad', C3),
            ('Saldo migratorio', 'inmigrantes − emigrantes', C4), ('Esperanza de vida', 'años que se espera vivir al nacer', C5), ('Densidad', 'habitantes / km²', C6)]
    f2 = tabla(rows, x2=160, size=12.5, label='Indicadores demográficos')
    return [('Pirámides de población', f1, 'Una base ancha indica mucha natalidad; una cima ancha, envejecimiento.'),
            ('Medir la población', f2, 'Las tasas se dan en tantos por mil (‰) para comparar territorios de distinto tamaño.')]


T = dict(
    n=1, id='poblacion', titulo='La población del mundo, de España y de Murcia', bloque='Retos del mundo actual', saberes=['A3', 'B7'],
    objetivo='Calcular e interpretar los indicadores demográficos, leer pirámides de población, explicar la distribución de la población y los modelos demográficos, y relacionarlos con el envejecimiento en España.',
    flash=[
        'El mundo superó los 8000 millones de habitantes en 2022 (ONU).',
        'Crecimiento real = crecimiento natural + saldo migratorio.',
        'Transición demográfica: de alta natalidad y mortalidad a ambas bajas.',
        'España: más de 49 millones de habitantes, baja natalidad y alta esperanza de vida (más de 83 años).',
        'Pirámides: progresiva (joven), estancada y regresiva (envejecida).',
    ],
    cero=[
        'La demografía estudia cuánta gente hay, dónde vive y cómo cambia.',
        'La población crece si nacen más de los que mueren o si llegan más de los que se van.',
        'La pirámide de población es un «retrato» de la población por edad y sexo.',
    ],
    fondo=[
        ('Distribución y densidad', r'''<p>La población se concentra en zonas templadas, costas y valles fértiles: Asia oriental y meridional, Europa y el este de Norteamérica. Hay grandes vacíos en desiertos, montañas y zonas polares. En España, la población se reparte entre Madrid y la costa, mientras gran parte del interior está poco poblado (la «España vaciada»). La Región de Murcia supera ligeramente el millón y medio de habitantes y tiene una densidad superior a la media española.</p>'''),
        ('La transición demográfica', r'''<p>En el <b>régimen antiguo</b>, natalidad y mortalidad eran altas y la población crecía poco. Con las mejoras en higiene, alimentación y medicina cae la mortalidad y la población crece deprisa (<b>transición</b>). Después baja la natalidad y se llega al <b>régimen moderno</b>, con crecimiento lento o negativo. Muchos países de África están en plena transición; Europa, España y Japón, en el régimen moderno.</p>'''),
        ('Envejecimiento', r'''<p>España tiene una de las natalidades más bajas del mundo y una de las esperanzas de vida más altas. Consecuencias: más gasto en pensiones y sanidad, falta de relevo en el campo y en algunos oficios. Soluciones que se debaten: conciliar trabajo y familia, ayudas a la natalidad, inmigración y alargar la vida laboral. Las pirámides de 2024 muestran la generación del <b>baby boom</b> (nacidos entre 1958 y 1977) en el centro.</p>
<div class="box trap"><b>Cuidado</b> Que una población disminuya de forma natural no significa que disminuya en total: la inmigración puede compensarlo.</div>'''),
    ],
    reel='gh3-t1-poblacion', sim=('tasas', 'Calcula las tasas', 'Introduce población, nacimientos, defunciones y migraciones de un municipio: verás las tasas y si crece o pierde población.'),
    ejemplos=[
        dict(t='Tasas', enun='Un municipio de 20 000 habitantes tuvo 160 nacimientos y 200 defunciones. Calcula la tasa de natalidad, la de mortalidad y el crecimiento natural.',
             sol=r'''<p>TN = 160 / 20 000 × 1000 = 8 ‰; TM = 10 ‰; CN = −2 ‰.</p><p class="sol-ok">Crecimiento natural negativo: −40 personas.</p>'''),
        dict(t='Crecimiento real', enun='En ese municipio llegaron 500 inmigrantes y se fueron 300 personas. ¿Ganó o perdió población?',
             sol='<p>Saldo migratorio +200; crecimiento natural −40.</p><p class="sol-ok">Ganó 160 habitantes gracias a la inmigración.</p>'),
        dict(t='Pirámide', enun='Una pirámide tiene la base estrecha y la cima ancha. ¿Qué tipo es y qué problemas indica?',
             sol='<p>Pocos jóvenes, muchos mayores.</p><p class="sol-ok">Regresiva: envejecimiento, menos población activa en el futuro y más gasto en pensiones.</p>'),
    ],
    test=[
        dict(q='La tasa de natalidad se expresa en…', o=[
            ('tanto por mil', True, '‰.'),
            ('tanto por ciento', False, 'Se usa ‰ para que no salgan cifras muy pequeñas.'),
            ('habitantes/km²', False, 'Eso es la densidad.'),
            ('años', False, 'Eso es la esperanza de vida.')]),
        dict(q='Una pirámide con base muy ancha corresponde a…', o=[
            ('una población joven con alta natalidad', True, 'Progresiva.'),
            ('una población envejecida', False, 'Esa tiene la base estrecha.'),
            ('una ciudad sin niños', False, 'No.'),
            ('la España actual', False, 'La española es regresiva.')]),
        dict(q='En el régimen demográfico moderno…', o=[
            ('natalidad y mortalidad son bajas', True, 'Crecimiento lento.'),
            ('ambas son altas', False, 'Eso es el antiguo.'),
            ('la mortalidad es alta', False, 'No.'),
            ('la población se duplica cada 20 años', False, 'No.')]),
        dict(q='El crecimiento real de una población es…', o=[
            ('crecimiento natural + saldo migratorio', True, 'Suma las dos vías.'),
            ('solo nacimientos', False, 'No.'),
            ('natalidad × mortalidad', False, 'No.'),
            ('la densidad', False, 'No.')]),
    ],
    trucos=['Tasa = sucesos / población × 1000.', 'Lee la pirámide de abajo arriba: base, cuerpo, cima.', 'Busca entrantes y salientes: guerras, baby boom, crisis.'],
    errores=['Confundir crecimiento natural y real.', 'Usar % en vez de ‰ en las tasas.', 'Pensar que el envejecimiento solo tiene inconvenientes.'],
    videos=[('iUIy4VIZlJk', 'La población (3.º ESO)', 'leccionesdehistoria')],
    mas=r'''<p>Busca en la web del INE (sección «Población») la pirámide de tu municipio y compárala con la de España. Describe tres diferencias.</p>''',
)
