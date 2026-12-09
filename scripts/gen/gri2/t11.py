from svgs import *
from ._fig import tabla, eje


def figs():
    rows = [('Ilíada', '24 cantos; la cólera de Aquiles en el último año de la guerra de Troya', AC), ('Odisea', '24 cantos; el regreso de Odiseo a Ítaca (diez años)', C2),
            ('Verso', 'hexámetro dactílico', C3), ('Estilo oral', 'epítetos («Aquiles, el de los pies ligeros»), fórmulas, símiles', C4),
            ('Hesíodo', 'Teogonía (origen de los dioses); Trabajos y días', C5), ('Pervivencia', 'Virgilio, Dante, Joyce (Ulises), Kavafis (Ítaca)', C6)]
    f1 = tabla(rows, x2=110, size=12, label='La épica')
    f2 = eje([(-750, 'Homero (s. VIII)', AC, 0), (-700, 'Hesíodo', C2, 1), (-650, 'Arquíloco', C3, 0), (-600, 'Safo y Alceo', C4, 1),
              (-560, 'Esopo (s. VI)', C5, 0), (-500, 'Anacreonte', C6, 1), (-470, 'Píndaro', AC, 0)], -780, -440, w=520, label='Épica, lírica y fábula')
    return [('Los poemas homéricos', f1, 'Los poemas se transmitieron oralmente por los aedos antes de fijarse por escrito.'),
            ('Cronología', f2, 'La épica narra el pasado heroico; la lírica expresa los sentimientos del poeta; la fábula enseña una moraleja.')]


