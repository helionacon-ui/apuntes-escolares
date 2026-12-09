from svgs import *
from ._fig import tabla, rejilla


def figs():
    rows = [('θεός', 'dios: teología, ateo, entusiasmo', AC), ('ζῷον', 'animal: zoología, zodiaco, protozoo', C2), ('βίος', 'vida: biología, biografía, anfibio', C3),
            ('γράφω', 'escribir: caligrafía, gramática, telégrafo', C4), ('λόγος', 'palabra, tratado: lógica, -logía, diálogo', C5), ('ἀρχή', 'mando, principio: oligarquía, arcaico', C6),
            ('δῆμος', 'pueblo: democracia, epidemia, demografía', AC), ('ὕδωρ', 'agua: hidratar, hidroeléctrico', C2), ('χρόνος', 'tiempo: cronómetro, crónico', C3)]
    f1 = tabla(rows, x2=90, size=12, label='Raíces griegas frecuentes')
    cab = ['Significado', 'Ejemplo']
    filas = [('ἀ-, ἀν-', ['sin, no', 'ateo, anemia']), ('ἀντι-', ['contra', 'antídoto']), ('δια-', ['a través', 'diámetro']), ('ἐπι-', ['sobre', 'epidermis']),
             ('ὑπερ-', ['exceso', 'hipertensión']), ('ὑπο-', ['debajo, poco', 'hipodérmico']), ('-ίτις', ['inflamación', 'otitis']), ('-ισμός', ['doctrina', 'platonismo']),
             ('-ία', ['cualidad', 'filosofía'])]
    f2 = rejilla(cab, filas, w0=80, cw=170, size=12, label='Prefijos y sufijos')
    return [('Raíces', f1, 'Con unas cincuenta raíces griegas se entiende buena parte del vocabulario de la ciencia y la medicina.'),
            ('Prefijos y sufijos', f2, 'ἀ- privativa se vuelve ἀν- ante vocal: a-teo, an-alfabeto, an-emia.')]


