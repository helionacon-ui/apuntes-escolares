from svgs import *
from ._fig import tabla, piramide


def figs():
    g = [('0-9', 4.4, 4.2), ('10-19', 5.2, 4.9), ('20-29', 5.5, 5.3), ('30-39', 6.2, 6.1), ('40-49', 8.2, 7.9), ('50-59', 7.7, 7.8), ('60-69', 5.8, 6.2), ('70-79', 4.0, 4.7), ('80+', 2.2, 3.7)]
    f1 = piramide(g, label='Pirámide regresiva de ejemplo', titulo='Población de ejemplo (regresiva)')
    rows = [('TBN', 'nacimientos / población × 1 000', AC), ('TBM', 'defunciones / población × 1 000', C5), ('Crec. natural', 'TBN − TBM (‰)', C6),
            ('ICF', 'hijos por mujer · relevo: 2,1', C3), ('Mort. infantil', 'muertes < 1 año / nacidos × 1 000', C4), ('Envejecimiento', '≥ 65 / < 15 × 100', C2)]
    f2 = tabla(rows, x2=130, size=12, label='Indicadores demográficos')
    return [('Una pirámide regresiva', f1, 'Datos inventados con la forma típica de la España actual: base estrecha, ensanchamiento en las generaciones del baby boom (40-59 años) y cúspide ancha con más mujeres.'),
            ('Indicadores demográficos', f2, 'Las tasas se expresan en tantos por mil (‰), salvo el índice de envejecimiento, en porcentaje.')]


