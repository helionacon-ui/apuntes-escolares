from svgs import *
from ._fig import rejilla, tabla


def figs():
    f1 = rejilla(['Genotipo', 'Fenotipo / resultado'], [('Madre', ['XᴰXᵈ', 'normal (portadora)']), ('Padre', ['XᴰY', 'normal']), ('Hijas', ['XᴰXᴰ o XᴰXᵈ', 'normales; 1/2 portadoras']), ('Hijos', ['XᴰY o XᵈY', '1/2 daltónicos'])],
                 w0=70, cw=170, rh=28, size=11.5, label='Herencia ligada al cromosoma X: daltonismo')
    rows = [('Mutación', 'cambio en el ADN; fuente de variedad', C4), ('Transgénico', 'lleva un gen de otra especie', AC), ('PCR', 'copia millones de veces un trozo de ADN', C2),
            ('CRISPR', 'edita genes con precisión', C5), ('Clonación', 'copia genética de un individuo', C3), ('Huella genética', 'identifica personas por su ADN', C6)]
    f2 = tabla(rows, x2=120, size=12.5, label='Biotecnología')
    return [('Herencia ligada al sexo', f1, 'Los varones solo tienen un X: basta un alelo recesivo.'),
            ('Biotecnología', f2, 'Técnicas para leer, copiar y modificar el ADN.')]


T = dict(
    n=6, id='herencia-humana', titulo='Herencia humana, mutaciones y biotecnología', bloque='Genética y evolución', saberes=['E1', 'E3'],
    objetivo='Explicar la determinación del sexo, la herencia ligada al sexo y los grupos sanguíneos, clasificar las mutaciones y valorar aplicaciones y dilemas de la biotecnología.',
    flash=[
        'Sexo: XX mujer, XY hombre; el padre decide con su espermatozoide.',
        'Daltonismo y hemofilia: recesivos ligados al X; más frecuentes en varones.',
        'Grupos sanguíneos: alelos A y B codominantes, 0 recesivo.',
        'Mutación: cambio en el ADN; puede ser génica, cromosómica o genómica (síndrome de Down).',
        'Biotecnología: PCR, transgénicos, CRISPR, vacunas, insulina; con debate ético.',
    ],
    cero=[
        'Algunos rasgos humanos dependen de los cromosomas sexuales.',
        'A veces el ADN cambia por error: es una mutación.',
        'Hoy podemos leer y modificar el ADN para curar o producir medicinas.',
    ],
    fondo=[
        ('Sexo y herencia ligada al sexo', r'''<p>Tenemos 22 pares de autosomas y un par sexual: XX o XY. El óvulo siempre lleva X; el espermatozoide, X o Y. El cromosoma X lleva genes que el Y no tiene. Si un alelo recesivo está en el X, como el del <b>daltonismo</b> o la <b>hemofilia</b>, un varón (XY) lo manifiesta con una sola copia; una mujer necesita dos. Las mujeres con una copia son <b>portadoras</b>.</p>'''),
        ('Grupos sanguíneos y mutaciones', r'''<p>El sistema AB0 tiene tres alelos: A y B son <b>codominantes</b> y 0 es recesivo. Una persona AB tiene genotipo AB; una del grupo 0, 00. Las <b>mutaciones</b> son cambios en el ADN: génicas (afectan a un gen), cromosómicas (a un trozo de cromosoma) o genómicas (al número, como la trisomía 21). Pueden deberse a errores al copiar o a agentes como la radiación UV o el tabaco. La mayoría son neutras; algunas causan enfermedades y otras dan ventajas: son la materia prima de la evolución.</p>'''),
        ('Biotecnología', r'''<p>La <b>PCR</b> multiplica un fragmento de ADN: se usa en diagnóstico y en medicina forense. Con <b>ingeniería genética</b> se introduce un gen humano en bacterias para que fabriquen insulina. <b>CRISPR</b> (Charpentier y Doudna; con aportaciones previas de Francis Mojica, de la Universidad de Alicante) permite editar genes. Estas técnicas plantean preguntas éticas: privacidad de los datos genéticos, edición de embriones, transgénicos en la agricultura.</p>
<div class="box trap"><b>Cuidado</b> No todas las mutaciones son malas ni todas se heredan: solo pasan a los hijos las que afectan a los gametos.</div>'''),
    ],
    reel='bg4-t6-biotec', sim=('pcr', 'Termociclador virtual', 'Elige el número de ciclos de PCR y sigue cada paso con su temperatura. El simulador calcula las copias de ADN y te avisa si te equivocas de temperatura.'),
    ejemplos=[
        dict(t='Daltonismo', enun='Una mujer portadora (XᴰXᵈ) y un hombre de visión normal tienen un hijo varón. ¿Probabilidad de que sea daltónico?',
             sol='<p>El hijo recibe Y del padre y uno de los dos X de la madre: 1/2 Xᵈ.</p><p class="sol-ok">50 %.</p>'),
        dict(t='Grupos', enun='Padre A (A0) y madre B (B0). ¿Qué grupos pueden tener sus hijos?',
             sol='<p>Gametos A, 0 × B, 0: AB, A0, B0, 00. Grupos AB, A, B y 0, cada uno con 1/4.</p><p class="sol-ok">Los cuatro grupos.</p>'),
        dict(t='Mutación', enun='¿Qué tipo de mutación es el síndrome de Down?',
             sol='<p>Genómica: hay tres copias del cromosoma 21 (trisomía), 47 cromosomas en total.</p><p class="sol-ok">Genómica.</p>'),
    ],
    test=[
        dict(q='El sexo del bebé lo determina…', o=[
            ('el espermatozoide', True, 'Lleva X o Y.'),
            ('el óvulo', False, 'Siempre lleva X.'),
            ('la alimentación', False, 'No.'),
            ('el ADN mitocondrial', False, 'No.')]),
        dict(q='La hemofilia es más frecuente en…', o=[
            ('varones', True, 'Solo tienen un X.'),
            ('mujeres', False, 'Necesitan dos alelos.'),
            ('igual en ambos', False, 'No.'),
            ('solo en niños pequeños', False, 'No.')]),
        dict(q='Una persona de grupo 0 tiene genotipo…', o=[
            ('00', True, 'Recesivo.'),
            ('A0', False, 'Sería grupo A.'),
            ('AB', False, 'Grupo AB.'),
            ('B0', False, 'Grupo B.')]),
        dict(q='La técnica que copia millones de veces un trozo de ADN es…', o=[
            ('la PCR', True, 'Reacción en cadena de la polimerasa.'),
            ('la clonación', False, 'Copia individuos.'),
            ('la mitosis', False, 'Proceso natural.'),
            ('la fermentación', False, 'No.')]),
    ],
    trucos=['Ligado al X: mira siempre a los hijos varones.', 'AB0: A y B empatan, 0 pierde.', 'Mutación en gameto = se hereda.'],
    errores=['Pensar que el padre no influye en el daltonismo de las hijas.', 'Creer que todas las mutaciones son dañinas.', 'Confundir transgénico con clonado.'],
    videos=[('N_cCjjGApSc', 'Genética humana (4.º ESO)', 'FJ Simarro'), ('nNu34WSMZ9U', 'Mutaciones', 'La Profe Joha')],
    mas=r'''<p>Investiga a Francis Mojica, microbiólogo que estudió microorganismos de las salinas de Santa Pola y cuyo trabajo fue clave para descubrir CRISPR.</p>''',
)
