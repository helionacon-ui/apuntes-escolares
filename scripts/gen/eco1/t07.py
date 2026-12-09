import math
from svgs import *
from ._fig import tabla


def ciclo():
    P = Plot(420, 250, (0, 12), (0, 12), 36)
    P.axes([], [], 'tiempo', 'PIB real')
    P.curve(lambda t: 3 + .55 * t, 0, 12, MU, 2, dash='6 4')
    P.curve(lambda t: 3 + .55 * t + 1.3 * math.sin(t * 1.15), 0, 12, C6, 3)
    for t, n, c in ((1.37, 'auge', C6), (4.1, 'recesión', C4), (6.83, 'auge', C6), (9.6, 'depresión', C4)):
        P.label(t, 3 + .55 * t + 1.3 * math.sin(t * 1.15) + (1.2 if c == C6 else -1), n, c, 12, 'middle', True)
    P.label(11.8, 8.4, 'tendencia', MU, 11.5, 'end')
    return P.render('Ciclo económico')


def figs():
    rows = [('Por el gasto', 'PIB = C + I + G + (X − M)', AC), ('Por la producción', 'suma de los valores añadidos', C2), ('Por la renta', 'salarios + rentas del capital + impuestos netos', C3),
            ('Nominal y real', 'PIB real = PIB nominal / deflactor × 100', C4), ('Per cápita', 'PIB / población', C5), ('Tasa de crecimiento', '(PIB real₂ − PIB real₁) / PIB real₁ × 100', C6)]
    return [('El PIB', tabla(rows, x2=150, size=12, label='Cálculo del PIB'), 'Los tres enfoques dan el mismo resultado: lo que se produce se vende (gasto) y se reparte en rentas.'),
            ('Ciclo económico', ciclo(), 'El PIB real crece a largo plazo (tendencia) pero con fases de expansión y de contracción. Dos trimestres seguidos de caída del PIB suelen llamarse recesión.')]


