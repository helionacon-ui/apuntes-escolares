from svgs import *
from ._fig import rejilla


def figs():
    cab = ['1.ª', '2.ª m.', '2.ª n.', '3.ª', '3.ª n.', '4.ª', '5.ª']
    filas = [('N sg', ['-a', '-us/-er', '-um', '—', '—', '-us', '-es']), ('Ac sg', ['-am', '-um', '-um', '-em', '= N', '-um', '-em']), ('G sg', ['-ae', '-i', '-i', '-is', '-is', '-us', '-ei']),
             ('D sg', ['-ae', '-o', '-o', '-i', '-i', '-ui', '-ei']), ('Ab sg', ['-a', '-o', '-o', '-e', '-e', '-u', '-e']),
             ('N pl', ['-ae', '-i', '-a', '-es', '-a', '-us', '-es']), ('Ac pl', ['-as', '-os', '-a', '-es', '-a', '-us', '-es']), ('G pl', ['-arum', '-orum', '-orum', '-um/-ium', '-um/-ium', '-uum', '-erum']),
             ('D/Ab pl', ['-is', '-is', '-is', '-ibus', '-ibus', '-ibus', '-ebus'])]
    f1 = rejilla(cab, filas, w0=66, cw=70, label='Desinencias de las cinco declinaciones')
    cab = ['Positivo', 'Comparativo', 'Superlativo']
    filas = [('altus', ['alto', 'altior, -ius', 'altissimus']), ('fortis', ['fuerte', 'fortior, -ius', 'fortissimus']), ('pulcher', ['bello', 'pulchrior', 'pulcherrimus']),
             ('facilis', ['fácil', 'facilior', 'facillimus']), ('bonus', ['bueno', 'melior', 'optimus']), ('malus', ['malo', 'peior', 'pessimus']), ('magnus', ['grande', 'maior', 'maximus'])]
    f2 = rejilla(cab, filas, w0=70, cw=120, label='Grados del adjetivo')
    return [('Las cinco declinaciones', f1, 'El vocativo coincide con el nominativo salvo en la 2.ª en -us (domine). Los neutros tienen siempre N = Ac y el plural en -a.'),
            ('Comparativos y superlativos', f2, 'Comparativo en -ior, -ius (3.ª declinación); superlativo en -issimus. Los irregulares hay que aprenderlos.')]


