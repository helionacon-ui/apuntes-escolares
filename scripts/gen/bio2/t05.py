from svgs import *
from ._fig import tabla


def figs():
    b = arrow_defs()
    for k in range(22):
        x = 20 + k * 19
        for y, up in ((70, True), (118, False)):
            b += f'<circle cx="{x}" cy="{y}" r="6.5" fill="{AC}" opacity=".85"/>'
            y2 = y + (6 if up else -6)
            b += line(x - 2, y2, x - 2, y2 + (16 if up else -16), MU, 1.3) + line(x + 2, y2, x + 2, y2 + (16 if up else -16), MU, 1.3)
    b += f'<rect x="120" y="58" width="26" height="72" rx="8" fill="{C6}" opacity=".85"/>' + txt(133, 152, 'canal', C6, 11, 'middle', True)
    b += f'<rect x="250" y="58" width="34" height="72" rx="10" fill="{C3}" opacity=".85"/>' + txt(267, 152, 'transportador', C3, 11, 'middle', True)
    b += f'<rect x="360" y="58" width="30" height="72" rx="8" fill="{C4}" opacity=".85"/>' + txt(375, 152, 'bomba', C4, 11, 'middle', True)
    b += txt(375, 104, 'ATP', '#fff', 10, 'middle', True)
    b += line(60, 30, 60, 162, C5, 2, arrow=True) + txt(60, 182, 'difusión simple', C5, 10.5, 'middle', True) + txt(60, 22, 'O₂, CO₂', C5, 10.5)
    b += line(133, 30, 133, 140, C6, 2, arrow=True) + txt(133, 22, 'iones', C6, 10.5)
    b += line(267, 30, 267, 140, C3, 2, arrow=True) + txt(267, 22, 'glucosa', C3, 10.5)
    b += line(375, 162, 375, 30, C4, 2, arrow=True) + txt(400, 22, 'contra gradiente', C4, 10.5, 'end')
    b += txt(200, 182, 'pasivo: a favor de gradiente', MU, 11) + txt(200, 198, 'activo: contra gradiente, gasta ATP', MU, 11)
    f1 = svg(440, 206, b, 'Bicapa lipídica con difusión simple, canal, transportador y bomba que gasta ATP')
    rows = [('Núcleo', 'ADN, transcripción; nucléolo: ribosomas', C4),
            ('Ribosomas', 'síntesis de proteínas (80S eucariotas, 70S procariotas)', AC),
            ('Retículo endoplasmático', 'rugoso: proteínas; liso: lípidos y detoxificación', C6),
            ('Aparato de Golgi', 'modifica, empaqueta y secreta; forma lisosomas', C3),
            ('Lisosomas', 'digestión intracelular con enzimas hidrolíticas', C5),
            ('Mitocondrias', 'respiración celular: ATP; tienen ADN y ribosomas 70S', C4),
            ('Cloroplastos', 'fotosíntesis (solo células vegetales)', C6),
            ('Citoesqueleto', 'forma, movimiento; centrosoma en células animales', MU)]
    f2 = tabla(rows, x2=170, size=11.5, label='Orgánulos de la célula eucariota y su función')
    return [('Cómo se cruza la membrana', f1, 'Las moléculas pequeñas y apolares pasan solas; los iones y las moléculas polares necesitan proteínas.'),
            ('Los orgánulos', f2, 'Mitocondrias y cloroplastos tienen ADN propio y ribosomas 70S: una pista de su origen endosimbiótico.')]


