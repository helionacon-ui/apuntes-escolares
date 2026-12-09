from svgs import *
from ._fig import tabla


def figs():
    b = arrow_defs()
    cajas = [('ADN', 40, C4), ('ARN', 210, AC), ('Proteína', 380, C6)]
    for n, x, c in cajas:
        b += f'<rect x="{x - 40}" y="70" width="80" height="40" rx="10" fill="{c}" opacity=".15" stroke="{c}" stroke-width="2"/>' + txt(x, 95, n, c, 14, 'middle', True)
    b += line(80, 90, 168, 90, FG, 2.5, arrow=True) + txt(125, 82, 'transcripción', FG, 11, 'middle', True) + txt(125, 124, 'ARN polimerasa', MU, 10)
    b += line(250, 90, 338, 90, FG, 2.5, arrow=True) + txt(295, 82, 'traducción', FG, 11, 'middle', True) + txt(295, 124, 'ribosomas, ARNt', MU, 10)
    b += f'<path d="M20,70 C0,20 80,20 60,68" fill="none" stroke="{C4}" stroke-width="2" marker-end="url(#arb)"/>' + txt(40, 22, 'replicación', C4, 11, 'middle', True)
    b += f'<path d="M180,112 C150,170 100,170 70,114" fill="none" stroke="{C3}" stroke-width="2" stroke-dasharray="5 4" marker-end="url(#ard)"/>' + txt(125, 172, 'transcripción inversa (retrovirus)', C3, 10.5, 'middle', True)
    b += txt(210, 34, 'Núcleo (eucariotas) → citoplasma', MU, 11)
    f1 = svg(440, 186, b, 'Dogma central de la biología molecular: el ADN se replica, se transcribe a ARN y el ARN se traduce a proteína; los retrovirus hacen transcripción inversa')
    rows = [('Helicasa', 'abre la doble hélice (rompe puentes de H)', C4),
            ('Topoisomerasas', 'eliminan las tensiones del superenrollamiento', MU),
            ('Primasa', 'pone un cebador de ARN', C3),
            ('ADN polimerasa III', 'alarga 5′→3′ (bacterias); necesita cebador', AC),
            ('ADN polimerasa I', 'quita cebadores y rellena con ADN', C6),
            ('Ligasa', 'une los fragmentos de Okazaki', C5)]
    f2 = tabla(rows, x2=150, size=11.5, label='Enzimas de la replicación del ADN en bacterias')
    return [('El flujo de la información', f1, 'La información va del ADN a las proteínas; los retrovirus, como el VIH, copian su ARN en ADN.'),
            ('Las enzimas de la replicación', f2, 'La cadena adelantada se copia de forma continua; la retardada, en fragmentos de Okazaki.')]


