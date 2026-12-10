from svgs import *
from ._fig import tabla


def figs():
    rows = [('Monarquía', '753-509 a. C. (fundación según la leyenda)', MU), ('República', '509-27 a. C.: cónsules, Senado; conquista del Mediterráneo', AC), ('Imperio', '27 a. C.-476 d. C.: Augusto, primer emperador', C2),
            ('Crisis', 's. III: invasiones, crisis económica', C4), ('Fin', '476: cae el Imperio de Occidente', C5)]
    f1 = tabla(rows, x2=110, size=12, label='Etapas de Roma')
    rows2 = [('Patricios', 'familias ricas y poderosas', AC), ('Plebeyos', 'mayoría: campesinos, artesanos, comerciantes', C2), ('Esclavos', 'sin derechos; prisioneros de guerra', C4),
             ('Economía', 'agricultura, comercio por calzadas y puertos, moneda', C3), ('Cristianismo', 'perseguido; libertad en 313, oficial en 380', C5)]
    f2 = tabla(rows2, x2=110, size=12, label='Sociedad y religión')
    return [('Historia de Roma', f1, 'De una aldea junto al Tíber a dominar todo el Mediterráneo.'),
            ('La sociedad romana', f2, 'El Mediterráneo se convirtió en el «mare nostrum».')]


T = dict(
    n=10, id='roma', titulo='Roma: de la República al Imperio', bloque='Sociedades y territorios: la Antigüedad', saberes=['B4', 'A1'],
    objetivo='Situar las etapas de la historia de Roma, explicar la organización política de la República y del Imperio, describir la sociedad, la economía y la vida en las ciudades, y comprender la expansión del cristianismo y la caída de Roma.',
    flash=[
        'Monarquía → República (509 a. C.) → Imperio (27 a. C.).',
        'República: cónsules, Senado, asambleas.',
        'Augusto: primer emperador; Pax Romana.',
        'Sociedad: patricios, plebeyos, esclavos.',
        'Cristianismo: libertad (313) y religión oficial (380); 476: fin de Occidente.',
    ],
    cero=[
        'Roma pasó de pequeña ciudad a enorme imperio.',
        'El latín es la lengua de la que viene el castellano.',
        'Las calzadas romanas unían todo el Imperio.',
    ],
    fondo=[
        ('Monarquía y República', r'''<p>Según la leyenda, Rómulo fundó Roma en el 753 a. C. Tras expulsar al último rey (509 a. C.) se creó la <b>República</b>: gobernaban dos <b>cónsules</b> elegidos cada año, el <b>Senado</b> (formado por patricios) y las asambleas. Roma conquistó Italia, venció a Cartago en las <b>guerras púnicas</b> y dominó todo el Mediterráneo. Las luchas internas acabaron con la República.</p>'''),
        ('El Imperio', r'''<p>En el 27 a. C., <b>Augusto</b> se convirtió en el primer <b>emperador</b>. Siguieron dos siglos de relativa paz (<b>Pax Romana</b>). El Imperio se organizó en <b>provincias</b>, unidas por <b>calzadas</b>, con ciudades, comercio y una lengua común, el latín. En el siglo III entró en crisis; en el 395 se dividió en Oriente y Occidente, y en el 476 cayó el de Occidente.</p>'''),
        ('Sociedad y cristianismo', r'''<p>Los <b>ciudadanos</b> se dividían en <b>patricios</b> y <b>plebeyos</b>; los <b>esclavos</b> no tenían derechos. El <b>cristianismo</b> nació en Palestina en el siglo I; fue perseguido hasta que el emperador Constantino lo permitió (Edicto de Milán, 313) y Teodosio lo hizo religión oficial (380).</p>
<div class="box trap"><b>Cuidado</b> «Antes de Cristo» se cuenta hacia atrás: el 509 a. C. es anterior al 27 a. C.</div>'''),
    ],
    reel='gh1e-t10-roma', sim=('roma', 'Ordena la historia de Roma', 'Pulsa los hechos del más antiguo al más reciente.'),
    ejemplos=[
        dict(t='Cronología', enun='¿Cuántos años pasaron entre la fundación de Roma (753 a. C.) y la caída de Occidente (476 d. C.)?',
             sol=r'<p>\(753+476-1\) (no hay año cero).</p><p class="sol-ok">1 228 años.</p>'),
        dict(t='República', enun='¿Por qué había dos cónsules y no uno?',
             sol='<p>Evitar el poder personal.</p><p class="sol-ok">Para que ninguno acumulara todo el poder; cada uno podía vetar al otro y solo duraban un año.</p>'),
        dict(t='Cristianismo', enun='¿Qué cambió con el Edicto de Milán?',
             sol='<p>Libertad religiosa.</p><p class="sol-ok">Se permitió practicar el cristianismo y terminaron las persecuciones.</p>'),
    ],
    test=[
        dict(q='El primer emperador fue…', o=[
            ('Augusto', True, '27 a. C.'),
            ('Julio César', False, 'Fue dictador, no emperador.'),
            ('Rómulo', False, 'Rey legendario.'),
            ('Constantino', False, 'Siglo IV.')]),
        dict(q='En la República gobernaban…', o=[
            ('dos cónsules y el Senado', True, 'Con las asambleas.'),
            ('un faraón', False, 'No.'),
            ('un emperador', False, 'Eso es el Imperio.'),
            ('los esclavos', False, 'No.')]),
        dict(q='El Imperio romano de Occidente cayó en…', o=[
            ('476', True, 'Fin de la Edad Antigua.'),
            ('27 a. C.', False, 'Inicio del Imperio.'),
            ('753 a. C.', False, 'Fundación.'),
            ('1492', False, 'No.')]),
        dict(q='Los plebeyos eran…', o=[
            ('la mayoría de los ciudadanos', True, 'Campesinos, artesanos…'),
            ('los nobles', False, 'Patricios.'),
            ('los esclavos', False, 'No eran ciudadanos.'),
            ('los sacerdotes', False, 'No.')]),
    ],
    trucos=['M-R-I: Monarquía, República, Imperio.', '753 fundación, 509 República, 27 Augusto, 476 fin.', 'a. C. cuenta hacia atrás.'],
    errores=['Llamar emperador a Julio César.', 'Ordenar mal fechas antes de Cristo.', 'Pensar que todos los habitantes eran ciudadanos.'],
    videos=[('CKqx-VMqJwE', 'Antigua Roma: monarquía, república e imperio (resumen)', 'Chelsea Barker')],
    mas=r'''<p>Busca palabras del castellano que vengan del latín y que se usen hoy en política: senado, república, ciudadano, voto. Explica qué significaban en Roma.</p>''',
)