T = dict(
    n=7, id='pib', titulo='Producción y renta: PIB, crecimiento y desarrollo', bloque='La macroeconomía', saberes=['C1'],
    objetivo='Definir y calcular el PIB por los tres enfoques, distinguir PIB nominal y real, per cápita y su tasa de crecimiento, explicar el ciclo económico y valorar las limitaciones del PIB frente a indicadores de desarrollo como el IDH.',
    flash=[
        'PIB: valor de mercado de los bienes y servicios finales producidos en un país en un periodo.',
        'PIB = C + I + G + X − M (consumo, inversión, gasto público, exportaciones netas).',
        'PIB real: a precios constantes; quita el efecto de la subida de precios.',
        'Crecimiento: tasa de variación del PIB real. Ciclo: expansión, auge, recesión, depresión.',
        'Desarrollo: más que renta; el IDH combina salud, educación e ingresos.',
    ],
    cero=[
        'Para saber si un país va bien, se mide todo lo que produce en un año.',
        'Esa cifra es el producto interior bruto, el famoso PIB.',
        'Pero producir más no lo es todo: también importa cómo se vive.',
    ],
    fondo=[
        ('Qué mide el PIB', r'''<p>El <b>producto interior bruto</b> es el valor, a precios de mercado, de todos los bienes y servicios <b>finales</b> producidos dentro de un país durante un periodo (un trimestre o un año). Solo se cuentan los finales para no sumar dos veces: si se suma el pan, no se suma también la harina con la que se hizo. Equivale a sumar los <b>valores añadidos</b> de cada fase. Es «interior» porque cuenta lo producido dentro del territorio, sea quien sea el dueño; el <b>producto nacional</b> cuenta lo producido por los residentes, estén donde estén. En España lo calcula el Instituto Nacional de Estadística (INE), y también por comunidades autónomas.</p>'''),
        ('Los tres enfoques', r'''<p>Por el <b>gasto</b>: PIB = C (consumo de las familias) + I (inversión de las empresas en maquinaria, edificios, existencias) + G (gasto público en bienes y servicios) + X − M (exportaciones menos importaciones). Por la <b>producción</b>: suma de valores añadidos de agricultura, industria, construcción y servicios. Por la <b>renta</b>: suma de las remuneraciones de los asalariados, los beneficios y rentas del capital, y los impuestos netos sobre la producción. Los tres dan el mismo número, porque todo lo producido se compra y su valor se reparte como rentas.</p>'''),
        ('Nominal, real y per cápita', r'''<p>El <b>PIB nominal</b> se calcula con los precios de cada año; si sube, puede ser porque se produce más o solo porque los precios subieron. El <b>PIB real</b> usa los precios de un año base y refleja solo el aumento de producción: PIB real = PIB nominal / deflactor × 100. La <b>tasa de crecimiento</b> se calcula con el PIB real. El <b>PIB per cápita</b> divide entre la población y sirve para comparar niveles de vida entre países o regiones de distinto tamaño.</p>
<div class="box trap"><b>Cuidado</b> Si el PIB nominal sube un 5 % y los precios un 3 %, el crecimiento real es aproximadamente del 2 %, no del 5 %.</div>'''),
        ('Ciclo, crecimiento y desarrollo', r'''<p>La economía no crece en línea recta: alterna <b>expansiones</b> (crece la producción, baja el paro) y <b>contracciones</b> (recesión). A largo plazo, el crecimiento depende de la cantidad de factores y, sobre todo, de la <b>productividad</b>: capital, educación, tecnología e instituciones. Pero el PIB tiene <b>limitaciones</b>: no cuenta el trabajo doméstico ni el voluntariado, ni la economía sumergida, no dice cómo se reparte la renta, ni descuenta la contaminación o el agotamiento de recursos. Por eso se usan también indicadores de <b>desarrollo</b>, como el <b>Índice de Desarrollo Humano</b> de Naciones Unidas (esperanza de vida, educación y renta) y medidas de desigualdad y sostenibilidad.</p>'''),
    ],
    reel='eco1-t7-pib', sim=('pib', 'Del PIB nominal al real', 'Introduce el PIB nominal y el deflactor de dos años y la población: obtén el PIB real, el per cápita y el crecimiento real.'),
    ejemplos=[
        dict(t='Por el gasto', enun=r'''<p>Una economía tiene C = 600, I = 200, G = 250, X = 300 y M = 280 (miles de millones de €). Calcula el PIB y el peso del sector exterior.</p>''',
             sol=r'''<p>PIB = 600 + 200 + 250 + (300 − 280) = <b>1070</b>. Exportaciones netas = 20, un 1,9 % del PIB. El consumo es el 56 %.</p>'''),
        dict(t='Valor añadido', enun=r'''<p>Un agricultor del Campo de Cartagena vende lechugas a una cooperativa por 1000 €; la cooperativa las lava y envasa y las vende a un supermercado por 1800 €; el supermercado las vende a los consumidores por 2600 €. ¿Cuánto suman al PIB?</p>''',
             sol=r'''<p>Valores añadidos: 1000 + 800 + 800 = <b>2600 €</b>, igual que el precio del bien final. Sumar 1000 + 1800 + 2600 sería contar varias veces lo mismo.</p>'''),
        dict(t='Crecimiento real', enun=r'''<p>PIB nominal: año 1, 1000; año 2, 1080. Deflactor: año 1, 100; año 2, 104. ¿Cuánto creció la economía en términos reales?</p>''',
             sol=r'''<p>PIB real año 2 = 1080 / 1,04 = 1038,5. Crecimiento real = (1038,5 − 1000) / 1000 = <b>3,85 %</b>; el resto del 8 % nominal fue subida de precios.</p>'''),
    ],
    test=[
        dict(q='El PIB por el método del gasto es…', o=[
            ('C + I + G + X − M', True, 'Gasto en bienes finales.'),
            ('C + I + G + X + M', False, 'Las importaciones se restan.'),
            ('Salarios + beneficios', False, 'Eso es parte del enfoque de la renta.'),
            ('Exportaciones − importaciones', False, 'Solo es una parte.')]),
        dict(q='¿Por qué no se suma el valor de la harina al del pan?', o=[
            ('Para no contar dos veces lo mismo', True, 'La harina es un bien intermedio.'),
            ('Porque la harina no tiene valor', False, 'Sí lo tiene.'),
            ('Porque la harina se importa', False, 'No.'),
            ('Por error estadístico', False, 'Es intencionado.')]),
        dict(q='El PIB real…', o=[
            ('Elimina el efecto de la subida de precios', True, 'Usa precios constantes.'),
            ('Incluye la inflación', False, 'Eso es el nominal.'),
            ('Es el PIB por habitante', False, 'Eso es per cápita.'),
            ('Siempre es mayor que el nominal', False, 'Depende del año base.')]),
        dict(q='¿Qué NO recoge el PIB?', o=[
            ('El trabajo doméstico no pagado', True, 'No pasa por el mercado.'),
            ('Las exportaciones', False, 'Sí.'),
            ('El gasto público', False, 'Sí.'),
            ('La inversión', False, 'Sí.')]),
    ],
    trucos=['Para crecer «de verdad», divide el nominal entre el deflactor antes de comparar.', 'Bienes intermedios fuera; solo finales o valores añadidos.', 'Compara países con el PIB per cápita, no con el total.'],
    errores=['Sumar las importaciones en vez de restarlas.', 'Calcular el crecimiento con el PIB nominal.', 'Pensar que más PIB significa necesariamente más bienestar para todos.'],
    videos=[('qKwc90Xo2Ic', 'PIB real, PIB nominal y deflactor: ejercicio resuelto', 'Economia con Inma')],
    mas=r'''<p>El <a href="https://www.ine.es/" rel="noopener" target="_blank">INE</a> publica la Contabilidad Regional de España: busca el PIB per cápita de la Región de Murcia y compáralo con la media española y con la comunidad con el valor más alto.</p>''',
)