T = dict(
    n=7, id='poblacion', titulo='La población: dinámica natural y estructura', bloque='La ordenación del territorio', saberes=['C1'],
    objetivo='Calcular e interpretar los indicadores demográficos, explicar la transición demográfica española, comentar pirámides de población y analizar el envejecimiento y sus consecuencias.',
    flash=[
        'Fuentes: padrón municipal (continuo), censo (cada 10 años), Movimiento Natural de la Población, Estadística de Migraciones (INE).',
        'Tasas: TBN y TBM (‰), crecimiento natural = TBN − TBM; ICF (hijos por mujer; relevo generacional 2,1); mortalidad infantil (‰ nacidos vivos).',
        'España 2024 (INE): 318 005 nacimientos, ICF 1,10, edad media a la maternidad 32,6 años, esperanza de vida 84 años (81,4 hombres; 86,5 mujeres).',
        'Transición demográfica: régimen antiguo (TBN y TBM altas), transición (baja la mortalidad, gran crecimiento), régimen moderno (ambas bajas).',
        'Pirámides: progresiva (base ancha), estacionaria y regresiva (base estrecha, envejecida). España: regresiva y envejecida.',
    ],
    cero=[
        'La demografía cuenta personas: cuántas nacen, cuántas mueren, cuántas llegan y se van.',
        'En España nacen pocos niños y se vive muchos años: por eso la población envejece.',
        'La pirámide de población es una foto de la población por edades y sexo.',
    ],
    fondo=[
        ('Fuentes y tasas', r'''<p>Las fuentes demográficas son el <b>padrón municipal</b> (registro continuo de vecinos), los <b>censos</b> (recuento cada diez años, con muchas variables), el <b>Movimiento Natural de la Población</b> (nacimientos, defunciones, matrimonios) y las estadísticas de <b>migraciones</b>, elaboradas por el <b>INE</b> (y en Murcia por el CREM). La <b>tasa bruta de natalidad</b> (TBN) es el número de nacidos vivos por cada 1 000 habitantes en un año; la de <b>mortalidad</b> (TBM), las defunciones por 1 000 habitantes. El <b>crecimiento natural o vegetativo</b> es la diferencia (TBN − TBM). El <b>índice coyuntural de fecundidad</b> (ICF) es el número medio de hijos por mujer; el reemplazo generacional exige unos 2,1. La <b>mortalidad infantil</b> (fallecidos menores de un año por 1 000 nacidos vivos) es un buen indicador de desarrollo. El <b>crecimiento real</b> suma el natural y el saldo migratorio.</p>'''),
        ('Evolución: la transición demográfica', r'''<p>Hasta comienzos del siglo XX España estaba en el <b>régimen demográfico antiguo</b>: natalidad y mortalidad muy altas (epidemias, hambrunas) y crecimiento escaso. Durante la <b>transición</b> (primeros dos tercios del siglo XX) la mortalidad bajó por las mejoras sanitarias e higiénicas mientras la natalidad se mantenía alta: fuerte crecimiento, interrumpido por la gripe de 1918 y la Guerra Civil. Entre finales de los años cincuenta y mediados de los setenta hubo un <b>baby boom</b>. Desde finales de los setenta la natalidad cayó con rapidez (incorporación de la mujer al trabajo, anticonceptivos, cambios de valores, coste de la vivienda, precariedad laboral): España entró en el <b>régimen moderno</b>, con una de las fecundidades más bajas del mundo (ICF 1,10 en 2024) y un crecimiento natural negativo en los últimos años, compensado por la inmigración.</p>'''),
        ('Estructura y pirámides', r'''<p>La estructura por <b>edad</b> se agrupa en jóvenes (0-14), adultos (15-64) y mayores (65 y más). La <b>pirámide de población</b> representa en barras horizontales el porcentaje de hombres (izquierda) y mujeres (derecha) por grupos de edad. <b>Progresiva</b>: base ancha y cima estrecha (alta natalidad, poblaciones jóvenes). <b>Estacionaria</b>: barras parecidas en la base y el centro. <b>Regresiva</b>: base estrecha y cima ancha (baja natalidad, envejecimiento). Al comentarla se identifican los <b>entrantes</b> (generaciones huecas: Guerra Civil, caída de la natalidad) y <b>salientes</b> (baby boom), la mayor esperanza de vida femenina en la cúspide y la llegada de inmigrantes adultos jóvenes. La Región de Murcia tiene una población <b>más joven</b> que la media española y una natalidad de las más altas del país.</p>'''),
        ('Envejecimiento', r'''<p>El <b>envejecimiento</b> se mide con el porcentaje de mayores de 65 años (en España, cerca de uno de cada cinco habitantes) y el <b>índice de envejecimiento</b> (mayores de 65 por cada 100 menores de 15). Sus causas son la baja natalidad y la alta esperanza de vida. Consecuencias: presión sobre las <b>pensiones</b> y la <b>sanidad</b>, necesidad de servicios de dependencia, despoblación rural y menor población activa. Respuestas: políticas de apoyo a la natalidad y la conciliación, inmigración, prolongación de la vida laboral.</p>
<div class="box trap"><b>Cuidado</b> En la pirámide, el eje horizontal es porcentaje (o miles de personas), no edad. La edad va en el eje vertical.</div>'''),
    ],
    reel='g-t7-poblacion', sim=('tasas', 'Calculadora de indicadores demográficos', 'Introduce la población, los nacimientos, las defunciones y los movimientos migratorios de un municipio: el simulador calcula las tasas, el crecimiento natural y el real, y los interpreta.'),
    ejemplos=[
        dict(t='Tasas', enun=r'''<p>Un municipio de 20 000 habitantes registra en un año 180 nacimientos, 210 defunciones, 600 inmigrantes y 350 emigrantes. Calcula TBN, TBM, crecimiento natural y crecimiento real.</p>''',
             sol=r'''<p>TBN = 180 / 20 000 × 1 000 = <b>9 ‰</b>. TBM = 210 / 20 000 × 1 000 = <b>10,5 ‰</b>. Crecimiento natural = 9 − 10,5 = <b>−1,5 ‰</b> (−30 personas). Saldo migratorio = 600 − 350 = +250. Crecimiento real = −30 + 250 = <b>+220 habitantes</b> (+1,1 %). Es el caso típico de muchos municipios españoles: pierden población por crecimiento natural y la ganan por inmigración.</p>'''),
        dict(t='Pirámide', enun=r'''<p>Comenta la pirámide de la figura 1.</p>''',
             sol=r'''<p>Es una pirámide <b>regresiva</b> o de bulbo: base estrecha (0-19 años, en torno al 4-5 % por sexo) por la baja natalidad, ensanchamiento máximo en los grupos de <b>40-59</b> años (generaciones del baby boom) y cúspide amplia (80 y más) con <b>más mujeres</b> por su mayor esperanza de vida. Es una población <b>envejecida</b>, propia de un país desarrollado en el régimen demográfico moderno, como la España actual. Consecuencias: pocos jóvenes para reemplazar a los adultos, aumento futuro de jubilados. Si hubiera inmigración, se notaría un ensanchamiento en las edades de 25-45 años.</p>'''),
        dict(t='Envejecimiento', enun=r'''<p>Un municipio tiene 1 200 menores de 15 años y 2 100 mayores de 65. Calcula el índice de envejecimiento y explica dos consecuencias.</p>''',
             sol=r'''<p>IE = 2 100 / 1 200 × 100 = <b>175</b>: hay 175 mayores por cada 100 jóvenes, población muy envejecida. Consecuencias: más demanda de servicios sanitarios y de dependencia; riesgo de cierre de escuelas y de despoblación, menor población activa y dinamismo económico.</p>'''),
    ],
    test=[
        dict(q='El ICF de España en 2024 fue de…', o=[
            ('1,10 hijos por mujer', True, 'Muy por debajo del reemplazo.'),
            ('2,1', False, 'Es el nivel de reemplazo.'),
            ('3,5', False, 'Propio de la España de los sesenta.'),
            ('0,5', False, 'No.')]),
        dict(q='Una pirámide con base estrecha y cima ancha es…', o=[
            ('Regresiva', True, 'Envejecida.'),
            ('Progresiva', False, 'Base ancha.'),
            ('Estacionaria', False, 'No.'),
            ('Expansiva', False, 'No.')]),
        dict(q='Crecimiento real =', o=[
            ('Crecimiento natural + saldo migratorio', True, 'Todo el cambio de población.'),
            ('TBN − TBM', False, 'Solo el natural.'),
            ('Inmigrantes − emigrantes', False, 'Solo el saldo.'),
            ('Nacimientos − inmigrantes', False, 'No.')]),
        dict(q='En la transición demográfica, primero baja…', o=[
            ('La mortalidad', True, 'Avances sanitarios.'),
            ('La natalidad', False, 'Baja después.'),
            ('La inmigración', False, 'No.'),
            ('La esperanza de vida', False, 'Sube.')]),
    ],
    trucos=['Las tasas siempre por mil: divide y multiplica por 1 000.', 'Pirámide: forma, entrantes y salientes con su causa, cúspide por sexos, conclusión.', 'Natural + migratorio = real.'],
    errores=['Expresar la TBN en porcentaje.', 'Decir que la cúspide tiene más hombres.', 'Confundir el ICF (hijos por mujer) con la TBN (‰).'],
    videos=[('PmzLGh7qsPk', 'Realizamos el comentario de una pirámide de población', 'Escuela PCE')],
    mas=r'''<p>El <a href="https://www.ine.es/" rel="noopener" target="_blank">INE</a> tiene pirámides de población interactivas por provincias. Compara la de Murcia con la de Zamora u Ourense y explica las diferencias.</p>''',
)
