import math
from svgs import *
from ._fig import caja


def fpp():
    P = Plot(380, 280, (0, 9), (0, 11), 40)
    P.axes([2, 4, 6, 8], [2, 4, 6, 8, 10], 'alimentos', 'bienes industriales')
    f = lambda x: 10 * math.sqrt(max(0, 1 - (x / 8) ** 2))
    P.curve(f, 0, 8, AC, 3)
    P.dot(3, 4, C4, 5, 'A ineficiente', 8, 4)
    P.dot(5, f(5), C6, 5, 'B eficiente', -8, 18, 'end')
    P.dot(7, 8, C3, 5, 'C inalcanzable', 8, -8)
    return P.render('Frontera de posibilidades de producción')


def flujo_circular():
    b = arrow_defs()
    b += caja(20, 80, 120, 60, 'Familias', ['consumen, ofrecen', 'trabajo y capital'], C2)
    b += caja(320, 80, 120, 60, 'Empresas', ['producen, pagan', 'rentas'], AC)
    b += line(140, 96, 318, 96, C4, 1.8, arrow=True) + txt(230, 90, 'gasto en consumo (€)', C4, 11)
    b += line(320, 124, 142, 124, C6, 1.8, arrow=True) + txt(230, 140, 'salarios, intereses, rentas (€)', C6, 11)
    b += f'<path d="M80,80 C80,20 380,20 380,78" fill="none" stroke="{C3}" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#ard)"/>' + txt(230, 26, 'trabajo y capital (factores)', C3, 11)
    b += f'<path d="M380,140 C380,200 80,200 80,142" fill="none" stroke="{C5}" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#are)"/>' + txt(230, 202, 'bienes y servicios', C5, 11)
    return svg(460, 214, b, 'Flujo circular de la renta')


def figs():
    return [('Frontera de posibilidades de producción', fpp(), 'Moverse por la curva de B hacia más alimentos exige renunciar a bienes industriales: ese es el coste de oportunidad. La curva es cóncava porque los recursos no sirven igual para todo.'),
            ('Flujo circular de la renta', flujo_circular(), 'Las flechas continuas son flujos de dinero; las discontinuas, flujos reales. Lo que gasta una familia es ingreso para una empresa, y al revés.')]


