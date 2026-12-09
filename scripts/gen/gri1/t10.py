from svgs import *
from ._fig import tabla


def figs():
    rows = [('ἀ-/ἀν-', 'sin, no: ateo, anarquía, anemia', AC), ('ἀντι-', 'contra: antibiótico, antídoto', C2), ('ἐπι-', 'sobre: epidermis, epicentro', C3),
            ('ὑπερ- / ὑπο-', 'encima / debajo: hipertensión, hipotermia', C4), ('συν- / συμ-', 'con: síntesis, simpatía', C5), ('δυσ-', 'mal: dislexia, disfunción', C6),
            ('-λογία', 'estudio: biología, geología', AC), ('-ιτις', 'inflamación: otitis, faringitis', C2), ('-ισμός / -ιστής', 'doctrina / persona: atletismo, ciclista', C3)]
    f1 = tabla(rows, x2=120, size=12, label='Prefijos y sufijos')
    rows2 = [('ἀστρο- + -ναύτης', 'navegante de los astros: astronauta', AC), ('τῆλε + φωνή', 'voz a lo lejos: teléfono', C2), ('μικρός + σκοπέω', 'mirar lo pequeño: microscopio', C3),
             ('φῶς + σύνθεσις', 'composición con luz: fotosíntesis', C4), ('ἵππος + ποταμός', 'caballo de río: hipopótamo', C5), ('δεινός + σαῦρος', 'lagarto terrible: dinosaurio', C6)]
    f2 = tabla(rows2, x2=150, size=12, label='Compuestos')
    return [('Prefijos y sufijos', f1, 'Conocer una veintena de prefijos y sufijos griegos permite descifrar cientos de palabras científicas.'),
            ('Palabras compuestas', f2, 'El griego une raíces con facilidad; la ciencia moderna sigue creando palabras así.')]


