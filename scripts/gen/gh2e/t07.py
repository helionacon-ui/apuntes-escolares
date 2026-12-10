from svgs import *
from ._fig import tabla


def figs():
    rows = [('1243', 'Tratado de Alcaraz: Murcia se somete a Castilla (infante Alfonso)', AC), ('1244', 'Tratado de Almizra: Castilla y Aragón fijan su frontera', C2),
            ('1264-1266', 'revuelta mudéjar; Jaime I de Aragón la sofoca y devuelve Murcia a Castilla', C3), ('1266', 'repartimientos: llegan castellanos, aragoneses y catalanes', C4),
            ('1291', 'la sede del obispado de Cartagena se traslada a Murcia', C5), ('1304', 'Sentencia de Torrellas: Orihuela y Alicante para Aragón', C6)]
    f1 = tabla(rows, x2=100, size=12, label='El reino de Murcia en la Corona de Castilla')
    rows2 = [('Alfonso X', 'el Sabio: leyes, ciencia, Cantigas; su corazón reposa en la catedral de Murcia', AC), ('Concejo', 'gobierno de la ciudad con fueros y privilegios reales', C2),
             ('Frontera', 'con el reino nazarí de Granada: Lorca, Caravaca, Mula', C3), ('Órdenes militares', 'Santiago en el noroeste y en Cieza', C4),
             ('Mudéjares', 'musulmanes en la Arrixaca, arrabal de Murcia', C5), ('Economía', 'huerta, ganadería, seda y lana', C6)]
    f2 = tabla(rows2, x2=140, size=12, label='Gobierno y sociedad')
    return [('Cronología', f1, 'El reino de Murcia fue durante dos siglos frontera entre Castilla, Aragón y Granada.'),
            ('Claves del reino', f2, 'El título de «reino de Murcia» se mantuvo hasta el siglo XIX.')]


