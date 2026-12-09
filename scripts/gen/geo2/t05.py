from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 440, 260
    b = ''
    pisos = [('Nival', 'roca y nieve', MU, 75), ('Alpino', 'prados', C3, 105), ('Subalpino', 'pino negro', C2, 135), ('Montano', 'hayas, abetos', C6, 165), ('Basal', 'robles, encinas', C4, 195)]
    for k, (t, s, c, w2) in enumerate(pisos):
        y = 20 + k * 44
        x = 220 - w2
        b += f'<polygon points="{x},{y + 44} {440 - x},{y + 44} {440 - x + 30},{y} {x - 30},{y}" fill="{c}" opacity=".22" stroke="{c}"/>'
        b += txt(220, y + 20, t, c, 11.5, 'middle', True) + txt(220, y + 35, s, FG, 10, 'middle')
    b += txt(220, 250, 'Pisos de vegetación en una montaña pirenaica (esquema)', MU, 10.5, 'middle')
    f1 = svg(W, H, b, 'Pisos de vegetación')
    rows = [('Oceánica', 'bosque caducifolio: haya, roble · landa', C6), ('Mediterránea', 'perennifolio: encina, alcornoque · maquia, garriga', C4),
            ('Sureste árido', 'pino carrasco, esparto, palmito, cornical', C5), ('Ribera', 'chopo, sauce, olmo, fresno', AC), ('Canaria', 'laurisilva, pinar canario, cardonal-tabaibal', C3)]
    f2 = tabla(rows, x2=120, size=12, label='Formaciones vegetales')
    return [('La cliserie: pisos de vegetación', f1, 'Al subir baja la temperatura y cambia la vegetación, como si viajáramos hacia el norte.'),
            ('Formaciones vegetales de España', f2, 'La vegetación responde sobre todo al clima: caducifolia donde llueve mucho, perennifolia y adaptada a la sequía en el resto.')]