T = dict(
    n=10, id='lexico', titulo='Léxico: helenismos, raíces y palabras compuestas', bloque='Léxico', saberes=['B1'],
    objetivo='Reconocer helenismos en el castellano y en otras lenguas, segmentar palabras en raíces, prefijos y sufijos de origen griego, deducir el significado de términos científicos y distinguir los helenismos que llegaron por el latín de los creados en época moderna.',
    flash=[
        'Helenismo: palabra de origen griego (teatro, biología, teléfono).',
        'Muchos llegaron por el latín; otros se crearon en los siglos XVIII-XX para la ciencia.',
        'Raíces: bio- vida, geo- tierra, grafo escribir, logo estudio, fono sonido, crono tiempo.',
        'Prefijos: a(n)- sin, anti- contra, hiper- encima, hipo- debajo, syn- con.',
        'Sufijos: -logía, -itis, -ismo, -ista, -terapia, -fobia.',
    ],
    cero=[
        'Hablas griego sin darte cuenta cada día.',
        'La medicina, la ciencia y la tecnología usan raíces griegas.',
        'Si sabes las piezas, entiendes palabras que nunca has visto.',
    ],
    fondo=[
        ('Cómo llegaron los helenismos', r'''<p>Hay helenismos de tres épocas. Los <b>antiguos</b>, que el latín tomó del griego y pasaron al castellano por herencia o como cultismos: escuela (σχολή, «ocio, estudio»), iglesia (ἐκκλησία, «asamblea»), cuerda (χορδή). Los <b>cultismos</b> tomados de textos griegos en el Renacimiento: filosofía, democracia, poesía. Y los <b>neologismos</b> científicos creados desde el siglo XVIII uniendo raíces griegas: oxígeno, telégrafo, dinosaurio, fotografía, cibernética. Por eso la ciencia de todo el mundo comparte vocabulario.</p>'''),
        ('Raíces más productivas', r'''<p>Algunas raíces aparecen en cientos de palabras: <b>βίος</b> vida (biología, antibiótico), <b>γῆ</b> tierra (geografía), <b>γράφω</b> escribir (caligrafía), <b>λόγος</b> palabra, estudio (diálogo, zoología), <b>φωνή</b> sonido (sinfonía), <b>χρόνος</b> tiempo (cronómetro), <b>ψυχή</b> alma (psicología), <b>δῆμος</b> pueblo (democracia, epidemia), <b>κράτος</b> poder (aristocracia), <b>ἀρχή</b> mando y principio (monarquía, arqueología), <b>πόλις</b> ciudad (política), <b>φίλος</b> amigo (filosofía), <b>φόβος</b> miedo (claustrofobia), <b>ὕδωρ</b> agua (hidratar), <b>θεός</b> dios (teología).</p>'''),
        ('Prefijos y sufijos', r'''<p>Los <b>prefijos</b> suelen ser preposiciones o partículas: <b>ἀ(ν)-</b> privativa «sin» (ateo, anemia), <b>ἀντί</b> «contra», <b>ἐπί</b> «sobre», <b>ὑπέρ</b> «por encima», <b>ὑπό</b> «por debajo», <b>σύν</b> «con» (que se convierte en sim- ante p, b: simpatía), <b>δυσ-</b> «mal, con dificultad», <b>εὖ</b> «bien» (eufonía), <b>περί</b> «alrededor», <b>μετά</b> «cambio, después». Los <b>sufijos</b> forman familias: <b>-ία</b> (filosofía), <b>-ικός</b> > -ico (lógico), <b>-ιτις</b> > -itis (inflamación), <b>-ωσις</b> > -osis (enfermedad, proceso), <b>-ισμός</b> > -ismo, <b>-ιστής</b> > -ista.</p>
<div class="box trap"><b>Cuidado</b> hipo- (ὑπό, «debajo») e hipo- (ἵππος, «caballo») suenan igual: hipotermia no tiene nada que ver con hipódromo.</div>'''),
        ('Helenismos en el lenguaje de todos los días', r'''<p>Muchas expresiones vienen de la cultura griega: un trabajo <b>titánico</b>, el <b>talón de Aquiles</b>, un <b>maratón</b>, una <b>odisea</b>, la <b>caja de Pandora</b>, el <b>pánico</b> (del dios Pan), un <b>mentor</b> (el consejero de Telémaco). También nombres de marcas, planetas y misiones espaciales: Apolo, Hermes, Gaia. Reconocerlos es entender mejor lo que leemos y oímos.</p>'''),
    ],
    reel='gri1-t10-lexico', sim=('raices', 'Explorador de raíces', 'Elige una raíz griega y descubre sus derivados castellanos, con el análisis de un ejemplo.'),
    ejemplos=[
        dict(t='Segmentar', enun=r'''<p>Explica el significado etimológico de <b>anfiteatro, hemiciclo, polígono</b>.</p>''',
             sol=r'''<p><b>anfi-teatro</b>: ἀμφί «a ambos lados, alrededor» + θέατρον «lugar para mirar»: gradas alrededor. <b>hemi-ciclo</b>: ἡμι- «medio» + κύκλος «círculo». <b>polí-gono</b>: πολύς «mucho» + γωνία «ángulo».</p>'''),
        dict(t='Deducir', enun=r'''<p>Sin diccionario, ¿qué significan <b>hidrofobia</b>, <b>cronobiología</b> y <b>disfonía</b>?</p>''',
             sol=r'''<p><b>hidrofobia</b>: miedo al agua (ὕδωρ + φόβος). <b>cronobiología</b>: estudio de los ritmos de los seres vivos a lo largo del tiempo (χρόνος + βίος + λόγος). <b>disfonía</b>: alteración de la voz (δυσ- + φωνή).</p>'''),
        dict(t='Familia léxica', enun=r'''<p>Forma tres palabras con <b>-cracia</b> y explica su sentido.</p>''',
             sol=r'''<p><b>democracia</b> (poder del pueblo, δῆμος), <b>aristocracia</b> (poder de los mejores, ἄριστος), <b>autocracia</b> (poder de uno solo, αὐτός «uno mismo»). También teocracia, burocracia (híbrido con el francés <i>bureau</i>).</p>'''),
    ],
    test=[
        dict(q='En «ateo», la a- significa…', o=[
            ('Sin, no (privativa)', True, 'ἀ- + θεός.'),
            ('Hacia', False, 'Eso es latín ad-.'),
            ('Mucho', False, 'No.'),
            ('Antes', False, 'No.')]),
        dict(q='«-itis» indica…', o=[
            ('Inflamación', True, 'otitis, faringitis.'),
            ('Miedo', False, 'Eso es -fobia.'),
            ('Estudio', False, 'Eso es -logía.'),
            ('Tumor', False, 'Eso es -oma.')]),
        dict(q='«Hipopótamo» significa etimológicamente…', o=[
            ('Caballo de río', True, 'ἵππος + ποταμός.'),
            ('Debajo del río', False, 'Ojo con hipo-.'),
            ('Animal grande', False, 'No.'),
            ('Río de caballos', False, 'El orden es al revés.')]),
        dict(q='«Teléfono» une…', o=[
            ('Lejos + sonido', True, 'τῆλε + φωνή.'),
            ('Tela + voz', False, 'No.'),
            ('Tierra + sonido', False, 'Sería geo-.'),
            ('Todo + sonido', False, 'Sería pan-.')]),
    ],
    trucos=['Divide la palabra en piezas y traduce cada una.', 'Haz un fichero con 30 raíces y 15 prefijos: cubren la mayoría de los tecnicismos.', 'Cuidado con los «homófonos»: hipo-/hipo-, ana-/an-.'],
    errores=['Confundir prefijos griegos y latinos (sub-/hipo-, super-/hiper-).', 'Pensar que todos los helenismos son antiguos.', 'Separar mal las piezas (bio-logía, no biol-ogía).'],
    videos=[('meUlIg6aPog', '¿Qué es un helenismo?', 'Bluecinante')],
    mas=r'''<p>Abre el libro de Biología o de Física y anota diez tecnicismos de origen griego. Explica su etimología y comprueba si el significado actual coincide con el original.</p>''',
)
