from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1700, 'testamento de Carlos II', MU, 0), (1707, 'Nueva Planta (Aragón, Valencia)', C4, 1), (1713, 'Utrecht', AC, 2), (1716, 'Nueva Planta (Cataluña)', C4, 3),
              (1759, 'Carlos III', C6, 0), (1766, 'motín de Esquilache', C5, 1), (1767, 'expulsión jesuitas', C3, 2), (1778, 'libre comercio América', C6, 3), (1788, 'muere Carlos III', MU, 0)], 1695, 1795,
             label='Línea de tiempo del siglo XVIII español')
    b = ''
    cols = [('Austrias', ['Reinos con leyes propias', 'Consejos', 'Virreyes', 'Cortes de cada reino'], MU, 10),
            ('Borbones', ['Centralismo (salvo Navarra y P. Vasco)', 'Secretarías de Despacho', 'Capitanes generales e intendentes', 'Cortes únicas, casi sin función'], C4, 214)]
    for n, items, c, x in cols:
        b += f'<rect x="{x}" y="8" width="196" height="30" rx="6" fill="{c}" opacity=".15"/>' + txt(x + 98, 28, n, c, 14, 'middle', True)
        for k, it in enumerate(items):
            b += f'<rect x="{x}" y="{46 + k * 38}" width="196" height="32" rx="6" fill="{c}" opacity=".06" stroke="{c}"/>' + txt(x + 98, 66 + k * 38, it, FG, 10.5, 'middle')
    f2 = svg(420, 206, b, 'Comparación entre el modelo de Estado de los Austrias y el de los Borbones')
    return [('El siglo de los Borbones', f1, 'De la guerra de Sucesión al despotismo ilustrado de Carlos III.'),
            ('Del modelo austracista al borbónico', f2, 'Los Decretos de Nueva Planta suprimieron las instituciones propias de la Corona de Aragón y extendieron el modelo castellano.')]