T = dict(
    n=5, id='vegetacion', titulo='Vegetación, suelos y paisajes naturales', bloque='La sostenibilidad del medio físico', saberes=['B4'],
    objetivo='Explicar los factores de la vegetación, describir las formaciones vegetales y los suelos de España, identificar paisajes naturales y valorar la biodiversidad y los espacios protegidos.',
    flash=[
        'Factores: clima (sobre todo), relieve (pisos), suelo y acción humana. España tiene gran biodiversidad por su posición y su variedad de climas.',
        'Oceánica: bosque caducifolio (haya, roble carballo), landa degradada (brezo, tojo). Mediterránea: bosque perennifolio esclerófilo (encina, alcornoque), maquia, garriga y estepa.',
        'Sureste: vegetación adaptada a la aridez (pino carrasco, esparto, palmito); en Canarias, laurisilva, pinar canario y cardonal-tabaibal.',
        'Pisos de vegetación (cliserie) en las montañas. Vegetación de ribera junto a los ríos.',
        'Protección: parques nacionales (16), parques regionales, Red Natura 2000; en Murcia, Sierra Espuña, Calblanque, Salinas de San Pedro.',
    ],
    cero=[
        'Las plantas se adaptan a la lluvia y al calor que hay: donde llueve mucho, hojas anchas; donde hay sequía, hojas duras y pequeñas.',
        'Muchos paisajes «naturales» han sido transformados por el ser humano durante siglos.',
        'Protegerlos es proteger el agua, el suelo y la vida.',
    ],
    fondo=[
        ('Factores', r'''<p>La vegetación depende del <b>clima</b> (precipitación y temperatura, sobre todo la duración de la sequía), del <b>relieve</b> (altitud, orientación de solana y umbría), del <b>suelo</b> (calizo o silíceo: el alcornoque, por ejemplo, prefiere suelos silíceos) y de la <b>acción humana</b> (talas, incendios, pastoreo, cultivos y repoblaciones). Por su posición, España tiene una flora muy rica, con especies eurosiberianas, mediterráneas, africanas y endemismos. La vegetación <b>potencial</b> es la que habría sin intervención humana; la <b>real</b> es la que vemos.</p>'''),
        ('Formaciones vegetales', r'''<p><b>Oceánica</b>: bosque <b>caducifolio</b> de hoja ancha que cae en otoño: haya (más fría y húmeda), roble carballo, castaño; cuando se degrada aparece la <b>landa</b> (brezo, tojo, retama) y los prados. <b>Mediterránea</b>: bosque <b>perennifolio</b> de hoja pequeña y dura (esclerófila) adaptada a la sequía estival: <b>encina</b> (la especie más extendida), <b>alcornoque</b> (suelos silíceos y algo húmedos, en el oeste), quejigo (transición); y pinos. Su degradación genera <b>maquia</b> (matorral alto y denso: lentisco, madroño), <b>garriga</b> (matorral bajo: romero, tomillo) y <b>estepa</b> (en las zonas más áridas). En el <b>sureste</b> la aridez da paisajes de esparto, palmito, cornical y azufaifo, con pinares de <b>pino carrasco</b>. <b>Ribera</b>: bosque en galería de chopos, sauces, olmos y fresnos. <b>Canarias</b>: cardonal-tabaibal en la costa, <b>laurisilva</b> donde llegan las nieblas de los alisios, pinar canario y matorral de cumbre.</p>'''),
        ('Suelos', r'''<p>El suelo es la capa superficial formada por la alteración de la roca y la materia orgánica. En la España húmeda dominan suelos de <b>tierra parda</b> silícea, ácidos; en la mediterránea, suelos <b>pardos calizos</b> y <b>terra rossa</b> (rojizos, sobre caliza); en las depresiones, suelos de vega fértiles. En el sureste son frecuentes los suelos pobres, poco profundos y fáciles de erosionar: es una zona con alto riesgo de <b>desertificación</b>.</p>'''),
        ('Biodiversidad y protección', r'''<p>La protección se organiza en <b>parques nacionales</b> (16, como Doñana, Picos de Europa, Teide o Sierra de las Nieves), parques naturales o regionales, reservas, monumentos naturales y paisajes protegidos, y la red europea <b>Natura 2000</b> (zonas de especial conservación y de protección para las aves). En la Región de Murcia destacan los parques regionales de <b>Sierra Espuña</b> (reforestada a finales del siglo XIX y comienzos del XX por el ingeniero Ricardo Codorníu), <b>Calblanque</b> y <b>Salinas y Arenales de San Pedro del Pinatar</b>. Amenazas: incendios, urbanización, especies invasoras, cambio climático.</p>
<div class="box trap"><b>Cuidado</b> La maquia y la garriga no son bosques: son matorrales, normalmente resultado de la degradación del bosque mediterráneo.</div>'''),
    ],
    reel='g-t5-vegetacion', sim=('vegetacion', '¿Qué formación vegetal es?', 'Lee la descripción de un paisaje y decide qué formación vegetal es: bosque caducifolio, perennifolio, maquia, garriga, laurisilva…'),
    ejemplos=[
        dict(t='Relación clima-vegetación', enun=r'''<p>Relaciona el clima de A Coruña y el de Murcia (tema 3) con su vegetación.</p>''',
             sol=r'''<p><b>A Coruña</b>: lluvias abundantes y regulares, temperaturas suaves: bosque <b>caducifolio</b> (roble, castaño) y, degradado, landa y prados. <b>Murcia</b>: aridez, siete meses secos, veranos muy calurosos: vegetación <b>xerófila</b> adaptada (hojas pequeñas, duras o espinosas, raíces profundas): pino carrasco, esparto, palmito, matorrales; en la huerta, vegetación cultivada.</p>'''),
        dict(t='Cliserie', enun=r'''<p>Describe la cliserie de una montaña mediterránea como Sierra Nevada.</p>''',
             sol=r'''<p>De abajo arriba: piso <b>basal</b> o termomediterráneo con encinas y matorral; piso <b>mesomediterráneo</b> con encinar y quejigar; <b>supramediterráneo</b> con robles melojos y pinos; <b>oromediterráneo</b> con pinar y matorral almohadillado (piornos, enebros rastreros); y en las cumbres, pastizales <b>crioromediterráneos</b> con muchos endemismos. Cada piso responde a la bajada de temperatura con la altitud.</p>'''),
        dict(t='Protección', enun=r'''<p>¿Por qué es importante proteger Calblanque y las Salinas de San Pedro?</p>''',
             sol=r'''<p>Conservan ecosistemas litorales escasos en un litoral muy urbanizado: dunas fósiles y móviles, saladares, salinas con aves acuáticas como flamencos, y especies endémicas adaptadas a la aridez. Además regulan el litoral, ofrecen ocio sostenible y forman parte de la Red Natura 2000.</p>'''),
    ],
    test=[
        dict(q='El bosque caducifolio es típico del clima…', o=[
            ('Oceánico', True, 'Lluvias abundantes.'),
            ('Mediterráneo seco', False, 'No.'),
            ('Subtropical canario', False, 'No.'),
            ('Continental extremo', False, 'No.')]),
        dict(q='La encina es…', o=[
            ('Perennifolia y esclerófila', True, 'Hoja dura todo el año.'),
            ('Caducifolia', False, 'No.'),
            ('Una especie de ribera', False, 'No.'),
            ('Típica de la laurisilva', False, 'No.')]),
        dict(q='La laurisilva se da en…', o=[
            ('Canarias', True, 'Zonas con nieblas de los alisios.'),
            ('Pirineos', False, 'No.'),
            ('Campo de Cartagena', False, 'No.'),
            ('Meseta norte', False, 'No.')]),
        dict(q='La garriga es…', o=[
            ('Un matorral bajo mediterráneo', True, 'Romero, tomillo.'),
            ('Un bosque de hayas', False, 'No.'),
            ('Un prado de montaña', False, 'No.'),
            ('Un bosque de ribera', False, 'No.')]),
    ],
    trucos=['Clima → vegetación → suelo: relaciónalos siempre.', 'Caducifolio = hoja que cae (norte húmedo); perennifolio = hoja que se mantiene (mediterráneo).', 'Ejemplos propios: Sierra Espuña, Calblanque, San Pedro.'],
    errores=['Llamar «bosque» a la maquia.', 'Situar el alcornoque en el sureste árido.', 'Olvidar la acción humana como factor.'],
    videos=[('6rS4-mLjOrs', 'Tutorial de los paisajes vegetales de España', 'José Luis Redondo')],
    mas=r'''<p>El <a href="https://www.miteco.gob.es/es/parques-nacionales-oapn.html" rel="noopener" target="_blank">Organismo Autónomo Parques Nacionales</a> tiene fichas de los 16 parques nacionales. Elige uno de cada dominio climático y compara su vegetación.</p>''',
)
