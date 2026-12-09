from svgs import *
from ._fig import tabla, linea_tiempo


def figs():
    f1 = linea_tiempo([(1050, 'jarchas', C6), (1200, 'Cantar de mio Cid', AC), (1250, 'Berceo', C2), (1284, 'Alfonso X', C3), (1335, 'El conde Lucanor', C4), (1343, 'Libro de buen amor', C5), (1476, 'Manrique', AC), (1499, 'La Celestina', C4)],
                      1000, 1500, 'Línea de tiempo de la literatura medieval')
    rows = [('Lírica tradicional', 'jarchas, cantigas, villancicos; oral, breve, amor', AC), ('Mester de juglaría', 'épica oral: Cantar de mio Cid; versos irregulares, asonantes', C2),
            ('Mester de clerecía', 'culto, cuaderna vía (4 × 14, consonante): Berceo', C3), ('Prosa', 'Alfonso X, don Juan Manuel', C4), ('Siglo XV', 'cancioneros, Manrique, romancero, La Celestina', C6)]
    f2 = tabla(rows, x2=150, size=12.5, label='Géneros y corrientes medievales')
    return [('Cronología', f1, 'Cinco siglos en los que el castellano pasa de lengua oral a lengua literaria.'),
            ('Corrientes', f2, 'Juglares para el pueblo, clérigos para enseñar, la corte para el refinamiento.')]


