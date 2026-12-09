from svgs import *
from ._fig import tabla


def figs():
    b = ''
    x0, y0, s = 120, 50, 62
    b += txt(x0 + s, 22, 'Madre Aa', C5, 12.5, 'middle', True) + txt(40, y0 + s + 4, 'Padre Aa', AC, 12.5, 'middle', True)
    gm, gp = ['A', 'a'], ['A', 'a']
    for j, g in enumerate(gm):
        b += txt(x0 + s / 2 + j * s, y0 - 8, g, C5, 14, 'middle', True)
    for i, g in enumerate(gp):
        b += txt(x0 - 14, y0 + s / 2 + 5 + i * s, g, AC, 14, 'middle', True)
    for i in range(2):
        for j in range(2):
            gt = ''.join(sorted(gp[i] + gm[j], key=lambda c: (c.islower(), c)))
            enf = gt == 'aa'
            c = C4 if enf else (C6 if gt == 'AA' else C3)
            b += f'<rect x="{x0 + j * s}" y="{y0 + i * s}" width="{s}" height="{s}" fill="{c}" opacity=".14" stroke="{LN}"/>' + txt(x0 + j * s + s / 2, y0 + i * s + s / 2 + 6, gt, c, 16, 'middle', True)
    b += txt(330, 70, 'AA sano: 1/4', C6, 12, 'start', True) + txt(330, 96, 'Aa portador: 2/4', C3, 12, 'start', True) + txt(330, 122, 'aa enfermo: 1/4', C4, 12, 'start', True)
    b += txt(330, 158, 'Fenotipo: 3 sanos : 1', MU, 11, 'start') + txt(330, 174, 'enfermo (recesivo)', MU, 11, 'start')
    f1 = svg(440, 190, b, 'Cuadro de Punnett de dos portadores Aa de una enfermedad recesiva: un cuarto AA, la mitad Aa y un cuarto aa')
    rows = [('Génicas o puntuales', 'sustitución, inserción, deleción', C4),
            ('Efecto en la proteína', 'silenciosa, errónea, sin sentido, desfase', AC),
            ('Cromosómicas', 'deleción, duplicación, inversión…', C6),
            ('Genómicas', 'número: trisomía 21, poliploidía', C3),
            ('Agentes físicos', 'UV, rayos X y gamma', C5),
            ('Agentes químicos', 'humo del tabaco, análogos de bases', MU)]
    f2 = tabla(rows, x2=170, size=11.5, label='Tipos de mutaciones y agentes mutágenos')
    return [('Dos portadores', f1, 'Dos personas sanas pueden tener un hijo con una enfermedad recesiva si las dos son portadoras.'),
            ('Mutaciones', f2, 'Las mutaciones son la fuente última de variabilidad: la mayoría son neutras o perjudiciales, y unas pocas resultan ventajosas.')]


