from svgs import *
from ._fig import tabla, caja


def arbol():
    b = arrow_defs()
    b += caja(150, 6, 170, 42, 'Población total', [], MU)
    b += caja(20, 76, 170, 42, 'Menores de 16', [], MU, op=.05)
    b += caja(280, 76, 180, 42, '16 años o más', [], AC)
    b += caja(200, 146, 120, 42, 'Activos', [], C6)
    b += caja(360, 146, 120, 42, 'Inactivos', ['estudian, jubilados…'], C3)
    b += caja(150, 216, 110, 42, 'Ocupados', [], C2)
    b += caja(280, 216, 110, 42, 'Parados', ['buscan empleo'], C4)
    for x1, y1, x2, y2 in ((235, 48, 105, 74), (235, 48, 370, 74), (370, 118, 260, 144), (370, 118, 420, 144), (260, 188, 205, 214), (260, 188, 335, 214)):
        b += line(x1, y1, x2, y2, MU, 1.4, arrow=True)
    return svg(490, 266, b, 'Clasificación de la población')


def figs():
    rows = [('Tasa de actividad', 'activos / población de 16 y más × 100', C6), ('Tasa de paro', 'parados / activos × 100', C4), ('Tasa de empleo', 'ocupados / población de 16 y más × 100', C2),
            ('Paro friccional', 'tiempo entre un empleo y otro', AC), ('Paro estructural', 'desajuste entre lo que se pide y lo que se sabe', C3),
            ('Paro cíclico', 'por las recesiones', C5), ('Paro estacional', 'campañas agrícolas, turismo de verano', MU)]
    return [('Población y empleo', arbol(), 'Para estar parado hay que no tener empleo, estar disponible y buscarlo activamente. Quien no busca es inactivo.'),
            ('Tasas y tipos de paro', tabla(rows, x2=150, size=12, label='Tasas y tipos de paro'), 'En España estas tasas se estiman cada trimestre con la Encuesta de Población Activa (EPA) del INE.')]