T = dict(
    n=8, id='medieval', titulo='La literatura medieval', bloque='Educación literaria', saberes=['C2', 'C1'],
    objetivo='Situar y caracterizar la lírica tradicional, la épica, el mester de clerecía, la prosa, la poesía del siglo XV y La Celestina, y comentar fragmentos aplicando conceptos de métrica.',
    flash=[
        'Jarchas (s. XI): primeras muestras de lírica en romance, en mozárabe.',
        'Cantar de mio Cid (h. 1200): épica, anónimo, tres cantares, versos irregulares con cesura y rima asonante.',
        'Berceo, Milagros de Nuestra Señora: mester de clerecía, cuaderna vía.',
        'Manrique, Coplas por la muerte de su padre: copla de pie quebrado, la muerte igualadora.',
        'La Celestina (1499), de Fernando de Rojas: Calisto, Melibea, Celestina; transición al Renacimiento.',
    ],
    cero=[
        'En la Edad Media casi todos los textos se recitaban o cantaban en voz alta.',
        'Los juglares entretenían; los clérigos enseñaban con sus libros.',
        'Medir un verso es contar sus sílabas con unas reglas especiales.',
    ],
    fondo=[
        ('Lírica tradicional y épica', r'''<p>Las <b>jarchas</b> son cancioncillas en mozárabe al final de poemas árabes o hebreos (moaxajas): voz femenina que se queja de la ausencia del amado. Le siguen las cantigas gallegas y los villancicos castellanos. La <b>épica</b> la difundían los juglares: el <b>Cantar de mio Cid</b>, conservado en una copia firmada por Per Abbat (1207), narra el destierro de Rodrigo Díaz, la recuperación de su honra y la afrenta de Corpes. Su héroe es mesurado, leal y cercano a la realidad histórica. Un verso célebre: «¡Dios, qué buen vasallo, si oviesse buen señor!».</p>'''),
        ('Clerecía y prosa', r'''<p>El <b>mester de clerecía</b> (siglos XIII-XIV) usa la <b>cuaderna vía</b>: estrofas de cuatro alejandrinos con una sola rima consonante. <b>Gonzalo de Berceo</b> escribió los <i>Milagros de Nuestra Señora</i>; el <b>Arcipreste de Hita</b>, el <i>Libro de buen amor</i>, mezcla de humor y didactismo. La prosa culta nace con <b>Alfonso X el Sabio</b>, que conquistó Murcia para Castilla y cuyo corazón se guarda en la catedral de Murcia. <b>Don Juan Manuel</b> escribió <i>El conde Lucanor</i> (1335): Patronio responde a los problemas del conde con un cuento y una moraleja.</p>'''),
        ('El siglo XV', r'''<p>La poesía de los <b>cancioneros</b> trata el amor cortés. <b>Jorge Manrique</b> escribe las <i>Coplas por la muerte de su padre</i>: «Recuerde el alma dormida, / avive el seso y despierte». Reflexiona sobre la fugacidad de la vida, la muerte que iguala a todos y las tres vidas (terrenal, de la fama y eterna). El <b>Romancero viejo</b> reúne poemas narrativos en octosílabos con rima asonante en los pares, nacidos de la fragmentación de los cantares de gesta.</p>'''),
        ('La Celestina', r'''<p>Publicada en 1499 como comedia y en 1502 como tragicomedia (21 actos), es obra de <b>Fernando de Rojas</b> sobre un primer acto anónimo. Calisto se enamora de Melibea y recurre a la alcahueta Celestina; la codicia de los criados y la pasión llevan a la muerte de todos. Está escrita en diálogo, mezcla un lenguaje culto con otro popular y anuncia el Renacimiento por su individualismo y su crítica social.</p>
<div class="box trap"><b>Cuidado</b> El Cid histórico existió (s. XI); el Cantar no es una crónica exacta: la afrenta de Corpes es ficción.</div>'''),
    ],
    reel='l3-t8-medieval', sim=('metrica', 'Medidor de versos', 'Escribe un verso o elige uno de autores clásicos: verás las sílabas, las sinalefas, el ajuste por la última palabra y el nombre del verso.'),
    ejemplos=[
        dict(t='Medir un verso', enun='Mide: «Recuerde el alma dormida».',
             sol=r'''<p>Re-cuer-de~el-al-ma-dor-mi-da: «de el» forma sinalefa. Ocho sílabas, palabra final llana.</p><p class="sol-ok">Octosílabo (arte menor).</p>'''),
        dict(t='Comentar épica', enun='¿Qué rasgos del Cid aparecen en «¡Dios, qué buen vasallo, si oviesse buen señor!»?',
             sol=r'''<p>Exclamación que muestra la opinión del pueblo: el Cid es leal y virtuoso, pero el rey no lo trata con justicia. Tono juglaresco y apelación al público.</p><p class="sol-ok">Lealtad del héroe y crítica implícita al rey.</p>'''),
        dict(t='Tópicos de Manrique', enun='Explica la idea de «Nuestras vidas son los ríos / que van a dar en la mar, / que es el morir».',
             sol=r'''<p>Metáfora: la vida es un río y la muerte el mar donde todos acaban, ricos y pobres.</p><p class="sol-ok">Tópico de la muerte igualadora y fugacidad de la vida.</p>'''),
    ],
    test=[
        dict(q='La cuaderna vía tiene…', o=[('4 versos alejandrinos monorrimos', True, '14 sílabas, rima consonante.'), ('versos octosílabos asonantes', False, 'Es el romance.'), ('versos irregulares', False, 'Es la épica.'), ('endecasílabos', False, 'Renacimiento.')]),
        dict(q='El autor de La Celestina es…', o=[('Fernando de Rojas', True, 'Sobre un primer acto anónimo.'), ('Jorge Manrique', False, 'No.'), ('Berceo', False, 'No.'), ('don Juan Manuel', False, 'No.')]),
        dict(q='El conde Lucanor es una obra…', o=[('de cuentos con moraleja', True, 'Exempla.'), ('épica', False, 'No.'), ('teatral', False, 'No.'), ('lírica', False, 'No.')]),
        dict(q='Las jarchas están escritas en…', o=[('mozárabe', True, 'Romance de al-Ándalus.'), ('latín', False, 'No.'), ('gallego', False, 'Las cantigas.'), ('catalán', False, 'No.')]),
    ],
    trucos=['Sinalefa: vocal final + vocal inicial = una sílaba.', 'Aguda +1, esdrújula −1.', 'Sitúa siempre la obra: siglo, género, corriente.'],
    errores=['Contar sílabas gramaticales sin sinalefas.', 'Confundir juglaría y clerecía.', 'Decir que La Celestina es una novela.'],
    videos=[('2FpnT8ELUTc', 'El Cantar de mio Cid: resumen y explicación de los tres cantares', 'Juanma te lo cuenta')],
    mas=r'''<p>Lee el romance «Abenámar» o el del «Conde Arnaldos» y compáralo con una canción narrativa actual: ¿qué recursos de repetición comparten?</p>''',
)
