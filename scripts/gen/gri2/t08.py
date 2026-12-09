from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['+ genitivo', '+ dativo', '+ acusativo']
    filas = [('ἐν / εἰς', ['—', 'ἐν: en (dónde)', 'εἰς: a, hacia']), ('ἐκ, ἀπό', ['de, desde', '—', '—']), ('σύν', ['—', 'con', '—']),
             ('πρός', ['de parte de', 'junto a', 'hacia, contra']), ('παρά', ['de parte de', 'junto a, en casa de', 'hacia, a lo largo']),
             ('ὑπό', ['por (agente)', 'bajo', 'bajo (movimiento)']), ('διά', ['a través de', '—', 'a causa de']), ('μετά', ['con', '—', 'después de']),
             ('περί', ['acerca de', '—', 'alrededor de']), ('ἐπί', ['sobre', 'junto a, por', 'contra, hacia']), ('κατά', ['contra, bajo', '—', 'según, por'])]
    f1 = rejilla(cab, filas, w0=70, cw=130, size=11.5, label='Preposiciones')
    rows = [('Nominativo', 'sujeto, atributo', AC), ('Vocativo', 'llamada: ὦ ἄνδρες Ἀθηναῖοι', C2), ('Acusativo', 'CD; extensión (τρεῖς ἡμέρας); relación (πόδας ὠκύς)', C3),
            ('Genitivo', 'CN; partitivo; comparación; separación; tiempo (νυκτός)', C4), ('Dativo', 'CI; instrumento; tiempo (τῇ ὑστεραίᾳ); posesión con εἰμί', C5)]
    f2 = tabla(rows, x2=120, size=12, label='Funciones de los casos')
    return [('Preposiciones y casos', f1, 'Una misma preposición cambia de significado según el caso: πρὸς τὴν πόλιν, «hacia la ciudad»; πρὸς τῇ πόλει, «junto a la ciudad».'),
            ('Funciones', f2, 'Sin ablativo, el genitivo expresa el origen y la separación y el dativo, el instrumento y el lugar.')]