T = dict(
    n=8, id='trabajo', titulo='El mercado de trabajo y el desempleo', bloque='La macroeconomía', saberes=['C2'],
    objetivo='Clasificar a la población según su relación con la actividad económica, calcular las tasas de actividad, empleo y paro, distinguir los tipos de desempleo y sus causas y valorar las políticas de empleo.',
    flash=[
        'Activos = ocupados + parados. Inactivos: ni trabajan ni buscan empleo.',
        'Tasa de paro = parados / activos × 100 (no entre la población total).',
        'Tasa de actividad = activos / población de 16 o más años × 100.',
        'Tipos de paro: friccional, estructural, cíclico y estacional.',
        'Políticas: activas (formación, orientación, incentivos a la contratación) y pasivas (prestaciones).',
    ],
    cero=[
        'El trabajo también se compra y se vende: las empresas lo demandan y las personas lo ofrecen.',
        'Estar en paro significa querer trabajar, buscar empleo y no encontrarlo.',
        'El paro es uno de los problemas económicos que más preocupan, por su coste humano.',
    ],
    fondo=[
        ('Oferta y demanda de trabajo', r'''<p>En el mercado de trabajo las <b>empresas demandan</b> trabajo y las <b>personas lo ofrecen</b>; el «precio» es el salario. La demanda de trabajo depende de cuánto se venda (es una demanda derivada) y de la productividad; la oferta, de la población, la edad de jubilación, la incorporación de las mujeres, la inmigración y los salarios. Es un mercado especial: hay leyes (Estatuto de los Trabajadores), convenios colectivos que negocian sindicatos y patronal, y un <b>salario mínimo interprofesional</b> que fija el Gobierno.</p>'''),
        ('Cómo se mide', r'''<p>La <b>población en edad de trabajar</b> es la de 16 años o más. Dentro de ella, los <b>activos</b> son los que trabajan (<b>ocupados</b>) o buscan activamente empleo y están disponibles (<b>parados</b>); los <b>inactivos</b> no hacen ninguna de las dos cosas (estudiantes, personas jubiladas, quienes se dedican a las tareas del hogar sin buscar empleo). La <b>Encuesta de Población Activa</b> (EPA), que hace el INE cada trimestre, estima las tasas de actividad, empleo y paro. El <b>paro registrado</b> en los servicios públicos de empleo es otra medida distinta y no siempre coincide.</p>
<div class="box trap"><b>Cuidado</b> Si un parado se desanima y deja de buscar, pasa a inactivo: la tasa de paro baja aunque nadie haya encontrado trabajo.</div>'''),
        ('Tipos y causas del paro', r'''<p>El paro <b>friccional</b> es el tiempo normal de búsqueda entre empleos; es inevitable y, en parte, sano. El <b>estructural</b> aparece cuando lo que saben hacer los trabajadores no coincide con lo que piden las empresas (cambio tecnológico, sectores en declive) o cuando hay rigideces; es el más difícil de resolver. El <b>cíclico</b> crece en las recesiones y baja en las expansiones. El <b>estacional</b> depende de la época del año: en la Región de Murcia lo marcan las campañas agrícolas y el turismo de verano en la costa. El paro tiene costes económicos (producción perdida, prestaciones) y personales (ingresos, autoestima, salud).</p>'''),
        ('Políticas de empleo', r'''<p>Las <b>políticas pasivas</b> protegen a quien pierde el empleo con la <b>prestación por desempleo</b> y subsidios. Las <b>políticas activas</b> buscan que la gente encuentre trabajo: formación profesional y recualificación, orientación, bonificaciones a la contratación, apoyo al emprendimiento. La educación es la mejor protección individual: las tasas de paro suelen ser mucho más bajas entre quienes tienen más formación. También importan la calidad del empleo (temporalidad, parcialidad no deseada) y la igualdad de oportunidades entre hombres y mujeres.</p>'''),
    ],
    reel='eco1-t8-trabajo', sim=('epa', 'Calculadora de la EPA', 'Ajusta ocupados, parados e inactivos de una región imaginaria: calcula las tasas y mira qué pasa con la tasa de paro si parados desanimados dejan de buscar.'),
    ejemplos=[
        dict(t='Calcular tasas', enun=r'''<p>En una comarca hay 100 000 personas de 16 o más años: 52 000 ocupadas, 8000 paradas y el resto inactivas. Calcula las tasas.</p>''',
             sol=r'''<p>Activos = 60 000. Tasa de actividad = 60 000 / 100 000 = <b>60 %</b>. Tasa de paro = 8000 / 60 000 = <b>13,3 %</b>. Tasa de empleo = 52 000 / 100 000 = <b>52 %</b>.</p>'''),
        dict(t='Desanimados', enun=r'''<p>En esa comarca, 2000 parados dejan de buscar empleo. ¿Qué pasa con la tasa de paro?</p>''',
             sol=r'''<p>Parados = 6000; activos = 58 000. Tasa de paro = 6000 / 58 000 = <b>10,3 %</b>. Baja tres puntos sin que se haya creado ningún empleo: por eso conviene mirar también la tasa de empleo, que sigue en el 52 %.</p>'''),
        dict(t='Clasificar', enun=r'''<p>Clasifica: a) Ana, 17 años, estudia Bachillerato; b) Juan, 45 años, despedido, envía currículos cada semana; c) Marta, trabaja 15 h semanales en una tienda; d) Luis, 30 años, no trabaja ni busca.</p>''',
             sol=r'''<p>a) <b>Inactiva</b> (estudia, no busca). b) <b>Parado</b>. c) <b>Ocupada</b>, aunque sea a tiempo parcial. d) <b>Inactivo</b>.</p>'''),
    ],
    test=[
        dict(q='La tasa de paro se calcula dividiendo los parados entre…', o=[
            ('Los activos', True, 'Ocupados + parados.'),
            ('La población total', False, 'No.'),
            ('La población de 16 o más', False, 'Eso daría otra tasa.'),
            ('Los ocupados', False, 'No.')]),
        dict(q='Un estudiante universitario que no busca empleo es…', o=[
            ('Inactivo', True, 'No trabaja ni busca.'),
            ('Parado', False, 'Tendría que buscar.'),
            ('Ocupado', False, 'No.'),
            ('Activo', False, 'No.')]),
        dict(q='El paro de camareros en invierno en una zona de playa es…', o=[
            ('Estacional', True, 'Depende de la época del año.'),
            ('Estructural', False, 'No.'),
            ('Friccional', False, 'No exactamente.'),
            ('Cíclico', False, 'No depende de la recesión.')]),
        dict(q='Un curso de recualificación para parados es una política…', o=[
            ('Activa', True, 'Busca que encuentren empleo.'),
            ('Pasiva', False, 'Eso son las prestaciones.'),
            ('Monetaria', False, 'No.'),
            ('Comercial', False, 'No.')]),
    ],
    trucos=['Dibuja el árbol de la población antes de calcular.', 'Comprueba que ocupados + parados + inactivos = población de 16 o más.', 'Mira juntas la tasa de paro y la de empleo.'],
    errores=['Dividir los parados entre la población total.', 'Considerar parado a quien no busca empleo.', 'Pensar que todo el paro se debe a las crisis.'],
    videos=[('6lXfSzYRah0', 'Problema de tasas de actividad, empleo y paro', 'Economia con Inma')],
    mas=r'''<p>Busca en el <a href="https://www.ine.es/" rel="noopener" target="_blank">INE</a> la última EPA y compara la tasa de paro de la Región de Murcia con la de España, y la de menores de 25 años con la total. ¿Qué conclusiones sacas?</p>''',
)