T = dict(
    n=1, id='escasez', titulo='Escasez, elección y sistemas económicos', bloque='Las decisiones económicas', saberes=['A1'],
    objetivo='Explicar por qué la escasez obliga a elegir, calcular el coste de oportunidad, interpretar la frontera de posibilidades de producción, describir los agentes y el flujo circular de la renta y comparar los sistemas económicos.',
    flash=[
        'Escasez: necesidades ilimitadas, recursos limitados → hay que elegir.',
        'Coste de oportunidad: el valor de la mejor alternativa a la que se renuncia.',
        'FPP: combinaciones máximas que se pueden producir con los recursos y la tecnología; dentro, ineficiencia; fuera, inalcanzable.',
        'Agentes: familias, empresas y sector público (y el sector exterior).',
        'Preguntas básicas: qué, cómo y para quién producir. Mercado, planificación o economía mixta.',
    ],
    cero=[
        'La economía estudia cómo repartimos recursos que no alcanzan para todo lo que queremos.',
        'Cada decisión tiene un precio oculto: aquello a lo que renuncias.',
        'Cada sociedad organiza de una manera distinta qué se produce y quién se lo lleva.',
    ],
    fondo=[
        ('Escasez y coste de oportunidad', r'''<p>Las <b>necesidades</b> humanas son muchas y crecientes, pero los <b>recursos</b> (tierra, trabajo, capital, capacidad empresarial) son limitados: esa es la <b>escasez</b>, el problema central de la economía. Como no se puede tener todo, hay que <b>elegir</b>, y cada elección tiene un <b>coste de oportunidad</b>: el valor de la mejor alternativa sacrificada. Si un sábado eliges trabajar en una heladería de La Manga en lugar de estudiar, el coste de oportunidad del dinero ganado son las horas de estudio; si eliges estudiar, el coste es el sueldo que no cobras. El coste de oportunidad no siempre se mide en euros.</p>'''),
        ('La frontera de posibilidades de producción', r'''<p>Es un modelo sencillo: una economía produce solo dos bienes con sus recursos y su tecnología. La <b>FPP</b> une las combinaciones máximas que puede obtener usando todos los recursos de forma eficiente. Un punto <b>dentro</b> indica recursos desaprovechados (paro, fábricas paradas); un punto <b>en</b> la frontera es eficiente; un punto <b>fuera</b> es inalcanzable hoy. La pendiente mide el coste de oportunidad, que suele ser <b>creciente</b>: los primeros recursos que se pasan de un bien a otro son los más adecuados, los siguientes rinden menos, y por eso la curva es cóncava. La frontera se <b>desplaza hacia fuera</b> con más recursos o mejor tecnología: eso es el crecimiento económico.</p>
<div class="box trap"><b>Cuidado</b> El coste de oportunidad se calcula en unidades del otro bien: lo que se deja de producir de Y por cada unidad más de X.</div>'''),
        ('Agentes y flujo circular', r'''<p>Las <b>familias</b> poseen los factores de producción, los venden a las empresas a cambio de rentas (salarios, intereses, alquileres, beneficios) y consumen. Las <b>empresas</b> combinan factores para producir bienes y servicios. El <b>sector público</b> cobra impuestos, presta servicios (sanidad, educación) y redistribuye. Con el <b>sector exterior</b> se compra y se vende a otros países. El <b>flujo circular de la renta</b> representa estos intercambios: un flujo real (factores, bienes) en un sentido y un flujo monetario (rentas, gasto) en el contrario, a través del mercado de bienes y del de factores.</p>'''),
        ('Sistemas económicos', r'''<p>Toda sociedad responde a tres preguntas: <b>qué</b> producir, <b>cómo</b> producirlo y <b>para quién</b>. En la <b>economía de mercado</b> lo deciden la oferta y la demanda a través de los precios, con propiedad privada: es eficiente e innovadora, pero puede generar desigualdad y fallos (contaminación, crisis). En la <b>economía planificada</b> decide el Estado, dueño de los medios de producción: puede asegurar mínimos, pero tiende a la ineficiencia y a la escasez de bienes, y limita libertades. Hoy casi todos los países tienen <b>economías mixtas</b>, con mercados y un sector público que corrige y redistribuye, en distinto grado; la Constitución española reconoce la libertad de empresa en el marco de la economía de mercado.</p>'''),
    ],
    reel='eco1-t1-escasez', sim=('fpp', 'Frontera de posibilidades de producción', 'Elige un punto y mejora la tecnología: comprueba si es eficiente, ineficiente o inalcanzable y calcula el coste de oportunidad de producir una unidad más.'),
    ejemplos=[
        dict(t='Coste de oportunidad', enun=r'''<p>Lucía puede trabajar el sábado 6 horas a 8 €/h o ir a una excursión cuya entrada cuesta 15 €. ¿Cuál es el coste de oportunidad de la excursión?</p>''',
             sol=r'''<p>Renuncia a 6 · 8 = 48 € de sueldo y además paga 15 €. Coste de oportunidad de la excursión = <b>63 €</b>. Si la valora en más que eso, ir es una buena decisión.</p>'''),
        dict(t='Tabla de una FPP', enun=r'''<p>Una economía puede producir (alimentos, máquinas): A (0, 20), B (10, 18), C (20, 13), D (30, 0). Calcula el coste de oportunidad de cada tramo.</p>''',
             sol=r'''<p>De A a B: 10 alimentos más cuestan 2 máquinas → <b>0,2</b> máquinas por alimento. De B a C: 5 máquinas por 10 → <b>0,5</b>. De C a D: 13 por 10 → <b>1,3</b>. El coste es creciente: la FPP es cóncava.</p>'''),
        dict(t='Interpretar puntos', enun=r'''<p>En esa economía se producen 10 alimentos y 12 máquinas. ¿Qué indica? ¿Y 25 alimentos y 15 máquinas?</p>''',
             sol=r'''<p>(10, 12): con 10 alimentos se podrían hacer 18 máquinas → punto <b>interior</b>, hay recursos ociosos (por ejemplo, paro). (25, 15): con 20 alimentos solo se llega a 13 máquinas, y con más alimentos aún menos → <b>inalcanzable</b> con la tecnología actual.</p>'''),
    ],
    test=[
        dict(q='El coste de oportunidad de una decisión es…', o=[
            ('El valor de la mejor alternativa a la que se renuncia', True, 'No solo el precio pagado.'),
            ('El precio en euros', False, 'Puede ser parte, pero no todo.'),
            ('La suma de todas las alternativas', False, 'Solo la mejor.'),
            ('Lo que se gana', False, 'No.')]),
        dict(q='Un punto dentro de la FPP indica…', o=[
            ('Recursos desaprovechados', True, 'Ineficiencia: por ejemplo, paro.'),
            ('Una producción imposible', False, 'Eso es fuera.'),
            ('Crecimiento económico', False, 'Eso desplaza la FPP.'),
            ('Máxima eficiencia', False, 'Eso es sobre la curva.')]),
        dict(q='Una mejora tecnológica hace que la FPP…', o=[
            ('Se desplace hacia fuera', True, 'Se puede producir más.'),
            ('Se desplace hacia dentro', False, 'Eso sería una catástrofe.'),
            ('No cambie', False, 'Cambia.'),
            ('Se vuelva recta', False, 'No.')]),
        dict(q='En una economía planificada, qué y cuánto se produce lo decide…', o=[
            ('El Estado', True, 'Mediante planes.'),
            ('El mercado', False, 'Eso es economía de mercado.'),
            ('Cada familia', False, 'No.'),
            ('Las empresas privadas', False, 'No.')]),
    ],
    trucos=['Coste de oportunidad en una FPP = lo que baja Y / lo que sube X.', 'Pregunta siempre: ¿y si no hubiera elegido esto, qué habría hecho?', 'Dentro, sobre, fuera: ineficiente, eficiente, inalcanzable.'],
    errores=['Contar como coste de oportunidad todas las alternativas, en vez de solo la mejor.', 'Pensar que un punto interior es imposible.', 'Olvidar los costes que no son dinero (tiempo, ocio).'],
    videos=[('2Kb4ufBcrkI', 'La frontera de posibilidades de producción (Economía 1.º Bachillerato)', 'Novaschool Online')],
    mas=r'''<p>Piensa en tu última semana: anota tres decisiones (qué estudiar, cómo gastar la paga, qué hacer el domingo) y escribe para cada una su coste de oportunidad. ¿Alguna cambiaría ahora que lo ves escrito?</p>''',
)