T = dict(
    n=8, id='casos', titulo='Sintaxis de los casos y preposiciones', bloque='Sintaxis', saberes=['A4'],
    objetivo='Identificar las funciones de cada caso, traducir las preposiciones según el caso que rigen y analizar la oración simple (sujeto, predicado, atributo, complementos).',
    flash=[
        'Acusativo: CD, dirección con preposición, extensión en el tiempo y en el espacio, acusativo de relación.',
        'Genitivo: complemento del nombre, partitivo, de comparación, de separación, de precio, de tiempo.',
        'Dativo: CI, instrumento, modo, tiempo determinado, posesivo con εἰμί, de interés.',
        'ἐν + dativo (en), εἰς + acusativo (hacia), ἐκ/ἀπό + genitivo (desde).',
        'Oración nominal: el verbo εἰμί se omite a menudo: σοφὸς ὁ ἀνήρ.',
    ],
    cero=[
        'Cada caso tiene una función principal y otras secundarias.',
        'Las preposiciones ayudan: dicen el matiz exacto (lugar, causa, compañía).',
        'Si dudas, pregúntate: ¿qué pide el verbo? ¿Quién hace la acción? ¿Dónde?',
    ],
    fondo=[
        ('Nominativo, vocativo y acusativo', r'''<p>El <b>nominativo</b> es el caso del sujeto y del atributo (con εἰμί, γίγνομαι, καλοῦμαι). El <b>vocativo</b> se usa para llamar, a menudo con ὦ: ὦ Σώκρατες. El <b>acusativo</b> es el complemento directo; con verbos de movimiento y preposición indica <b>dirección</b> (εἰς τὴν πόλιν); sin preposición expresa la <b>extensión</b> en el tiempo o el espacio (τρεῖς ἡμέρας ἔμεινε, «se quedó tres días») y la <b>relación</b> («en cuanto a»): πόδας ὠκὺς Ἀχιλλεύς, «Aquiles, rápido de pies». Algunos verbos llevan <b>doble acusativo</b> (διδάσκω τοὺς παῖδας τὴν μουσικήν, «enseño música a los niños»).</p>'''),
        ('Genitivo', r'''<p>Además de <b>complemento del nombre</b> (ἡ τοῦ πατρὸς οἰκία), tiene usos que en latín cubre el ablativo: <b>separación</b> u origen (ἀπέχει τῆς θαλάττης, «dista del mar»), <b>comparación</b> (μείζων τοῦ ἀδελφοῦ, «mayor que su hermano»). También es <b>partitivo</b> (πολλοὶ τῶν στρατιωτῶν, «muchos de los soldados»), de <b>precio</b> (πέντε δραχμῶν, «por cinco dracmas»), de <b>tiempo</b> dentro del cual (νυκτός, «de noche») y complemento de verbos como ἄρχω («mandar»), ἀκούω (de persona) o ἐπιθυμέω («desear»).</p>'''),
        ('Dativo', r'''<p>El <b>complemento indirecto</b> (δίδωμι τῷ παιδί), y además: <b>instrumento</b> y medio (λίθοις βάλλειν, «tirar piedras», literalmente «golpear con piedras»), <b>modo</b> (σιγῇ, «en silencio»), <b>causa</b> (φόβῳ, «por miedo»), <b>tiempo</b> determinado (τῇ ὑστεραίᾳ, «al día siguiente»), <b>posesión</b> con εἰμί (ἔστι μοι ἵππος, «tengo un caballo») e <b>interés</b> («para»). Es complemento de verbos como πιστεύω («confiar en»), πείθομαι («obedecer»), βοηθέω («ayudar») y ἕπομαι («seguir»), y de adjetivos como ὅμοιος («semejante»).</p>'''),
        ('Preposiciones', r'''<p>Con un solo caso: <b>ἐν</b> y <b>σύν</b> (dativo), <b>εἰς</b> (acusativo), <b>ἐκ/ἐξ</b>, <b>ἀπό</b>, <b>πρό</b>, <b>ἀντί</b> (genitivo). Con dos: <b>διά</b> (G «a través de»; Ac «a causa de»), <b>μετά</b> (G «con»; Ac «después de»), <b>περί</b> (G «acerca de»; Ac «alrededor de»), <b>κατά</b> (G «contra, bajo»; Ac «según, por, durante»), <b>ὑπέρ</b> (G «en defensa de»; Ac «más allá de»). Con tres: <b>πρός</b>, <b>παρά</b>, <b>ἐπί</b>, <b>ὑπό</b> (ver la tabla). Muchas son también <b>prefijos</b> verbales y de helenismos: dia-gnóstico, peri-metro, hipo-tensión.</p>
<div class="box trap"><b>Cuidado</b> ὑπό + genitivo con un verbo pasivo es el complemento agente («por»); con un verbo activo puede significar «bajo» o «a causa de».</div>'''),
    ],
    reel='g-t8-casos', sim=('casos', '¿Qué función tiene?', 'Decide la función del caso o de la preposición destacados.'),
    ejemplos=[
        dict(t='Dativo', enun=r'''<p>Traduce: τῇ ὑστεραίᾳ ὁ Κῦρος τοῖς στρατιώταις μισθὸν ἔδωκεν.</p>''',
             sol=r'''<p>τῇ ὑστεραίᾳ: dativo de tiempo; τοῖς στρατιώταις: CI; μισθόν: CD; ἔδωκεν, aoristo de δίδωμι. «Al día siguiente Ciro dio la paga a los soldados».</p>'''),
        dict(t='Genitivo', enun=r'''<p>Traduce: πολλοὶ τῶν Ἑλλήνων ἀπὸ τῆς θαλάττης ἀπῆλθον.</p>''',
             sol=r'''<p>πολλοί, sujeto; τῶν Ἑλλήνων, genitivo partitivo; ἀπὸ τῆς θαλάττης, origen. «Muchos de los griegos se alejaron del mar».</p>'''),
        dict(t='Preposiciones', enun=r'''<p>Traduce: μετὰ τὴν μάχην οἱ στρατιῶται μετὰ τοῦ στρατηγοῦ εἰς τὴν πόλιν ἦλθον.</p>''',
             sol=r'''<p>μετὰ τὴν μάχην: μετά + acusativo, «después de la batalla»; μετὰ τοῦ στρατηγοῦ: μετά + genitivo, «con el general»; εἰς τὴν πόλιν: dirección. «Después de la batalla los soldados fueron a la ciudad con el general».</p>'''),
    ],
    test=[
        dict(q='τρεῖς ἡμέρας (sin preposición) expresa…', o=[
            ('Duración: durante tres días', True, 'Acusativo de extensión.'),
            ('Fecha concreta', False, 'Eso es dativo.'),
            ('Dirección', False, 'Necesitaría preposición.'),
            ('Complemento directo', False, 'No hay verbo transitivo.')]),
        dict(q='διὰ τὸν φόβον significa…', o=[
            ('A causa del miedo', True, 'διά + acusativo.'),
            ('A través del miedo', False, 'Sería διὰ τοῦ φόβου.'),
            ('Con miedo', False, 'No.'),
            ('Contra el miedo', False, 'No.')]),
        dict(q='ἔστι μοι ἵππος significa…', o=[
            ('Tengo un caballo', True, 'Dativo posesivo.'),
            ('Soy un caballo', False, 'No.'),
            ('El caballo es para mí', False, 'Literal pero no natural.'),
            ('Veo un caballo', False, 'No.')]),
        dict(q='El genitivo griego asume funciones del ablativo latino como…', o=[
            ('Separación y comparación', True, 'ἀπέχει τῆς θαλάττης; μείζων τοῦ ἀδελφοῦ.'),
            ('Instrumento', False, 'Eso lo asume el dativo.'),
            ('Tiempo determinado', False, 'Dativo.'),
            ('Agente sin preposición', False, 'No.')]),
    ],
    trucos=['Con preposición, mira el caso antes de traducir.', 'Dativo de tiempo = fecha; acusativo de tiempo = duración; genitivo = dentro de.', 'Si el verbo es pasivo, ὑπό + genitivo es el agente.'],
    errores=['Traducir siempre μετά como «con».', 'Olvidar el dativo posesivo con εἰμί.', 'Confundir ἐν (dónde) con εἰς (adónde).'],
    videos=[],
    mas=r'''<p>Fíjate en los prefijos griegos de las palabras científicas: ana-tomía, dia-gnóstico, epi-demia, hipo-tálamo, para-sito, peri-carpio. El <a href="https://dle.rae.es/" rel="noopener" target="_blank">diccionario de la RAE</a> da la etimología de cada uno.</p>''',
)