T = dict(
    n=10, id='mutaciones-herencia', titulo='Mutaciones, cáncer, herencia y evolución', bloque='Genética molecular', saberes=['B2'],
    objetivo='Clasificar las mutaciones y los agentes mutágenos, relacionarlas con el cáncer y la evolución, y resolver problemas de herencia mendeliana y ligada al sexo.',
    flash=[
        'Mutación: cambio en el material genético. Génicas, cromosómicas y genómicas. Espontáneas o inducidas por mutágenos.',
        'Una deleción o inserción de 1 o 2 bases desplaza el marco de lectura y cambia todos los aminoácidos siguientes.',
        'Cáncer: mutaciones en protooncogenes (que pasan a oncogenes) y en genes supresores de tumores (p53).',
        'Mendel: segregación (Aa → A y a en gametos) y transmisión independiente de genes en cromosomas distintos.',
        'Herencia ligada al X: hemofilia y daltonismo; más frecuentes en varones (XᵃY).',
    ],
    cero=[
        'Una mutación es una errata en el ADN. Algunas no cambian nada, otras causan enfermedades y unas pocas resultan útiles.',
        'Recibimos un juego de genes de la madre y otro del padre. Si una enfermedad es recesiva, hace falta heredar la versión defectuosa de los dos.',
        'Las mutaciones dan variedad, y la selección natural elige las que funcionan mejor en cada ambiente: así evolucionan las especies.',
    ],
    fondo=[
        ('Mutaciones y agentes mutágenos', r'''<p>Las <b>mutaciones génicas</b> afectan a uno o pocos nucleótidos. Las <b>sustituciones</b> pueden ser <b>silenciosas</b> (mismo aminoácido, por la degeneración del código), <b>de sentido erróneo</b> (otro aminoácido, como en la anemia falciforme, donde un glutámico pasa a valina en la hemoglobina) o <b>sin sentido</b> (aparece un codón de parada). Las <b>inserciones y deleciones</b> que no son múltiplo de tres provocan un <b>desplazamiento del marco de lectura</b>. Las <b>cromosómicas</b> cambian la estructura de un cromosoma y las <b>genómicas</b> el número (trisomía 21 o síndrome de Down, por una no disyunción en la meiosis; poliploidías, frecuentes en plantas cultivadas como el trigo). Pueden ser <b>espontáneas</b> (errores de la replicación) o <b>inducidas</b> por agentes físicos (UV, rayos X), químicos (componentes del humo del tabaco) o biológicos (virus). Solo las de la línea germinal pasan a la descendencia.</p>'''),
        ('Cáncer y evolución', r'''<p>Un <b>cáncer</b> aparece cuando una célula acumula mutaciones que le permiten dividirse sin control, evitar la muerte celular programada (apoptosis) e invadir otros tejidos (<b>metástasis</b>). Suelen estar afectados los <b>protooncogenes</b>, que estimulan la división y al mutar se convierten en <b>oncogenes</b>, y los <b>genes supresores de tumores</b> como <i>p53</i> o <i>BRCA1</i>, que frenan la división o reparan el ADN. En <b>evolución</b>, las mutaciones y la recombinación meiótica aportan la variabilidad sobre la que actúa la <b>selección natural</b>: un ejemplo actual es la aparición de bacterias resistentes a antibióticos.</p>'''),
        ('Herencia mendeliana y ligada al sexo', r'''<p><b>Gen</b>: fragmento de ADN que lleva una información; <b>alelos</b>: sus distintas versiones; <b>homocigoto</b> (AA, aa) y <b>heterocigoto</b> (Aa); <b>genotipo</b> y <b>fenotipo</b>. Primera ley de Mendel: uniformidad de la F1 al cruzar razas puras. Segunda: <b>segregación</b> de los alelos en los gametos (en la F2, 3:1). Tercera: <b>transmisión independiente</b> de genes situados en cromosomas distintos (9:3:3:1). También hay <b>herencia intermedia</b>, <b>codominancia</b> (grupo AB) y <b>alelos múltiples</b> (grupos ABO). Para saber si un individuo dominante es AA o Aa se hace un <b>cruzamiento prueba</b> con un homocigoto recesivo. En la <b>herencia ligada al sexo</b> el gen está en el cromosoma X: las mujeres XᴬXᵃ son portadoras y los varones, con un solo X, expresan el alelo recesivo (hemofilia, daltonismo).</p>
<p>La <b>fenilcetonuria</b> es una enfermedad autosómica recesiva: falta la enzima que transforma el aminoácido fenilalanina y este se acumula y daña el cerebro. Se detecta en la <b>prueba del talón</b> que se hace a todos los recién nacidos; con una dieta pobre en fenilalanina los niños se desarrollan con normalidad.</p>'''),
    ],
    reel='b-t10-herencia', sim=('punnett', 'Cuadro de Punnett', 'Elige el tipo de herencia y el genotipo del padre y de la madre: el simulador dibuja el cuadro de Punnett y calcula la probabilidad de cada genotipo y fenotipo en los hijos.'),
    ejemplos=[
        dict(t='Problema', enun=r'''<p>Una pareja sana tiene un hijo con fenilcetonuria (recesiva, alelo f). ¿Cuáles son los genotipos de los padres? ¿Qué probabilidad hay de que su próximo hijo esté sano? ¿Y de que sea portador?</p>''',
             sol=r'''<p>El hijo es <b>ff</b>, así que cada progenitor le ha dado un alelo f; como están sanos, ambos son <b>Ff</b>. Cruce Ff × Ff: 1/4 FF, 1/2 Ff, 1/4 ff. Probabilidad de hijo sano: <b>3/4</b>. Probabilidad de portador: <b>1/2</b> del total (si ya se sabe que está sano, 2/3).</p>'''),
        dict(t='Problema', enun=r'''<p>Una mujer de visión normal cuyo padre era daltónico tiene hijos con un hombre de visión normal. ¿Qué probabilidad hay de que un hijo varón sea daltónico? ¿Y una hija?</p>''',
             sol=r'''<p>La mujer recibió de su padre un Xᵈ: es <b>XᴰXᵈ</b> (portadora). El hombre es <b>XᴰY</b>. Los hijos varones reciben la Y del padre y un X de la madre: <b>1/2</b> serán daltónicos. Las hijas reciben el Xᴰ del padre: ninguna será daltónica (<b>0</b>), aunque la mitad serán portadoras.</p>'''),
        dict(t='Interpreta', enun=r'''<p>Un ARNm normal es AUG-GCA-UUU-GGA-UAA. En una mutación se pierde la primera U del tercer codón. ¿Qué tipo de mutación es y qué efecto tiene?</p>''',
             sol=r'''<p>Es una <b>deleción</b> de un nucleótido. Desde ese punto se desplaza el <b>marco de lectura</b>: AUG-GCA-UUG-GAU-AA… Los aminoácidos cambian a partir del tercer codón (Leu, Asp…) y desaparece el codón de parada original; la proteína resultante será probablemente no funcional.</p>'''),
    ],
    test=[
        dict(q='Una mutación silenciosa…', o=[
            ('Cambia un codón pero no el aminoácido', True, 'Por la degeneración del código.'),
            ('Introduce un codón de parada', False, 'Esa es sin sentido.'),
            ('Desplaza el marco de lectura', False, 'Eso lo hacen inserciones o deleciones.'),
            ('Cambia el número de cromosomas', False, 'Esa es genómica.')]),
        dict(q='El síndrome de Down es una mutación…', o=[
            ('Genómica (trisomía 21)', True, 'Un cromosoma 21 de más.'),
            ('Génica', False, 'No.'),
            ('Cromosómica estructural', False, 'Cambia el número, no la estructura.'),
            ('Silenciosa', False, 'No.')]),
        dict(q='En la F2 de un cruce Aa × Aa con dominancia completa, la proporción de fenotipos es…', o=[
            ('3 : 1', True, 'Segunda ley de Mendel.'),
            ('1 : 2 : 1', False, 'Esa es la de genotipos.'),
            ('9 : 3 : 3 : 1', False, 'Eso es con dos genes.'),
            ('1 : 1', False, 'Eso es un cruzamiento prueba Aa × aa.')]),
        dict(q='Un gen supresor de tumores…', o=[
            ('Frena la división celular o repara el ADN', True, 'Como p53.'),
            ('Estimula la división', False, 'Eso hacen los protooncogenes.'),
            ('Es siempre un oncogén', False, 'No.'),
            ('Solo existe en bacterias', False, 'No.')]),
    ],
    trucos=['Hijo enfermo de padres sanos → recesiva y padres heterocigotos.', 'Ligada al X: el varón hereda el X de la madre.', 'Escribe los gametos antes de hacer el cuadro.'],
    errores=['Dar probabilidades sin decir si son sobre el total o sobre los sanos.', 'Poner alelos en el cromosoma Y en la herencia ligada al X.', 'Pensar que todas las mutaciones son perjudiciales.'],
    videos=[('nNu34WSMZ9U', 'Mutaciones', 'La Profe Joha')],
    mas=r'''<p>La <a href="https://www.fecyt.es/" rel="noopener" target="_blank">Fundación Española para la Ciencia y la Tecnología (FECYT)</a> publica materiales divulgativos sobre genética y medicina. Busca información sobre la prueba del talón y qué enfermedades detecta.</p>''',
)
