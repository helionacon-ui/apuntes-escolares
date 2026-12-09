from svgs import *
from ._fig import rejilla, flujo


def figs():
    f1 = flujo([('Interfase', ['G1, S, G2', 'se copia el ADN'], AC), ('Profase', ['se condensan', 'cromosomas'], C2), ('Metafase', ['en el centro', 'de la célula'], C5),
                ('Anafase', ['se separan', 'cromátidas'], C4), ('Telofase', ['dos núcleos', 'y citocinesis'], C6)], label='Fases de la mitosis')
    filas = [('Divisiones', ['una', 'dos']), ('Células hijas', ['2', '4']), ('Cromosomas', ['2n → 2n', '2n → n']), ('Variabilidad', ['no: hijas iguales', 'sí: sobrecruzamiento']),
             ('Para qué', ['crecer, reparar', 'formar gametos'])]
    f2 = rejilla(['Mitosis', 'Meiosis'], filas, w0=100, cw=160, rh=28, size=11.5, label='Mitosis y meiosis')
    return [('Mitosis', f1, 'Una célula madre da dos hijas idénticas.'),
            ('Comparación', f2, 'La meiosis reduce a la mitad los cromosomas.')]


T = dict(
    n=3, id='division', titulo='El ciclo celular: mitosis y meiosis', bloque='La célula', saberes=['D1'],
    objetivo='Describir el ciclo celular y las fases de la mitosis, explicar la meiosis y comparar ambos procesos según el número de células, de cromosomas y su función.',
    flash=[
        'Ciclo celular: interfase (crecer y copiar el ADN) + división.',
        'Mitosis: profase, metafase, anafase, telofase → 2 células iguales (2n).',
        'Meiosis: dos divisiones → 4 células con la mitad de cromosomas (n).',
        'Humanos: 46 cromosomas (2n) en el cuerpo; 23 (n) en óvulos y espermatozoides.',
        'Sobrecruzamiento en la meiosis: mezcla genes y crea variedad.',
    ],
    cero=[
        'Las células se dividen para que crezcamos y para reparar heridas.',
        'Antes de dividirse, copian su ADN.',
        'Para formar óvulos y espermatozoides hay un tipo especial de división: la meiosis.',
    ],
    fondo=[
        ('El ciclo celular', r'''<p>La <b>interfase</b> es la etapa más larga: la célula crece (G1), duplica su ADN (S) y se prepara (G2). Cada cromosoma queda formado por dos <b>cromátidas</b> hermanas unidas por el centrómero. Después llega la división: reparto del núcleo (mitosis) y del citoplasma (citocinesis).</p>'''),
        ('Mitosis', r'''<p>En la <b>profase</b> los cromosomas se condensan y desaparece la envoltura nuclear; en la <b>metafase</b> se alinean en el centro; en la <b>anafase</b> las cromátidas hermanas se separan hacia los polos; en la <b>telofase</b> se forman dos núcleos. Resultado: dos células idénticas a la madre. Así crecemos y se renueva la piel o se cura una herida.</p>'''),
        ('Meiosis', r'''<p>La <b>meiosis</b> forma los gametos. Tiene dos divisiones seguidas y da cuatro células <b>haploides</b> (n), con la mitad de cromosomas. En la primera división los cromosomas homólogos intercambian fragmentos (<b>sobrecruzamiento</b>) y se reparten al azar: por eso cada gameto es distinto y los hermanos no son iguales (salvo gemelos idénticos). Al unirse óvulo y espermatozoide se recupera el número 2n.</p>
<div class="box trap"><b>Cuidado</b> El cáncer es una división descontrolada por mitosis, no una meiosis.</div>'''),
    ],
    reel='bg4-t3-division', sim=('ciclo', 'Cromosomas y ADN fase a fase', 'Avanza por las fases de la mitosis o de la meiosis de una célula con 2n = 4 y mira cuántos cromosomas, cuántas cromátidas y cuánto ADN hay en cada momento.'),
    ejemplos=[
        dict(t='Contar', enun='Una célula de perro tiene 78 cromosomas. ¿Cuántos tendrán sus espermatozoides?',
             sol='<p>La meiosis reduce a la mitad: 78 / 2 = 39.</p><p class="sol-ok">39 cromosomas.</p>'),
        dict(t='Identificar fase', enun='Ves cromosomas alineados en el centro de la célula. ¿Qué fase es?',
             sol='<p>Metafase.</p><p class="sol-ok">Metafase = en medio.</p>'),
        dict(t='Función', enun='¿Por qué se forma una costra y después piel nueva tras una herida?',
             sol='<p>Las células de la piel se dividen por mitosis y producen células idénticas que cierran la herida.</p><p class="sol-ok">Reparación por mitosis.</p>'),
    ],
    test=[
        dict(q='La mitosis produce…', o=[
            ('2 células iguales', True, 'Con los mismos cromosomas.'),
            ('4 células distintas', False, 'Eso es la meiosis.'),
            ('1 célula', False, 'No.'),
            ('gametos', False, 'Los gametos salen de la meiosis.')]),
        dict(q='Un óvulo humano tiene…', o=[
            ('23 cromosomas', True, 'Es haploide (n).'),
            ('46 cromosomas', False, 'Eso es 2n.'),
            ('92 cromosomas', False, 'No.'),
            ('12 cromosomas', False, 'No.')]),
        dict(q='El ADN se duplica en…', o=[
            ('la interfase (fase S)', True, 'Antes de dividirse.'),
            ('la metafase', False, 'Ya está duplicado.'),
            ('la anafase', False, 'No.'),
            ('la telofase', False, 'No.')]),
        dict(q='El sobrecruzamiento sirve para…', o=[
            ('aumentar la variabilidad', True, 'Mezcla genes.'),
            ('reparar tejidos', False, 'Eso es mitosis.'),
            ('duplicar el ADN', False, 'No.'),
            ('formar la pared', False, 'No.')]),
    ],
    trucos=['PROMETAnaTelo: profase, metafase, anafase, telofase.', 'Mitosis = copia; meiosis = mezcla y mitad.', 'Metafase = en medio; anafase = se apartan.'],
    errores=['Pensar que la meiosis da dos células.', 'Confundir cromosoma con cromátida.', 'Decir que los gametos tienen 46 cromosomas.'],
    videos=[('_GmG2s_dGOM', 'Meiosis. El ciclo celular', 'ARRIBA LA CIENCIA')],
    mas=r'''<p>Busca imágenes de mitosis en la punta de raíz de cebolla, un clásico de los laboratorios de instituto, e intenta reconocer cada fase.</p>''',
)