T = dict(
    n=9, id='expresion', titulo='Replicación, transcripción, traducción y código genético', bloque='Genética molecular', saberes=['B1'],
    objetivo='Explicar la replicación semiconservativa del ADN, la transcripción y la maduración del ARN, la traducción, las características del código genético y la regulación de la expresión génica.',
    flash=[
        'Replicación semiconservativa (Meselson y Stahl, 1958): cada ADN hijo tiene una cadena vieja y una nueva.',
        'Las polimerasas solo alargan en sentido 5′→3′: cadena continua y cadena retardada (fragmentos de Okazaki).',
        'Transcripción: la ARN polimerasa lee la cadena molde 3′→5′ y fabrica ARN 5′→3′; en eucariotas, maduración (caperuza, cola poli-A, corte de intrones).',
        'Traducción: iniciación (AUG, metionina), elongación y terminación (UAA, UAG, UGA) en el ribosoma.',
        'Código genético: tripletes, universal, degenerado, sin solapamiento y sin comas. 64 codones, 61 con sentido.',
    ],
    cero=[
        'Antes de dividirse, la célula copia su ADN abriendo la cremallera y usando cada mitad como molde.',
        'Para fabricar una proteína, primero copia el gen en ARN (transcripción) y después un ribosoma lee ese ARN de tres en tres letras (traducción).',
        'Cada trío de letras, un codón, equivale a un aminoácido. El diccionario que los relaciona es el código genético.',
    ],
    fondo=[
        ('Replicación', r'''<p>Es <b>semiconservativa</b>: el experimento de <b>Meselson y Stahl</b> con nitrógeno pesado (¹⁵N) lo demostró. Empieza en <b>orígenes de replicación</b> (uno en bacterias, muchos en eucariotas) y avanza en dos <b>horquillas</b>. La <b>helicasa</b> separa las cadenas, las <b>topoisomerasas</b> eliminan la tensión y unas proteínas (SSB) las mantienen separadas. Las <b>ADN polimerasas</b> solo añaden nucleótidos al extremo 3′ y necesitan un <b>cebador</b> de ARN que pone la <b>primasa</b>. Como las cadenas son antiparalelas, una se copia de forma continua (<b>adelantada</b>) y la otra en trozos (<b>retardada</b>, fragmentos de Okazaki), que luego se unen con la <b>ligasa</b> tras sustituir los cebadores por ADN. Las polimerasas corrigen errores (actividad exonucleasa 3′→5′). En eucariotas los extremos de los cromosomas (<b>telómeros</b>) se acortan en cada división, salvo donde actúa la telomerasa.</p>'''),
        ('Transcripción y traducción', r'''<p>En la <b>transcripción</b> la ARN polimerasa se une al <b>promotor</b>, abre el ADN, lee la cadena molde en sentido 3′→5′ y sintetiza ARN 5′→3′ hasta la señal de terminación. En eucariotas el ARN inmaduro sufre <b>maduración</b> en el núcleo: se le añade una <b>caperuza</b> en 5′ y una <b>cola de poli-A</b> en 3′, y se eliminan los <b>intrones</b> y se unen los <b>exones</b> (<b>splicing</b>). En la <b>traducción</b>, los aminoácidos se activan uniéndose a su ARNt con gasto de ATP (aminoacil-ARNt sintetasas). En la <b>iniciación</b> la subunidad pequeña del ribosoma se une al ARNm, encuentra el codón <b>AUG</b> y llega el ARNt con metionina; después se une la subunidad grande. En la <b>elongación</b> llega el siguiente aminoacil-ARNt al sitio A, se forma el enlace peptídico y el ribosoma avanza un codón (translocación). En la <b>terminación</b> un codón de parada (UAA, UAG, UGA) es reconocido por factores de liberación y la proteína se suelta. Varios ribosomas pueden leer a la vez el mismo ARNm (<b>polisoma</b>). En procariotas transcripción y traducción ocurren a la vez en el citoplasma.</p>'''),
        ('Código genético y regulación', r'''<p>El <b>código genético</b> es la correspondencia entre codones y aminoácidos. Es <b>universal</b> (casi idéntico en todos los seres vivos, con pocas excepciones como las mitocondrias), <b>degenerado</b> (un aminoácido puede tener varios codones; solo metionina y triptófano tienen uno), <b>sin solapamiento</b> y <b>sin comas</b> (se lee seguido desde el AUG). La <b>regulación</b> decide qué genes se expresan: en bacterias, el <b>operón lac</b> (Jacob y Monod) solo se transcribe cuando hay lactosa, porque esta inactiva al represor; en eucariotas actúan los factores de transcripción, la compactación de la cromatina y la <b>epigenética</b> (metilación del ADN, modificación de histonas), que cambia la expresión sin cambiar la secuencia.</p>
<div class="box trap"><b>Cuidado</b> El codón está en el ARNm y el anticodón en el ARNt. Si te dan el ADN, primero pasa a ARNm (complementario de la cadena molde) y luego lee la tabla.</div>'''),
    ],
    reel='b-t9-expresion', sim=('traductor', 'Del gen a la proteína', 'Escribe la cadena molde de un gen. El simulador obtiene el ARNm, lo lee de tres en tres desde el AUG y te da la secuencia de aminoácidos. Prueba a cambiar una letra y mira qué pasa.'),
    ejemplos=[
        dict(t='Problema', enun=r'''<p>La cadena molde de un fragmento de ADN es 3′-TACAAACCGATT-5′. Escribe el ARNm, los anticodones y la secuencia de aminoácidos (AUG Met, UUU Phe, GGC Gly, UAA parada).</p>''',
             sol=r'''<p>ARNm (complementario y antiparalelo, con U): <b>5′-AUG UUU GGC UAA-3′</b>. Anticodones de los ARNt: UAC, AAA, CCG (el codón de parada no tiene ARNt). Péptido: <b>Met–Phe–Gly</b>, y se detiene en UAA.</p>'''),
        dict(t='Experimento', enun=r'''<p>En el experimento de Meselson y Stahl se cultivan bacterias con ¹⁵N y luego se pasan a ¹⁴N. ¿Qué bandas de ADN se verían tras una y dos generaciones si la replicación es semiconservativa?</p>''',
             sol=r'''<p>Tras <b>una generación</b>: una única banda <b>intermedia</b> (una cadena ¹⁵N y otra ¹⁴N). Tras <b>dos</b>: dos bandas, la mitad intermedia y la mitad ligera (¹⁴N/¹⁴N). Con un modelo conservativo, en la primera generación habría una banda pesada y otra ligera, lo que no se observó.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>¿Por qué se dice que el código genético es degenerado? ¿Qué ventaja tiene?</p>''',
             sol=r'''<p>Porque hay 64 codones y solo 20 aminoácidos: la mayoría de los aminoácidos están codificados por varios codones, que suelen diferir en la tercera base. Así, muchas mutaciones en esa posición no cambian el aminoácido (<b>mutaciones silenciosas</b>), lo que protege a las proteínas frente a errores.</p>'''),
    ],
    test=[
        dict(q='La replicación es semiconservativa porque…', o=[
            ('Cada molécula hija tiene una cadena original y otra nueva', True, 'Meselson y Stahl.'),
            ('Solo se copia la mitad del ADN', False, 'Se copia todo.'),
            ('Se conservan las histonas', False, 'No es el criterio.'),
            ('Se forman fragmentos de Okazaki', False, 'Eso se debe al antiparalelismo.')]),
        dict(q='Los fragmentos de Okazaki aparecen…', o=[
            ('En la cadena retardada', True, 'Porque la polimerasa solo alarga 5′→3′.'),
            ('En la cadena adelantada', False, 'Esa es continua.'),
            ('En el ARNm maduro', False, 'No.'),
            ('Durante la traducción', False, 'No.')]),
        dict(q='El splicing consiste en…', o=[
            ('Eliminar los intrones y unir los exones', True, 'Maduración del ARN en eucariotas.'),
            ('Añadir la caperuza', False, 'Es otra parte de la maduración.'),
            ('Leer los codones', False, 'Eso es la traducción.'),
            ('Copiar el ADN', False, 'No.')]),
        dict(q='¿Cuál es el codón de iniciación?', o=[
            ('AUG', True, 'Codifica metionina.'),
            ('UAA', False, 'Es de parada.'),
            ('UGA', False, 'Es de parada.'),
            ('GGC', False, 'Codifica glicina.')]),
    ],
    trucos=['Molde 3′→5′, producto 5′→3′. Siempre.', 'Del ADN molde al ARNm: complementario y con U en vez de T.', 'Cuenta los tripletes desde el AUG, no desde la primera letra.'],
    errores=['Escribir T en el ARNm.', 'Empezar a leer codones desde el principio y no desde el AUG.', 'Confundir codón (ARNm) con anticodón (ARNt).'],
    videos=[('uiCrjZ-0eQk', 'Transcripción de ADN y traducción de ARN', 'RaCology')],
    mas=r'''<p>En <a href="https://www.dnalc.org/" rel="noopener" target="_blank">DNA Learning Center</a> (en inglés) hay animaciones en 3D de la replicación, la transcripción y la traducción hechas a partir de estructuras reales.</p>''',
)