T = dict(
    n=4, id='borbones', titulo='El siglo XVIII: Borbones, Nueva Planta y despotismo ilustrado', bloque='Edad Moderna', saberes=['A3', 'C1'],
    objetivo='Explicar la guerra de Sucesión, el nuevo modelo de Estado borbónico (Decretos de Nueva Planta) y las reformas del despotismo ilustrado, en especial durante el reinado de Carlos III.',
    flash=[
        'Guerra de Sucesión (1701-1713/14): Felipe de Anjou (Borbón) contra el archiduque Carlos de Austria; guerra internacional y civil.',
        'Paz de Utrecht (1713): Felipe V rey, pero pierde los territorios europeos; Gibraltar y Menorca para Gran Bretaña.',
        'Decretos de Nueva Planta (1707-1716): suprimen las instituciones de la Corona de Aragón. Navarra y el País Vasco conservan sus fueros.',
        'Despotismo ilustrado: «todo para el pueblo, pero sin el pueblo».',
        'Carlos III (1759-1788): Esquilache, expulsión de los jesuitas, libre comercio con América; el murciano Floridablanca.',
    ],
    cero=[
        'En 1700 murió Carlos II sin hijos y dejó el trono a un nieto del rey de Francia: Felipe de Anjou. Media Europa temió que Francia y España se unieran, y estalló una guerra.',
        'Los Borbones ganaron y cambiaron la forma de gobernar: un Estado más centralizado, al estilo francés.',
        'En la segunda mitad del siglo los reyes aplicaron ideas de la Ilustración para modernizar el país, pero sin dar poder al pueblo: es el despotismo ilustrado.',
    ],
    fondo=[
        ('Guerra de Sucesión y Nueva Planta', r'''<p>Fue una guerra <b>internacional</b> (Francia frente a Austria, Gran Bretaña y Holanda) y <b>civil</b>: Castilla apoyó mayoritariamente a Felipe V, y la Corona de Aragón al archiduque Carlos, por miedo al centralismo. Por la <b>Paz de Utrecht</b> (1713) Felipe V fue reconocido rey a cambio de renunciar al trono francés y ceder los Países Bajos e Italia a Austria, y <b>Gibraltar y Menorca</b> a Gran Bretaña. Barcelona cayó el 11 de septiembre de 1714.</p>
<p>Con los <b>Decretos de Nueva Planta</b> (Aragón y Valencia 1707, Mallorca 1715, Cataluña 1716) Felipe V abolió los fueros y las instituciones de esos reinos como castigo y para unificar el Estado: el castellano pasó a ser la lengua de la administración, se crearon capitanías generales, audiencias e intendencias. Navarra y las provincias vascas, que le habían sido fieles, conservaron sus fueros.</p>'''),
        ('El despotismo ilustrado', r'''<p>Los monarcas ilustrados querían aumentar la riqueza del país y el poder del Estado con reformas racionales, sin cambiar la sociedad estamental. <b>Carlos III</b> se rodeó de ministros como Esquilache, Aranda, Campomanes y el murciano <b>Floridablanca</b> (José Moñino). Las medidas de Esquilache provocaron el <b>motín</b> de 1766; los jesuitas, acusados de instigarlo, fueron <b>expulsados</b> en 1767. Se fomentó la agricultura (colonización de Sierra Morena), la industria (Reales Fábricas), las Sociedades Económicas de Amigos del País y el <b>libre comercio con América</b> (1778), que terminó con el monopolio de Cádiz. El regalismo afirmó el poder del rey sobre la Iglesia.</p>'''),
        ('Cartagena, base naval', r'''<p>En 1726 Cartagena se convirtió en capital del Departamento Marítimo del Mediterráneo. Durante el siglo XVIII se construyeron el <b>Arsenal</b>, el Hospital de Marina y el cinturón de murallas y fuertes de Carlos III: la ciudad se transformó en una gran base militar de la Armada.</p>
<div class="box trap"><b>Cuidado</b> El despotismo ilustrado no es liberalismo: el rey mantiene el poder absoluto y la sociedad sigue dividida en estamentos.</div>'''),
    ],
    reel='h-t4-borbones', sim=('reformas', 'El taller de las reformas', 'Elige una medida del siglo XVIII: el simulador te dice quién la impulsó, qué buscaba y qué consecuencias tuvo.'),
    ejemplos=[
        dict(t='Pregunta corta', enun=r'''<p>Explica el despotismo ilustrado en España: el reinado de Carlos III.</p>''',
             sol=r'''<p>Carlos III (1759-1788) aplicó el despotismo ilustrado: reformas para modernizar el país sin cambiar el absolutismo ni la sociedad estamental. Con ministros como Esquilache, Campomanes y Floridablanca impulsó la agricultura (colonización de Sierra Morena), las Reales Fábricas, las Sociedades Económicas de Amigos del País y el libre comercio con América (1778). Afirmó el poder real sobre la Iglesia (regalismo) y expulsó a los jesuitas (1767) tras el motín de Esquilache (1766). Las reformas tuvieron límites por la oposición de los privilegiados.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>¿Qué fueron los Decretos de Nueva Planta?</p>''',
             sol=r'''<p>Leyes de Felipe V (1707-1716) que suprimieron los fueros e instituciones propias de Aragón, Valencia, Mallorca y Cataluña, que habían apoyado al archiduque Carlos en la guerra de Sucesión. Impusieron el modelo castellano (capitanes generales, audiencias, corregidores, castellano en la administración) y crearon un Estado centralizado. Navarra y el País Vasco mantuvieron sus fueros.</p>'''),
        dict(t='Concepto', enun=r'''<p>Define regalismo.</p>''',
             sol=r'''<p>Doctrina que defiende la supremacía del poder del rey sobre la Iglesia en asuntos no estrictamente religiosos: nombramientos, bienes, tribunales. Fue muy fuerte con Carlos III.</p>'''),
    ],
    test=[
        dict(q='Por la Paz de Utrecht, Gran Bretaña obtuvo…', o=[
            ('Gibraltar y Menorca', True, 'Además de ventajas comerciales en América.'),
            ('Cataluña', False, 'No.'),
            ('Nápoles y Milán', False, 'Fueron para Austria.'),
            ('Las Canarias', False, 'No.')]),
        dict(q='Los Decretos de Nueva Planta NO se aplicaron en…', o=[
            ('Navarra y las provincias vascas', True, 'Habían apoyado a Felipe V.'),
            ('Valencia', False, 'Se aplicaron en 1707.'),
            ('Cataluña', False, 'Se aplicaron en 1716.'),
            ('Aragón', False, 'Se aplicaron en 1707.')]),
        dict(q='El ministro murciano de Carlos III fue…', o=[
            ('Floridablanca (José Moñino)', True, 'Secretario de Estado.'),
            ('Godoy', False, 'Fue ministro de Carlos IV.'),
            ('Ensenada', False, 'Fue ministro de Fernando VI.'),
            ('Olivares', False, 'Valido de Felipe IV.')]),
        dict(q='El motín de Esquilache (1766) llevó a…', o=[
            ('La expulsión de los jesuitas (1767)', True, 'Se les acusó de instigarlo.'),
            ('La guerra de Sucesión', False, 'Fue antes.'),
            ('La Constitución de 1812', False, 'No.'),
            ('La Nueva Planta', False, 'Fue antes.')]),
    ],
    trucos=['1713-1714: Utrecht y Barcelona.', 'Nueva Planta = castigo + centralización.', 'Despotismo ilustrado: reformas sí, poder del pueblo no.'],
    errores=['Decir que la guerra de Sucesión fue solo española.', 'Incluir Navarra entre los territorios afectados por la Nueva Planta.', 'Confundir despotismo ilustrado con liberalismo.'],
    videos=[('2MvCFvqT4AY', 'El reformismo borbónico (1700-1788)', 'La cuna de Halicarnaso'), ('dDEUSoPwL2s', 'Europa y España en el siglo XVIII: la guerra de Sucesión', 'La cuna de Halicarnaso')],
    mas=r'''<p>Pasea por la muralla de Carlos III y el Arsenal de Cartagena: son el mejor ejemplo en la Región de la política naval borbónica.</p>''',
)
