from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for k, (n, c, cap) in enumerate([('Dórico', AC, 'sin basa, capitel liso'), ('Jónico', C2, 'basa, capitel con volutas'), ('Corintio', C4, 'capitel con hojas de acanto')]):
        x = 60 + k * 170
        b += f'<rect x="{x}" y="50" width="30" height="110" fill="{c}" opacity=".25" stroke="{c}"/>'
        if k == 0:
            b += f'<rect x="{x - 10}" y="38" width="50" height="12" fill="{c}"/>'
        elif k == 1:
            b += f'<rect x="{x - 10}" y="40" width="50" height="10" fill="{c}"/><circle cx="{x - 10}" cy="48" r="7" fill="none" stroke="{c}" stroke-width="2"/><circle cx="{x + 40}" cy="48" r="7" fill="none" stroke="{c}" stroke-width="2"/><rect x="{x - 6}" y="160" width="42" height="8" fill="{c}"/>'
        else:
            b += f'<path d="M{x - 12},50 Q{x + 15},14 {x + 42},50 Z" fill="{c}" opacity=".6"/><rect x="{x - 6}" y="160" width="42" height="8" fill="{c}"/>'
        b += txt(x + 15, 188, n, c, 14, 'middle', True) + txt(x + 15, 206, cap, FG, 11.5, 'middle')
    f1 = svg(540, 215, b, 'Los órdenes arquitectónicos')
    rows = [('Grecia', 'Partenón, teatro, escultura idealizada (Fidias)', AC), ('Roma', 'arco, bóveda, hormigón; acueductos, anfiteatros', C2), ('Pensamiento', 'filosofía: Sócrates, Platón, Aristóteles', C3),
            ('Política', 'democracia, república, derecho romano', C4), ('Lenguas', 'griego y latín: raíces de muchas palabras', C5), ('Deporte y ocio', 'Juegos Olímpicos, teatro, termas', C6)]
    f2 = tabla(rows, x2=120, size=12, label='El legado clásico')
    return [('Órdenes', f1, 'Los romanos añadieron el toscano y el compuesto.'),
            ('Legado', f2, 'Grecia y Roma son las raíces de la cultura europea.')]


T = dict(
    n=12, id='legado', titulo='Arte y legado del mundo clásico', bloque='Sociedades y territorios: la Antigüedad', saberes=['B3', 'B4', 'C1'],
    objetivo='Reconocer las características del arte griego y romano (órdenes, templos, escultura, obras públicas), identificar el legado clásico en la cultura actual y valorar la conservación del patrimonio.',
    flash=[
        'Órdenes griegos: dórico, jónico, corintio.',
        'Templo griego: Partenón (Atenas, s. V a. C.).',
        'Roma: arco, bóveda, hormigón; obras públicas.',
        'Escultura griega: belleza ideal; romana: retrato realista.',
        'Legado: democracia, derecho, filosofía, lenguas, Olimpiadas.',
    ],
    cero=[
        'Muchos edificios oficiales imitan columnas griegas.',
        'Hablamos con palabras griegas y latinas sin darnos cuenta.',
        'Proteger el patrimonio es cosa de todos.',
    ],
    fondo=[
        ('Arte griego', r'''<p>La arquitectura griega busca la <b>proporción</b> y la armonía. Usa <b>columnas</b> y vigas (sistema adintelado) según tres <b>órdenes</b>: dórico, jónico y corintio. El edificio principal es el <b>templo</b>, como el <b>Partenón</b> de la Acrópolis de Atenas. Construyeron también <b>teatros</b> al aire libre. La escultura representa el cuerpo humano idealizado (<i>Discóbolo</i> de Mirón).</p>'''),
        ('Arte romano', r'''<p>Los romanos fueron grandes ingenieros: usaron el <b>arco</b>, la <b>bóveda</b> y el <b>hormigón</b> para levantar <b>obras públicas</b>: calzadas, puentes, acueductos (Segovia), termas, anfiteatros (Coliseo), circos y teatros (Cartagena, Mérida). La escultura destaca por el <b>retrato</b> realista y los relieves que narran hechos históricos. El <b>mosaico</b> decoraba casas y villas.</p>'''),
        ('El legado clásico', r'''<p>Heredamos de Grecia la <b>democracia</b>, la <b>filosofía</b> (Sócrates, Platón, Aristóteles), el teatro y las <b>Olimpiadas</b>; de Roma, el <b>derecho</b>, el <b>latín</b> (origen del castellano), el urbanismo y el calendario. Muchas palabras científicas vienen del griego (bio-logía, geo-grafía).</p>
<div class="box trap"><b>Cuidado</b> Las esculturas griegas estaban pintadas: el blanco que vemos hoy es porque el color se perdió.</div>'''),
    ],
    reel='gh1e-t12-legado', sim=('ordenes', 'Griego o romano', 'Lee la descripción de una obra o un rasgo y decide si es arte griego o romano.'),
    ejemplos=[
        dict(t='Órdenes', enun='¿Cómo distingues una columna jónica de una corintia?',
             sol='<p>Mira el capitel.</p><p class="sol-ok">La jónica tiene volutas (espirales); la corintia, hojas de acanto.</p>'),
        dict(t='Ingeniería', enun='¿Por qué el arco fue tan importante para los romanos?',
             sol='<p>Reparte el peso.</p><p class="sol-ok">Porque permite cubrir espacios más grandes y levantar puentes y acueductos repartiendo el peso hacia los apoyos.</p>'),
        dict(t='Palabras', enun='Explica el origen de «geografía» y «democracia».',
             sol='<p>Raíces griegas.</p><p class="sol-ok">Geo (tierra) + grafía (descripción); demos (pueblo) + kratos (poder).</p>'),
    ],
    test=[
        dict(q='El capitel con hojas de acanto es…', o=[
            ('corintio', True, 'El más decorado.'),
            ('dórico', False, 'Liso.'),
            ('jónico', False, 'Volutas.'),
            ('toscano', False, 'Romano y sencillo.')]),
        dict(q='El Partenón es un…', o=[
            ('templo griego', True, 'Atenas, s. V a. C.'),
            ('anfiteatro romano', False, 'No.'),
            ('acueducto', False, 'No.'),
            ('zigurat', False, 'No.')]),
        dict(q='¿Qué técnica es típicamente romana?', o=[
            ('el arco y la bóveda', True, 'Con hormigón.'),
            ('las pirámides', False, 'Egipto.'),
            ('el sistema adintelado solo', False, 'Es griego.'),
            ('los zigurats', False, 'Mesopotamia.')]),
        dict(q='El derecho es un legado sobre todo de…', o=[
            ('Roma', True, 'Derecho romano.'),
            ('Egipto', False, 'No.'),
            ('Esparta', False, 'No.'),
            ('Mesopotamia', False, 'Tuvo leyes, pero no es nuestro modelo.')]),
    ],
    trucos=['Dórico: duro y simple; jónico: espirales; corintio: hojas.', 'Grecia: belleza ideal; Roma: retrato y obras públicas.', 'Arco = Roma.'],
    errores=['Pensar que las estatuas griegas eran blancas.', 'Confundir teatro y anfiteatro.', 'Atribuir a Grecia los acueductos.'],
    videos=[('D1XpBMadSRY', 'Arte clásico: resumen fundamental', 'La cuna de Halicarnaso')],
    mas=r'''<p>Fotografía (o busca) tres edificios de tu localidad con columnas, arcos o frontones de inspiración clásica y clasifica sus elementos.</p>''',
)