T = dict(
    n=2, id='nombre', titulo='Morfología nominal: declinaciones y adjetivos', bloque='Morfología', saberes=['A1'],
    objetivo='Reconocer con seguridad las formas de las cinco declinaciones, los dos grupos de adjetivos y los grados de comparación, y enunciar cualquier sustantivo o adjetivo para buscarlo en el diccionario.',
    flash=[
        'Cinco declinaciones, que se distinguen por el genitivo singular: -ae, -i, -is, -us, -ei.',
        'Los neutros: nominativo = acusativo, y en plural siempre en -a.',
        'La 3.ª declinación tiene temas en consonante (consul) y en -i (civis: gen. pl. civium).',
        'Adjetivos de 2 tipos: 2.ª-1.ª (bonus, -a, -um) y 3.ª (fortis, -e; felix, -icis; acer, acris, acre).',
        'Comparativo -ior, -ius + quam o ablativo; superlativo -issimus (y -errimus, -illimus); irregulares: melior, optimus.',
    ],
    cero=[
        'Declinar es cambiar la terminación de una palabra según su función.',
        'Si aprendes bien la tabla de desinencias, el 80 % del análisis morfológico está hecho.',
        'El adjetivo concuerda con su sustantivo en género, número y caso, pero no siempre tiene la misma terminación.',
    ],
    fondo=[
        ('Primera y segunda declinación', r'''<p>La <b>1.ª</b> (genitivo en <i>-ae</i>) agrupa sobre todo femeninos: <i>rosa, -ae</i>; algunos masculinos por su significado: <i>nauta, poeta, agricola</i>. La <b>2.ª</b> (genitivo en <i>-i</i>) tiene masculinos en <i>-us</i> (<i>dominus</i>) y en <i>-er</i> (<i>puer, pueri</i>; <i>ager, agri</i>) y neutros en <i>-um</i> (<i>templum</i>). Formas a vigilar: el vocativo <i>domine</i>; el genitivo plural <i>-orum</i>; el dativo y ablativo plural <i>-is</i>, igual en ambas declinaciones; y el locativo de nombres de ciudad (<i>Romae</i>, «en Roma»).</p>'''),
        ('Tercera declinación', r'''<p>Es la más variada (genitivo en <i>-is</i>). El nominativo singular cambia mucho, así que hay que partir del genitivo para hallar el tema: <i>rex, regis</i>; <i>miles, militis</i>; <i>corpus, corporis</i> (neutro); <i>iter, itineris</i>. Hay <b>temas en consonante</b> (genitivo plural <i>-um</i>: <i>regum</i>) y <b>temas en -i</b> (genitivo plural <i>-ium</i>: <i>civis, civium</i>; <i>urbs, urbium</i>; neutros en <i>-e, -al, -ar</i> como <i>mare, maria</i>, con ablativo singular en <i>-i</i>). El acusativo plural <i>-es</i> coincide con el nominativo: decide el verbo.</p>'''),
        ('Cuarta y quinta declinación', r'''<p>La <b>4.ª</b> (genitivo <i>-us</i>) tiene masculinos y femeninos en <i>-us</i> (<i>exercitus, senatus, manus</i> f., <i>domus</i> f.) y algunos neutros en <i>-u</i> (<i>cornu</i>). Cuidado: <i>-us</i> puede ser nominativo singular, genitivo singular, nominativo o acusativo plural. La <b>5.ª</b> (genitivo <i>-ei</i>) es pequeña y casi toda femenina: <i>res, rei</i>; <i>dies, diei</i> (masculino; femenino cuando es «fecha»); <i>spes, fides, acies</i>. <i>Res publica</i> se declina en las dos partes: <i>rei publicae</i>.</p>'''),
        ('Adjetivos y grados', r'''<p>Adjetivos de la <b>2.ª-1.ª</b>: <i>bonus, -a, -um</i>; <i>liber, -era, -erum</i>; <i>pulcher, -chra, -chrum</i>. De la <b>3.ª</b>: de tres terminaciones (<i>acer, acris, acre</i>), de dos (<i>fortis, forte</i>) y de una (<i>felix, felicis</i>; <i>prudens, -entis</i>), con ablativo en <i>-i</i> y genitivo plural en <i>-ium</i>. El <b>comparativo</b> de superioridad se forma con <i>-ior</i> (m. y f.) e <i>-ius</i> (n.): <i>altior, altius</i>; se declina por la 3.ª (consonántica). El segundo término va con <i>quam</i> en el mismo caso o en <b>ablativo</b> sin <i>quam</i>: <i>Marcus altior Paulo est</i>. El <b>superlativo</b>: <i>-issimus</i>; <i>-errimus</i> en los acabados en <i>-er</i> (<i>pulcherrimus</i>); <i>-illimus</i> en seis en <i>-ilis</i> (<i>facillimus</i>). Irregulares: <i>bonus, melior, optimus</i>; <i>malus, peior, pessimus</i>; <i>magnus, maior, maximus</i>; <i>parvus, minor, minimus</i>; <i>multus, plus, plurimus</i>.</p>
<div class="box trap"><b>Cuidado</b> <i>maior</i> no es «mayor de edad»: es el comparativo de <i>magnus</i>, «más grande».</div>'''),
    ],
    reel='l-t2-nombre', sim=('declina', 'Declinador', 'Elige un sustantivo y verás su declinación completa con los casos destacados. Pon a prueba tu memoria ocultando las formas.'),
    ejemplos=[
        dict(t='Análisis', enun=r'''<p>Analiza morfológicamente: <i>urbium</i>, <i>itinere</i>, <i>manibus</i>, <i>rerum</i>, <i>templa</i>.</p>''',
             sol=r'''<p><i>urbium</i>: genitivo plural de <i>urbs, urbis</i> f. (3.ª, tema en -i). <i>itinere</i>: ablativo singular de <i>iter, itineris</i> n. (3.ª). <i>manibus</i>: dativo o ablativo plural de <i>manus, -us</i> f. (4.ª). <i>rerum</i>: genitivo plural de <i>res, rei</i> f. (5.ª). <i>templa</i>: nominativo, vocativo o acusativo plural de <i>templum, -i</i> n. (2.ª).</p>'''),
        dict(t='Concordancia', enun=r'''<p>Concierta <i>fortis</i> con <i>miles</i>, <i>corpus</i> y <i>mulier</i> en acusativo singular y en genitivo plural.</p>''',
             sol=r'''<p><b>Acusativo singular</b>: <i>fortem militem</i>; <i>forte corpus</i> (neutro: Ac = N); <i>fortem mulierem</i>. <b>Genitivo plural</b>: <i>fortium militum</i>; <i>fortium corporum</i>; <i>fortium mulierum</i>. El adjetivo de la 3.ª toma <i>-ium</i> aunque el sustantivo lleve <i>-um</i>.</p>'''),
        dict(t='Comparación', enun=r'''<p>Traduce: <i>Nihil est melius quam sapientia. Romani fortiores Gallis erant.</i></p>''',
             sol=r'''<p>«Nada es mejor que la sabiduría» (<i>melius</i>, comparativo neutro de <i>bonus</i>; segundo término con <i>quam</i>). «Los romanos eran más fuertes que los galos» (<i>fortiores</i>, comparativo; <i>Gallis</i>, ablativo de comparación sin <i>quam</i>).</p>'''),
    ],
    test=[
        dict(q='El genitivo plural de civis es…', o=[
            ('civium', True, 'Tema en -i.'),
            ('civum', False, 'Sería tema en consonante.'),
            ('civorum', False, 'No es de la 2.ª.'),
            ('civis', False, 'Es el genitivo singular.')]),
        dict(q='En los neutros, el nominativo plural termina en…', o=[
            ('-a', True, 'templa, corpora, maria.'),
            ('-i', False, 'Masculinos de la 2.ª.'),
            ('-es', False, '3.ª no neutra.'),
            ('-us', False, '4.ª.')]),
        dict(q='El superlativo de pulcher es…', o=[
            ('pulcherrimus', True, 'Los acabados en -er hacen -errimus.'),
            ('pulcherissimus', False, 'No.'),
            ('pulchrior', False, 'Es el comparativo.'),
            ('pulchrissimus', False, 'No.')]),
        dict(q='rei puede ser…', o=[
            ('Genitivo o dativo singular de res', True, '5.ª.'),
            ('Nominativo plural', False, 'res.'),
            ('Ablativo singular', False, 're.'),
            ('Acusativo singular', False, 'rem.')]),
    ],
    trucos=['Enuncia siempre con el genitivo: te dice la declinación y el tema.', 'Si una forma tiene varios análisis, escríbelos todos en el análisis morfológico y elige en la traducción.', 'Los neutros nunca son sujeto en acusativo... pero N y Ac coinciden: mira el verbo.'],
    errores=['Tomar el nominativo de la 3.ª como tema (rex → reg-).', 'Confundir el ablativo de comparación con un ablativo circunstancial.', 'Olvidar que domus y manus son femeninos.'],
    videos=[('pFl6OtpGRhQ', 'Repaso general de las declinaciones', 'LatínOnline.es')],
    mas=r'''<p>Practica las declinaciones en <a href="https://www.culturaclasica.com/" rel="noopener" target="_blank">culturaclasica.com</a>, que tiene ejercicios interactivos de morfología. Haz los de la 3.ª declinación y anota tus errores.</p>''',
)