T = dict(
    n=10, id='lexico', titulo='Léxico griego y helenismos', bloque='Léxico', saberes=['B1'],
    objetivo='Reconocer las raíces, los prefijos y los sufijos griegos más productivos, explicar el significado de helenismos del castellano a partir de sus componentes y dar derivados de una palabra griega, como pide la PAU.',
    flash=[
        'Helenismo: palabra de origen griego, casi siempre llegada a través del latín o creada en la ciencia moderna.',
        'Compuestos: raíz + raíz (demo-cracia, «poder del pueblo»; cali-grafía, «escritura bella»).',
        'Prefijos: ἀ(ν)- «sin», ἀντι- «contra», ἐπι- «sobre», ὑπο- «bajo», περι- «alrededor», συν- «con».',
        'Sufijos: -ίτις (inflamación), -ισμός (doctrina), -ιστής (agente), -ικός (relativo a), -τήριον (lugar).',
        'En la PAU: da dos derivados de cada palabra y explica los componentes y el significado.',
    ],
    cero=[
        'Cada vez que dices teléfono, autobús (en parte), biología o democracia, hablas griego.',
        'Si conoces el significado de las piezas, puedes adivinar palabras que nunca has visto.',
        'Ejemplo: «hipo» (debajo) + «térmico» (calor) = hipotermia, «calor por debajo de lo normal».',
    ],
    fondo=[
        ('Cómo llegaron los helenismos', r'''<p>Hay tres vías: 1) palabras que el latín tomó del griego y pasaron al castellano por evolución popular (κόλαφος > <i>colaphus</i> > golpe; παραβολή > <i>parabola</i> > palabra); 2) cultismos tomados por escrito del latín o del griego en la Edad Media y el Renacimiento (filosofía, teatro, música, poeta); 3) <b>neologismos</b> creados desde el siglo XVIII con raíces griegas para la ciencia y la técnica (oxígeno, telescopio, termómetro, cinematógrafo, electrocardiograma). En la Región de Murcia hay helenismos en nombres de lugares de interés: Museo (μουσεῖον, «lugar de las Musas»), Teatro (θέατρον, «lugar para mirar»), biblioteca (βιβλιοθήκη, «depósito de libros»).</p>'''),
        ('Raíces más productivas', r'''<p>Algunas que conviene dominar: ἄνθρωπος (hombre: antropología), αὐτός (mismo: autónomo), βίος (vida), γῆ (tierra: geografía), γράφω (escribir), δῆμος (pueblo), θεός (dios), ἵππος (caballo: hipódromo), κράτος (poder: democracia), λόγος (palabra, estudio), μικρός / μέγας (pequeño / grande), μόνος (solo), νόμος (ley: autonomía), ὀλίγος (pocos: oligarquía), πᾶς (todo: panorama), πόλις (ciudad: política), σοφία (sabiduría), τέχνη (arte: técnica), φίλος (amigo: filantropía), φόβος (miedo: claustrofobia), φωνή (voz: teléfono), ψυχή (alma: psicología), ζῷον (animal).</p>'''),
        ('Prefijos, sufijos y compuestos', r'''<p>Los <b>prefijos</b> son casi siempre preposiciones (ἀνα-, ἀντι-, ἀπο-, δια-, ἐκ-, ἐν-, ἐπι-, κατα-, μετα-, παρα-, περι-, προ-, συν-, ὑπερ-, ὑπο-) o partículas como la ἀ- privativa, εὐ- («bien»: eufonía) y δυσ- («mal»: dislexia). Los <b>sufijos</b> forman sustantivos (-ία, -σις: análisis; -μα: problema; -τής: atleta), adjetivos (-ικός: técnico) y verbos (-ίζω > -izar: bautizar). En medicina: -ίτις (inflamación: gastritis), -ωμα (tumor: carcinoma), -αλγία (dolor: neuralgia), -εκτομία (extirpación: apendicectomía).</p>'''),
        ('La pregunta de léxico en la PAU', r'''<p>Suele tener dos partes. 1) Dar <b>dos derivados</b> castellanos de dos palabras griegas y explicar su significado: θεός → teología («estudio de Dios»), ateo («sin dios»), entusiasmo («tener un dios dentro»). 2) <b>Comentar dos helenismos</b> indicando su significado y los componentes griegos: <i>caligrafía</i> = καλός («bello») + γράφω («escribir»): «arte de escribir con letra bella»; <i>oligarquía</i> = ὀλίγος («pocos») + ἀρχή («mando»): «gobierno de unos pocos». Escribe siempre la palabra griega, su significado y la relación con el sentido actual.</p>
<div class="box trap"><b>Cuidado</b> No todo lo que empieza por «hipo-» viene de ὑπό: hipódromo e hipopótamo vienen de ἵππος, «caballo».</div>'''),
    ],
    reel='g-t10-lexico', sim=('raices', 'Construye helenismos', 'Elige una raíz griega y descubre su significado y los helenismos que forma.'),
    ejemplos=[
        dict(t='Derivados', enun=r'''<p>Indica dos derivados de θεός y de ζῷον y explica su significado.</p>''',
             sol=r'''<p><b>θεός</b> («dios»): <i>teología</i> (θεός + λόγος, «estudio de Dios»); <i>politeísmo</i> (πολύς + θεός, «creencia en muchos dioses»). <b>ζῷον</b> («animal, ser vivo»): <i>zoología</i> («estudio de los animales»); <i>zodiaco</i> (ζῳδιακός, «círculo de figuras de animales»).</p>'''),
        dict(t='Helenismos', enun=r'''<p>Explica: <i>democracia</i> y <i>epidemia</i>.</p>''',
             sol=r'''<p><b>Democracia</b>: δῆμος («pueblo») + κράτος («poder»): «sistema en que el poder reside en el pueblo». <b>Epidemia</b>: ἐπί («sobre») + δῆμος: «enfermedad que cae sobre un pueblo», que afecta a muchas personas a la vez en un lugar.</p>'''),
        dict(t='Palabras de la ciencia', enun=r'''<p>Explica: <i>hidrógeno</i>, <i>termómetro</i>, <i>fotosíntesis</i>.</p>''',
             sol=r'''<p><b>Hidrógeno</b>: ὕδωρ («agua») + γεν- («engendrar»): «que genera agua». <b>Termómetro</b>: θερμός («caliente») + μέτρον («medida»). <b>Fotosíntesis</b>: φῶς, φωτός («luz») + σύνθεσις («composición»): «síntesis por medio de la luz».</p>'''),
    ],
    test=[
        dict(q='Oligarquía significa…', o=[
            ('Gobierno de unos pocos', True, 'ὀλίγος + ἀρχή.'),
            ('Gobierno de los mejores', False, 'Aristocracia.'),
            ('Gobierno del pueblo', False, 'Democracia.'),
            ('Gobierno de uno', False, 'Monarquía.')]),
        dict(q='El sufijo -ίτις indica…', o=[
            ('Inflamación', True, 'Otitis, gastritis.'),
            ('Dolor', False, '-algia.'),
            ('Tumor', False, '-oma.'),
            ('Estudio', False, '-logía.')]),
        dict(q='Hipódromo viene de…', o=[
            ('ἵππος (caballo) + δρόμος (carrera)', True, 'No de ὑπό.'),
            ('ὑπό + δρόμος', False, 'No.'),
            ('ὕπνος (sueño)', False, 'No.'),
            ('ὑγιής', False, 'No.')]),
        dict(q='Caligrafía tiene los componentes…', o=[
            ('καλός + γράφω', True, '«Escritura bella».'),
            ('κάλαμος + γράφω', False, 'No.'),
            ('κάλλος + γράμμα', False, 'Casi, pero el segundo es γράφω.'),
            ('καλέω + γράφω', False, 'No.')]),
    ],
    trucos=['Escribe la palabra griega con su significado antes de explicar el helenismo.', 'Divide el helenismo en piezas: prefijo + raíz + sufijo.', 'Relaciona el significado literal con el actual.'],
    errores=['Dar como derivado una palabra latina (p. ej. «divino» de θεός).', 'Confundir ἵππος con ὑπό.', 'Olvidar explicar el significado actual.'],
    videos=[('meUlIg6aPog', '¿Qué es un helenismo?', 'Bluecinante')],
    mas=r'''<p>El <a href="https://dicciomed.usal.es/" rel="noopener" target="_blank">Diccionario médico-biológico, histórico y etimológico (Universidad de Salamanca)</a> explica el origen griego de miles de términos científicos.</p>''',
)