T = dict(
    n=7, id='reino-murcia', titulo='El reino de Murcia medieval', bloque='Sociedades y territorios: la Edad Media', saberes=['B9', 'B4', 'C1'],
    objetivo='Explicar cómo se incorporó el reino de Murcia a la Corona de Castilla, describir su repoblación, su sociedad de frontera y la figura de Alfonso X, y reconocer su patrimonio.',
    flash=[
        '1243: Tratado de Alcaraz (protectorado castellano).',
        '1264-1266: revuelta mudéjar; Jaime I la sofoca.',
        'Repoblación con castellanos, aragoneses y catalanes; mudéjares en la Arrixaca.',
        'Alfonso X el Sabio, muy vinculado a Murcia.',
        'Reino fronterizo con Granada hasta 1492.',
    ],
    cero=[
        'La Región de Murcia tiene una historia propia como reino.',
        'Por ser frontera, abundan los castillos: Lorca, Mula, Caravaca.',
        'Aquí convivieron cristianos, musulmanes y judíos.',
    ],
    fondo=[
        ('La incorporación a Castilla', r'''<p>Ante la presión de Castilla y de los nazaríes, el rey musulmán de Murcia aceptó en <b>1243</b> el <b>Tratado de Alcaraz</b> con el infante Alfonso (el futuro Alfonso X): Murcia quedaba bajo protectorado castellano, pagando tributos y con guarniciones en algunas fortalezas. Algunas ciudades, como Cartagena, Lorca o Mula, resistieron y fueron conquistadas. En 1244, el <b>Tratado de Almizra</b> fijó la frontera con la Corona de Aragón. En <b>1264</b> los mudéjares se rebelaron; <b>Jaime I</b> de Aragón, suegro de Alfonso X, ocupó Murcia en <b>1266</b> y la entregó a Castilla.</p>'''),
        ('Repoblación y sociedad', r'''<p>Tras la revuelta, las mejores tierras se <b>repartieron</b> entre pobladores castellanos, aragoneses y catalanes. Muchos musulmanes emigraron a Granada o al norte de África; los que se quedaron, los <b>mudéjares</b>, vivieron en el arrabal de la <b>Arrixaca</b>. También había una importante comunidad judía. La ciudad se gobernaba con un <b>concejo</b>. El reino fue <b>frontera</b> con Granada durante más de dos siglos, con frecuentes cabalgadas y treguas; por eso se reforzaron castillos como los de Lorca, Mula, Aledo o Caravaca.</p>'''),
        ('Alfonso X el Sabio', r'''<p><b>Alfonso X</b> (rey de 1252 a 1284) impulsó el castellano como lengua de cultura y del derecho (las <b>Siete Partidas</b>), la astronomía (<b>Tablas alfonsíes</b>) y la música y la poesía (<b>Cantigas de Santa María</b>, en gallego). En Murcia apoyó la escuela del sabio musulmán al-Riquti, donde estudiaban personas de las tres religiones. Pidió que su corazón y sus entrañas reposaran en Murcia, en la catedral, donde todavía se encuentran.</p>
<div class="box trap"><b>Cuidado</b> El protectorado de 1243 no fue una conquista inmediata de todo el reino: algunas ciudades resistieron y hubo una gran revuelta en 1264.</div>'''),
    ],
    reel='gh2-t7-murcia', sim=('murcia', 'Personajes y lugares del reino de Murcia', 'Elige un personaje o lugar y descubre su papel en la Murcia medieval.'),
    ejemplos=[
        dict(t='Ordenar', enun='Ordena: Torrellas, Alcaraz, revuelta mudéjar, Almizra.',
             sol='<p>Busca las fechas.</p><p class="sol-ok">Alcaraz (1243), Almizra (1244), revuelta mudéjar (1264-1266), Torrellas (1304).</p>'),
        dict(t='Frontera', enun='¿Por qué hay tantos castillos en el reino de Murcia?',
             sol='<p>Piensa en sus vecinos.</p><p class="sol-ok">Porque fue frontera con el reino nazarí de Granada y con Aragón durante mucho tiempo: había que defender el territorio.</p>'),
        dict(t='Alfonso X', enun='Cita tres aportaciones culturales de Alfonso X.',
             sol='<p>Leyes, ciencia y arte.</p><p class="sol-ok">Las Siete Partidas, las Tablas alfonsíes y las Cantigas de Santa María; también el impulso al castellano.</p>'),
    ],
    test=[
        dict(q='El Tratado de Alcaraz es de…', o=[
            ('1243', True, 'Protectorado castellano.'),
            ('1266', False, 'Fin de la revuelta mudéjar.'),
            ('1304', False, 'Torrellas.'),
            ('1492', False, 'No.')]),
        dict(q='La revuelta mudéjar de Murcia fue sofocada por…', o=[
            ('Jaime I de Aragón', True, 'En 1266.'),
            ('Fernando III', False, 'Había muerto en 1252.'),
            ('los Reyes Católicos', False, 'No.'),
            ('Ibn Mardanish', False, 'Es anterior.')]),
        dict(q='En la catedral de Murcia se conserva el corazón de…', o=[
            ('Alfonso X', True, 'Así lo pidió en su testamento.'),
            ('Jaime I', False, 'No.'),
            ('Abderramán II', False, 'No.'),
            ('Isabel la Católica', False, 'No.')]),
        dict(q='Los musulmanes que vivían en reinos cristianos eran…', o=[
            ('mudéjares', True, 'Como los de la Arrixaca.'),
            ('mozárabes', False, 'Eran cristianos en al-Ándalus.'),
            ('almohades', False, 'No.'),
            ('visigodos', False, 'No.')]),
    ],
    trucos=['Alcaraz 1243, Almizra 1244, Murcia 1266, Torrellas 1304.', 'Reino de frontera = castillos.', 'Alfonso X: Partidas, Tablas, Cantigas.'],
    errores=['Pensar que Murcia se conquistó en una sola batalla.', 'Confundir mudéjares con mozárabes.', 'Atribuir a Aragón el reino de Murcia definitivo.'],
    videos=[('o45kz_CTmU8', 'Alfonso X el Sabio: el rey que imaginó Murcia', 'Museo de la Ciudad'), ('SBy5gi8PJdk', 'La breve historia de Alfonso X (Escuela de Arte de Murcia)', 'Museo de la Ciudad')],
    mas=r'''<p>Escucha alguna de las Cantigas de Santa María en una grabación de música antigua (por ejemplo, en la web de una biblioteca o de una radio pública) y busca cuáles mencionan lugares del reino de Murcia.</p>''',
)
