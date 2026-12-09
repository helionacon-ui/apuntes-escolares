from svgs import *
from ._fig import flujo, tabla


def figs():
    b = ''
    bases = 'ATGCCA'
    comp = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
    col = {'A': C4, 'T': C2, 'G': C6, 'C': C5}
    for i, x in enumerate(bases):
        X = 60 + i * 55
        y = comp[x]
        b += f'<rect x="{X - 18}" y="30" width="36" height="30" rx="5" fill="{col[x]}" opacity=".25" stroke="{col[x]}"/>' + txt(X, 51, x, col[x], 15, 'middle', True)
        b += line(X, 62, X, 98, MU, 1.5, '3 3')
        b += f'<rect x="{X - 18}" y="100" width="36" height="30" rx="5" fill="{col[y]}" opacity=".25" stroke="{col[y]}"/>' + txt(X, 121, y, col[y], 15, 'middle', True)
    b += txt(20, 50, '5′', MU, 12, 'middle') + txt(20, 120, '3′', MU, 12, 'middle') + txt(210, 160, 'A con T · G con C', FG, 13, 'middle', True)
    f1 = svg(420, 175, b, 'Dos cadenas de ADN complementarias')
    f2 = flujo([('ADN', ['en el núcleo', 'guarda la información'], AC), ('ARN mensajero', ['transcripción', 'copia de un gen'], C2),
                ('Ribosoma', ['traducción', 'lee tripletes'], C5), ('Proteína', ['cadena de', 'aminoácidos'], C6)], label='Del gen a la proteína')
    return [('Bases complementarias', f1, 'Cada base se empareja siempre con la misma.'),
            ('Expresión génica', f2, 'Un gen se copia en ARN y se traduce en proteína.')]


T = dict(
    n=4, id='adn', titulo='El ADN y la expresión de los genes', bloque='Genética y evolución', saberes=['E1'],
    objetivo='Describir la estructura del ADN, relacionar ADN, gen y cromosoma, explicar la replicación y el paso de la información del gen a la proteína mediante el código genético.',
    flash=[
        'ADN: doble hélice de nucleótidos con bases A, T, G, C.',
        'Complementariedad: A con T, G con C.',
        'Gen: fragmento de ADN con la información para una proteína.',
        'Replicación: el ADN se copia antes de dividirse la célula (semiconservativa).',
        'Transcripción (ADN → ARNm) y traducción (ARNm → proteína) con el código genético.',
    ],
    cero=[
        'El ADN es la molécula que guarda las instrucciones de cada ser vivo.',
        'Un gen es un trozo de ADN con la receta de una proteína.',
        'La célula lee esas recetas y fabrica proteínas.',
    ],
    fondo=[
        ('Estructura del ADN', r'''<p>En 1953 Watson y Crick, con datos de difracción de Rosalind Franklin, propusieron la <b>doble hélice</b>. Cada cadena es una fila de nucleótidos (azúcar, fosfato y base). Las bases se emparejan: <b>A-T</b> y <b>G-C</b>. El ADN se enrolla con proteínas y forma la cromatina, que se condensa en <b>cromosomas</b> al dividirse la célula.</p>'''),
        ('Replicación', r'''<p>Antes de dividirse, la célula copia su ADN: la doble hélice se abre y cada cadena sirve de molde para una nueva. Cada molécula hija conserva una cadena antigua y una nueva (replicación <b>semiconservativa</b>).</p>'''),
        ('Del gen a la proteína', r'''<p>En la <b>transcripción</b>, un gen se copia en ARN mensajero (que lleva U en lugar de T). El ARNm sale al citoplasma y en los ribosomas se produce la <b>traducción</b>: cada triplete de bases (codón) corresponde a un aminoácido según el <b>código genético</b>, que es casi universal. La secuencia de aminoácidos forma la proteína.</p>
<div class="box trap"><b>Cuidado</b> En el ARN no hay timina: la adenina se empareja con el uracilo (U).</div>'''),
    ],
    reel='bg4-t4-adn', sim=('complementaria', 'Taller de cadenas', 'Escribe un fragmento de ADN y el simulador construye la cadena complementaria, el ARN que se transcribiría y la proporción de G + C.'),
    ejemplos=[
        dict(t='Complementaria', enun='Escribe la cadena complementaria de ATTGCA.',
             sol='<p>A→T, T→A, T→A, G→C, C→G, A→T: <b>TAACGT</b>.</p><p class="sol-ok">TAACGT.</p>'),
        dict(t='ARN', enun='¿Qué ARNm se transcribe a partir de la cadena molde TACGGA?',
             sol='<p>Complementaria con U en lugar de T: <b>AUGCCU</b>.</p><p class="sol-ok">AUGCCU.</p>'),
        dict(t='Conceptos', enun='Ordena de mayor a menor: gen, cromosoma, nucleótido.',
             sol='<p>Cromosoma (contiene muchos genes) &gt; gen (muchos nucleótidos) &gt; nucleótido.</p><p class="sol-ok">Cromosoma, gen, nucleótido.</p>'),
    ],
    test=[
        dict(q='En el ADN, la adenina se une a…', o=[
            ('la timina', True, 'A-T.'),
            ('la guanina', False, 'G va con C.'),
            ('el uracilo', False, 'Eso pasa en el ARN.'),
            ('la citosina', False, 'No.')]),
        dict(q='La traducción ocurre en…', o=[
            ('los ribosomas', True, 'Leen el ARNm.'),
            ('el núcleo', False, 'Allí ocurre la transcripción.'),
            ('las mitocondrias', False, 'No.'),
            ('la pared celular', False, 'No.')]),
        dict(q='Un codón está formado por…', o=[
            ('tres bases', True, 'Triplete.'),
            ('una base', False, 'No.'),
            ('dos bases', False, 'No.'),
            ('un gen', False, 'No.')]),
        dict(q='La doble hélice se describió en…', o=[
            ('1953', True, 'Watson, Crick y los datos de Franklin.'),
            ('1865', False, 'Año de Mendel.'),
            ('1859', False, 'Darwin publica su libro.'),
            ('2003', False, 'Genoma humano.')]),
    ],
    trucos=['«A-T de Ata, G-C de Gran Ciudad».', 'Transcribir = copiar en el mismo «idioma» de bases; traducir = cambiar a aminoácidos.', 'En el ARN la T pasa a U.'],
    errores=['Poner T en el ARN.', 'Confundir gen y cromosoma.', 'Olvidar a Rosalind Franklin en el descubrimiento.'],
    videos=[('Po4A6piDhbM', 'ADN', 'KhanAcademyEspañol')],
    mas=r'''<p>Extrae ADN de un plátano o de fresas con agua, sal, jabón y alcohol de farmacia muy frío (con ayuda de un adulto): verás una madeja blanca de ADN.</p>''',
)