T = dict(
    n=11, id='epica', titulo='Épica, lírica y fábula', bloque='Literatura', saberes=['C1', 'D1'],
    objetivo='Explicar el argumento, las características y la influencia de los poemas homéricos, conocer a Hesíodo y los principales líricos, y describir la fábula de Esopo: personajes, temas, rasgos del género y pervivencia.',
    flash=[
        'Ilíada: la cólera de Aquiles; Odisea: el regreso de Odiseo. 24 cantos cada una, en hexámetros.',
        'Rasgos homéricos: epítetos, fórmulas repetidas, símiles, catálogos, intervención de los dioses.',
        'Lírica: Safo y Alceo (monódica), Píndaro (coral, epinicios), Arquíloco (yambo), Anacreonte (amor y vino).',
        'Fábula esópica: animales con rasgos humanos, relato breve en prosa y moraleja (ὁ μῦθος δηλοῖ ὅτι…).',
        'Herederos de Esopo: Fedro (latín), La Fontaine, Samaniego e Iriarte.',
    ],
    cero=[
        'La literatura europea empieza con dos poemas: la Ilíada y la Odisea.',
        'Se recitaban de memoria, acompañados de música, mucho antes de escribirse.',
        'Las fábulas de Esopo las conoces seguro: la zorra y las uvas, la cigarra y la hormiga, la liebre y la tortuga.',
    ],
    fondo=[
        ('Homero y la cuestión homérica', r'''<p>Los poemas homéricos se compusieron en Jonia hacia el siglo VIII a. C. a partir de una larga tradición <b>oral</b> de <b>aedos</b> que improvisaban con fórmulas. No se sabe si Homero existió como un único autor: es la «cuestión homérica». Se fijaron por escrito en Atenas en el siglo VI a. C. Están en <b>hexámetro dactílico</b> y en una lengua artificial que mezcla dialectos (jonio, eolio). Rasgos del estilo oral: <b>epítetos</b> («Aquiles, el de los pies ligeros», «la Aurora de dedos de rosa»), <b>fórmulas</b> y escenas típicas que se repiten (banquetes, armaduras, sacrificios), <b>símiles</b> extensos, catálogos y la intervención constante de los <b>dioses</b>.</p>'''),
        ('Ilíada y Odisea', r'''<p>La <b>Ilíada</b> narra unos cincuenta días del último año de la guerra de Troya: Agamenón arrebata a Aquiles su botín, Briseida; Aquiles, ofendido, se retira del combate y los troyanos ponen en apuros a los aqueos. Cuando Héctor mata a Patroclo, amigo de Aquiles, este vuelve a la lucha, mata a Héctor y arrastra su cadáver, hasta que, conmovido por Príamo, se lo devuelve. Temas: la cólera, el honor (τιμή) y la gloria (κλέος), la fragilidad humana. La <b>Odisea</b> cuenta el regreso (νόστος) de Odiseo a Ítaca tras diez años de viaje (cíclope Polifemo, Circe, sirenas, Calipso, los feacios) y la venganza contra los pretendientes de Penélope; empieza con la Telemaquia. Su héroe destaca por la astucia (μῆτις) más que por la fuerza.</p>'''),
        ('Hesíodo y la lírica', r'''<p><b>Hesíodo</b> (hacia 700 a. C.) compone épica didáctica: la <i>Teogonía</i> (origen del mundo y de los dioses, del Caos a Zeus) y <i>Trabajos y días</i> (el valor del trabajo y la justicia, el mito de las edades y de Pandora). La <b>lírica</b> se cantaba con la lira o la flauta. <b>Monódica</b> (una voz): <b>Safo</b> de Lesbos (el amor, la belleza, sus jóvenes compañeras), <b>Alceo</b> (política y banquetes), <b>Anacreonte</b> (amor y placer). <b>Coral</b>: <b>Píndaro</b>, autor de epinicios en honor de los vencedores de los juegos. <b>Yámbica y elegíaca</b>: <b>Arquíloco</b> (sátira, el escudo abandonado), Solón, Tirteo. Su huella llega a Horacio, a Garcilaso y a la poesía amorosa europea.</p>'''),
        ('La fábula de Esopo', r'''<p><b>Esopo</b> (siglo VI a. C.) es, según la tradición, un esclavo frigio que vivió en Samos; sus fábulas se transmitieron oralmente y se recopilaron más tarde en prosa. <b>Personajes</b>: sobre todo animales que encarnan rasgos humanos (la zorra astuta, el león poderoso, el lobo malvado, el asno torpe), también dioses y personas. <b>Estructura</b>: situación inicial, conflicto, desenlace, a menudo con un diálogo final, y una <b>moraleja</b> explícita que suele empezar con ὁ μῦθος δηλοῖ ὅτι («la fábula muestra que…»). <b>Temas</b>: la prudencia, la astucia, la soberbia castigada, el trabajo. <b>Pervivencia</b>: Fedro la pasó al verso latino; después, La Fontaine en Francia y Samaniego e Iriarte en España.</p>
<div class="box trap"><b>Cuidado</b> En la PAU, un tema de literatura debe tener argumento, características del género, autor o autores e influencia posterior: no te quedes solo en el resumen.</div>'''),
    ],
    reel='g-t11-epica', sim=('autores', 'Explorador de autores', 'Elige un autor u obra y repasa su género, sus rasgos y su pervivencia.'),
    ejemplos=[
        dict(t='Tema de PAU', enun=r'''<p>Esquema del tema «Los poemas homéricos: argumento, características e influencia».</p>''',
             sol=r'''<p>1) Autor y contexto: Homero, siglo VIII a. C., tradición oral de aedos, cuestión homérica. 2) Argumentos de la <i>Ilíada</i> (cólera de Aquiles) y la <i>Odisea</i> (regreso de Odiseo). 3) Características: hexámetro, epítetos, fórmulas, símiles, dioses, valores heroicos. 4) Influencia: Virgilio (<i>Eneida</i>), Dante, la novela de aventuras, <i>Ulises</i> de Joyce, el poema «Ítaca» de Kavafis, cine y cómic.</p>'''),
        dict(t='Moraleja', enun=r'''<p>Traduce: ὁ μῦθος δηλοῖ ὅτι πολλάκις ὁ πόνος τῆς φύσεως κρείττων ἐστίν.</p>''',
             sol=r'''<p>Completiva con ὅτι; κρείττων, comparativo de ἀγαθός (o de κρατύς), segundo término en genitivo τῆς φύσεως. «La fábula muestra que a menudo el esfuerzo es más fuerte que la naturaleza» (una moraleja como la de la liebre y la tortuga).</p>'''),
        dict(t='Epíteto', enun=r'''<p>¿Qué es un epíteto homérico? Pon dos ejemplos.</p>''',
             sol=r'''<p>Adjetivo o expresión fija que acompaña a un personaje u objeto siempre que aparece, útil para el aedo porque encaja en el verso: πόδας ὠκὺς Ἀχιλλεύς («Aquiles, el de los pies ligeros»), γλαυκῶπις Ἀθήνη («Atenea, la de ojos de lechuza» o «de ojos brillantes»), ῥοδοδάκτυλος Ἠώς («la Aurora de dedos de rosa»).</p>'''),
    ],
    test=[
        dict(q='El tema central de la Ilíada es…', o=[
            ('La cólera de Aquiles', True, 'Μῆνιν ἄειδε, θεά…'),
            ('El regreso de Odiseo', False, 'Es la Odisea.'),
            ('La fundación de Roma', False, 'Eneida.'),
            ('El origen de los dioses', False, 'Teogonía.')]),
        dict(q='El verso de la épica griega es…', o=[
            ('El hexámetro dactílico', True, 'Seis pies.'),
            ('El trímetro yámbico', False, 'Teatro.'),
            ('El endecasílabo', False, 'Italiano.'),
            ('La prosa', False, 'No.')]),
        dict(q='Píndaro escribió…', o=[
            ('Epinicios en honor de los vencedores de los juegos', True, 'Lírica coral.'),
            ('Fábulas', False, 'Esopo.'),
            ('Tragedias', False, 'No.'),
            ('Historia', False, 'No.')]),
        dict(q='La moraleja de las fábulas esópicas suele empezar…', o=[
            ('ὁ μῦθος δηλοῖ ὅτι…', True, '«La fábula muestra que…».'),
            ('μῆνιν ἄειδε…', False, 'Ilíada.'),
            ('ἄνδρα μοι ἔννεπε…', False, 'Odisea.'),
            ('γνῶθι σεαυτόν', False, 'Delfos.')]),
    ],
    trucos=['Para cualquier tema de literatura: autor, obras, rasgos, ejemplos, influencia.', 'Asocia cada obra con su primera palabra: Ilíada, μῆνιν (cólera); Odisea, ἄνδρα (hombre).', 'Cita al menos dos ejemplos de pervivencia.'],
    errores=['Confundir el argumento de la Ilíada con toda la guerra de Troya (el caballo no aparece en ella).', 'Decir que Esopo escribió en verso.', 'Olvidar la influencia posterior en el tema.'],
    videos=[('J5b7vbC7Eqg', 'De qué trata la Ilíada de Homero (resumen en 9 minutos)', 'RobbyBook')],
    mas=r'''<p>Escucha el comienzo de la <i>Ilíada</i> leído en griego antiguo y consulta el texto en el <a href="https://www.perseus.tufts.edu/hopper/" rel="noopener" target="_blank">Perseus</a>. En la <a href="https://www.bne.es/" rel="noopener" target="_blank">Biblioteca Nacional</a> hay ediciones antiguas de Samaniego para comparar con Esopo.</p>''',
)