T = dict(
    n=5, id='celula', titulo='La célula: membrana, transporte y orgánulos', bloque='Biología celular', saberes=['C1'],
    objetivo='Comparar las células procariotas y eucariotas, describir el modelo de mosaico fluido y los tipos de transporte, y relacionar cada orgánulo con su función.',
    flash=[
        'Procariota: sin núcleo ni orgánulos membranosos, ribosomas 70S, ADN circular. Eucariota: núcleo y orgánulos, ribosomas 80S.',
        'Mosaico fluido (Singer y Nicolson, 1972): bicapa de fosfolípidos con proteínas y colesterol; glucocálix por fuera.',
        'Transporte pasivo (difusión simple, facilitada por canales o permeasas) y activo (bombas con ATP, como la Na⁺/K⁺).',
        'Endocitosis (fagocitosis, pinocitosis) y exocitosis para moléculas grandes.',
        'Teoría endosimbiótica (Lynn Margulis): mitocondrias y cloroplastos fueron bacterias.',
    ],
    cero=[
        'Todos los seres vivos están hechos de células. Las bacterias son células sencillas; las nuestras son más grandes y tienen compartimentos.',
        'La membrana es una película de grasa que decide qué entra y qué sale, como el control de un aeropuerto.',
        'Dentro de la célula cada orgánulo hace un trabajo: el núcleo guarda el ADN, las mitocondrias dan energía, los ribosomas fabrican proteínas.',
    ],
    fondo=[
        ('Procariotas y eucariotas', r'''<p>La <b>teoría celular</b> dice que la célula es la unidad estructural, funcional y reproductora de los seres vivos, y que toda célula procede de otra. Las <b>procariotas</b> (bacterias y arqueas) no tienen núcleo: su ADN, circular, está en el <b>nucleoide</b>; pueden tener plásmidos; tienen ribosomas 70S, pared (en bacterias, de peptidoglucano) y a veces cápsula, flagelos y pili. Las <b>eucariotas</b> tienen núcleo con envoltura, sistema de endomembranas, orgánulos, citoesqueleto y ribosomas 80S. La célula vegetal tiene además pared de celulosa, cloroplastos y una gran vacuola, y no tiene centriolos; la animal tiene centrosoma con centriolos y lisosomas abundantes.</p>'''),
        ('Membrana y transporte', r'''<p>Según el <b>modelo de mosaico fluido</b>, la membrana es una bicapa de fosfolípidos con proteínas <b>integrales</b> (atraviesan la bicapa) y <b>periféricas</b>, y colesterol en las células animales; lípidos y proteínas pueden desplazarse lateralmente. Por fuera, glúcidos unidos a lípidos y proteínas forman el <b>glucocálix</b>, que interviene en el reconocimiento celular. Tipos de transporte: <b>pasivo</b>, a favor de gradiente y sin gasto de energía: <b>difusión simple</b> (O₂, CO₂, moléculas liposolubles), <b>difusión facilitada</b> por <b>canales</b> (iones, agua por acuaporinas) o por <b>permeasas</b> (glucosa); y <b>activo</b>, contra gradiente con gasto de ATP: la <b>bomba de Na⁺/K⁺</b> saca 3 Na⁺ y mete 2 K⁺ por cada ATP. Las partículas grandes entran por <b>endocitosis</b> (fagocitosis, pinocitosis, endocitosis mediada por receptor) y salen por <b>exocitosis</b>.</p>'''),
        ('Orgánulos', r'''<p>El <b>sistema de endomembranas</b> conecta el retículo endoplasmático, el aparato de Golgi, los lisosomas, las vacuolas y la membrana: las proteínas de secreción se fabrican en el <b>RER</b>, pasan al <b>Golgi</b> en vesículas, allí se modifican (glucosilación) y salen por exocitosis. Los <b>peroxisomas</b> oxidan sustancias y degradan el agua oxigenada con catalasa. Las <b>mitocondrias</b> (doble membrana, crestas, matriz con ADN y ribosomas 70S) hacen la respiración celular; los <b>cloroplastos</b> (doble membrana, tilacoides, estroma) hacen la fotosíntesis. Su ADN circular, sus ribosomas 70S y su doble membrana apoyan la <b>teoría endosimbiótica</b>: descienden de bacterias que vivieron dentro de una célula antecesora.</p>
<div class="box trap"><b>Cuidado</b> Las bacterias SÍ tienen ribosomas (70S). Lo que no tienen son orgánulos rodeados de membrana.</div>'''),
    ],
    reel='b-t5-celula', sim=('transporte', '¿Cómo cruza la membrana?', 'Elige una sustancia y el sentido de su gradiente: el simulador te dice si pasa sola, con un canal, con un transportador o con gasto de ATP, y por qué.'),
    ejemplos=[
        dict(t='Interpreta', enun=r'''<p>Si se bloquea la producción de ATP de una neurona, ¿qué pasará con las concentraciones de Na⁺ y K⁺ a ambos lados de la membrana?</p>''',
             sol=r'''<p>Se detendrá la <b>bomba de Na⁺/K⁺</b>, que es transporte activo. Por difusión a través de canales, el Na⁺ irá entrando y el K⁺ saliendo hasta igualar concentraciones: se perderá el gradiente y, con él, el potencial de membrana necesario para el impulso nervioso.</p>'''),
        dict(t='Compara', enun=r'''<p>Indica tres diferencias entre una célula de una hoja de limonero y un linfocito humano.</p>''',
             sol=r'''<p>La célula vegetal tiene <b>pared celular</b> de celulosa, <b>cloroplastos</b> y una gran <b>vacuola</b> central; el linfocito no tiene ninguno de los tres. El linfocito, como célula animal, tiene <b>centrosoma con centriolos</b> y no tiene pared, por eso puede cambiar de forma y desplazarse.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>Describe el recorrido de una proteína de secreción, como un anticuerpo, desde que se fabrica hasta que sale de la célula.</p>''',
             sol=r'''<p>Se sintetiza en los ribosomas del <b>retículo endoplasmático rugoso</b> y entra en su luz, donde se pliega. Sale en vesículas hacia la cara cis del <b>aparato de Golgi</b>, que la modifica (añade glúcidos) y la empaqueta. Desde la cara trans salen <b>vesículas de secreción</b> que se fusionan con la membrana y la liberan por <b>exocitosis</b>.</p>'''),
    ],
    test=[
        dict(q='La glucosa entra en muchas células por…', o=[
            ('Difusión facilitada con un transportador (permeasa)', True, 'A favor de gradiente, sin ATP.'),
            ('Difusión simple', False, 'Es polar y demasiado grande para cruzar la bicapa sola.'),
            ('Fagocitosis', False, 'Eso es para partículas grandes.'),
            ('Exocitosis', False, 'Eso es para salir.')]),
        dict(q='¿Qué orgánulo tiene ADN propio?', o=[
            ('La mitocondria', True, 'Y el cloroplasto.'),
            ('El aparato de Golgi', False, 'No.'),
            ('El lisosoma', False, 'No.'),
            ('El retículo liso', False, 'No.')]),
        dict(q='Una célula procariota NO tiene…', o=[
            ('Núcleo', True, 'Su ADN está en el nucleoide.'),
            ('Ribosomas', False, 'Tiene ribosomas 70S.'),
            ('Membrana plasmática', False, 'Todas las células la tienen.'),
            ('ADN', False, 'Lo tiene.')]),
        dict(q='La bomba de Na⁺/K⁺ por cada ATP…', o=[
            ('Saca 3 Na⁺ y mete 2 K⁺', True, 'Transporte activo.'),
            ('Mete 3 Na⁺ y saca 2 K⁺', False, 'Al revés.'),
            ('Intercambia 1 por 1', False, 'No.'),
            ('No gasta energía', False, 'Es activo.')]),
    ],
    trucos=['Pequeño y apolar pasa solo; ion o polar necesita proteína; contra gradiente necesita ATP.', 'Ruta de secreción: RER → Golgi → vesícula → exocitosis.', 'Endosimbiosis: doble membrana + ADN circular + 70S.'],
    errores=['Decir que las bacterias no tienen ribosomas.', 'Llamar «transporte activo» a la difusión facilitada.', 'Poner centriolos en las células vegetales.'],
    videos=[('si0PKubj5Ec', 'Orgánulos membranosos: membrana, RER, REL, Golgi y mitocondria', 'Repaso Histología')],
    mas=r'''<p>La <a href="https://www.cellsalive.com/" rel="noopener" target="_blank">web Cells Alive</a> (en inglés) tiene modelos interactivos de células animales, vegetales y bacterianas.</p>''',
)
