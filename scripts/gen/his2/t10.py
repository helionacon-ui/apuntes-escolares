from svgs import *
from ._fig import tabla, eje


def figs():
    fases = [('jul.-nov. 1936', 'Golpe y avance hacia Madrid', 'Badajoz, Toledo; Madrid resiste', C4),
             ('1937', 'Madrid y campaña del Norte', 'Jarama, Guadalajara; Guernica, Bilbao, Asturias', C3),
             ('dic. 1937-jun. 1938', 'Teruel y Aragón', 'los sublevados llegan al Mediterráneo (Vinaròs)', C5),
             ('jul.-nov. 1938', 'Batalla del Ebro', 'la más larga y sangrienta', AC),
             ('ene.-abr. 1939', 'Cataluña y fin', 'Barcelona (enero), golpe de Casado, fin: 1 de abril', MU)]
    b = arrow_defs()
    for k, (f, n, d, c) in enumerate(fases):
        y = 8 + k * 46
        b += f'<rect x="8" y="{y}" width="404" height="40" rx="6" fill="{c}" opacity=".1" stroke="{c}"/>'
        b += txt(16, y + 17, f, c, 11.5, 'start', True) + txt(150, y + 17, n, FG, 12, 'start', True) + txt(150, y + 33, d, MU, 11, 'start')
    f1 = svg(420, 240, b, 'Fases militares de la Guerra Civil')
    rows = [('Bando republicano', 'URSS (armas, asesores) · Brigadas Internacionales · México', AC), ('Bando sublevado', 'Alemania (Legión Cóndor) · Italia (CTV) · Portugal', C4),
            ('No Intervención', 'Reino Unido y Francia: comité para no enviar armas', MU), ('Cartagena', 'base de la flota republicana; de su puerto salió el oro (1936)', C5)]
    f2 = tabla(rows, x2=150, size=11.5, label='Dimensión internacional de la Guerra Civil')
    return [('Las fases de la guerra', f1, 'El fracaso del golpe en la mitad del país convirtió un golpe de Estado en una guerra de casi tres años.'),
            ('Una guerra internacional', f2, 'La ayuda exterior fue decisiva, y muy desigual: la No Intervención perjudicó a la República.')]


T = dict(
    n=10, id='guerra', titulo='La Guerra Civil (1936-1939)', bloque='Siglo XX', saberes=['A9', 'B1', 'C1'],
    objetivo='Explicar el golpe de julio de 1936, las fases militares de la guerra, su dimensión internacional, la evolución política de las dos zonas y sus consecuencias.',
    flash=[
        'Golpe del 17-18 de julio de 1936 (Mola, Franco): fracasa en la mitad del país y comienza la guerra.',
        'Fases: avance hacia Madrid, campaña del Norte (Guernica, 1937), Teruel, Ebro (1938), Cataluña y fin (1 de abril de 1939).',
        'Ayuda: Alemania e Italia a los sublevados; URSS y Brigadas Internacionales a la República. Comité de No Intervención.',
        'Zona sublevada: Franco, jefe único (octubre 1936), partido único (abril 1937). Zona republicana: revolución, Largo Caballero, Negrín.',
        'Murcia y Cartagena fueron republicanas hasta el final; Cartagena era la base de la flota.',
    ],
    cero=[
        'En julio de 1936 una parte del ejército se sublevó contra el Gobierno de la República. El golpe triunfó en unas zonas y fracasó en otras: el país quedó partido en dos.',
        'Siguieron casi tres años de guerra, con frentes, bombardeos sobre ciudades y una dura represión en las dos retaguardias.',
        'La guerra terminó con la victoria del bando sublevado y el inicio de la dictadura de Franco. Sus consecuencias humanas duraron décadas: muertos, exiliados, presos.',
    ],
    fondo=[
        ('Golpe y fases', r'''<p>El golpe, dirigido por el general <b>Mola</b>, empezó el 17 de julio en Marruecos y el 18 en la Península. Triunfó en Galicia, Castilla la Vieja, Navarra, parte de Andalucía y en Canarias, Baleares (salvo Menorca) y Marruecos, pero fracasó en Madrid, Barcelona, Valencia, el País Vasco y Asturias, y en Murcia. El Ejército de África de <b>Franco</b>, trasladado con ayuda alemana e italiana, avanzó hacia Madrid, que resistió en noviembre de 1936. En 1937 los sublevados conquistaron el <b>Norte</b> (bombardeo de <b>Guernica</b> por la Legión Cóndor). Tras la batalla de <b>Teruel</b> llegaron al Mediterráneo (abril de 1938) y partieron en dos la zona republicana. La batalla del <b>Ebro</b> (julio-noviembre de 1938) agotó al ejército republicano; en 1939 cayó Cataluña y, tras el golpe de Casado contra Negrín, Madrid. Franco firmó el último parte de guerra el 1 de abril de 1939.</p>'''),
        ('Las dos zonas', r'''<p>En la <b>zona republicana</b> el Estado se descompuso al principio: hubo una revolución social (colectivizaciones) y violencia contra los considerados enemigos. Los gobiernos de <b>Largo Caballero</b> y <b>Negrín</b> reconstruyeron el Estado y el Ejército Popular; los enfrentamientos internos (mayo de 1937 en Barcelona) debilitaron a la República. En la <b>zona sublevada</b> se impuso un poder militar único: <b>Franco</b> fue nombrado Generalísimo y jefe del Gobierno del Estado (octubre de 1936) y el Decreto de Unificación (abril de 1937) creó el partido único FET de las JONS. La represión fue sistemática. La Iglesia católica apoyó mayoritariamente a los sublevados.</p>'''),
        ('Cartagena en la guerra', r'''<p>Cartagena fue la principal base naval republicana: desde su puerto se embarcaron en octubre de 1936 las reservas de oro del Banco de España hacia la URSS. Sufrió bombardeos aéreos. En marzo de 1939 hubo una sublevación en la ciudad y la flota republicana zarpó hacia Bizerta (Túnez); el crucero <i>Castillo de Olite</i>, enviado por los sublevados, fue hundido frente a la costa con un elevadísimo número de víctimas.</p>
<div class="box trap"><b>Cuidado</b> Usa términos precisos: «sublevados» o «bando franquista» y «republicanos»; evita «nacionales» y «rojos», que eran términos de propaganda de la época.</div>'''),
    ],
    reel='h-t10-guerra', sim=('guerra', 'Fases de la guerra', 'Elige una fase de la Guerra Civil: el simulador resume qué pasó en el frente, en cada retaguardia y en el contexto internacional.'),
    ejemplos=[
        dict(t='Pregunta corta', enun=r'''<p>Explica la dimensión internacional de la Guerra Civil.</p>''',
             sol=r'''<p>Reino Unido y Francia promovieron el <b>Comité de No Intervención</b> (1936) para evitar una guerra europea; en la práctica perjudicó a la República, que no pudo comprar armas legalmente. Alemania (Legión Cóndor) e Italia (Corpo di Truppe Volontarie) enviaron tropas, aviones y material a los sublevados; Portugal les dio apoyo logístico. La República recibió armas de la URSS, pagadas con las reservas de oro, y el apoyo de las <b>Brigadas Internacionales</b> y de México. La guerra fue un ensayo de la Segunda Guerra Mundial.</p>'''),
        dict(t='Concepto', enun=r'''<p>Define Decreto de Unificación (1937).</p>''',
             sol=r'''<p>Decreto de abril de 1937 por el que Franco fusionó Falange Española de las JONS y los carlistas (Comunión Tradicionalista) en un partido único, FET de las JONS, bajo su jefatura. Eliminó la pluralidad política en la zona sublevada y fue la base del partido único de la dictadura.</p>'''),
        dict(t='Consecuencias', enun=r'''<p>Señala las consecuencias de la Guerra Civil.</p>''',
             sol=r'''<p><b>Demográficas</b>: cientos de miles de muertos en combate, por la represión y por hambre y enfermedades; cientos de miles de exiliados. <b>Económicas</b>: destrucción de infraestructuras, pérdida de las reservas de oro, hundimiento de la producción. <b>Políticas</b>: dictadura de Franco durante casi cuarenta años, represión y depuración. <b>Culturales</b>: exilio de científicos, escritores y artistas.</p>'''),
    ],
    test=[
        dict(q='¿Quién dirigió la preparación del golpe de 1936?', o=[
            ('El general Mola', True, 'El «Director».'),
            ('Azaña', False, 'Era presidente de la República.'),
            ('Negrín', False, 'Jefe del Gobierno republicano desde 1937.'),
            ('Primo de Rivera', False, 'Murió en 1930.')]),
        dict(q='El bombardeo de Guernica (1937) lo realizó…', o=[
            ('La Legión Cóndor alemana', True, 'Con participación italiana.'),
            ('La aviación soviética', False, 'No.'),
            ('Las Brigadas Internacionales', False, 'No.'),
            ('La flota republicana', False, 'No.')]),
        dict(q='La batalla más larga de la guerra fue…', o=[
            ('La del Ebro (1938)', True, 'Julio-noviembre de 1938.'),
            ('La de Bailén', False, 'Fue en 1808.'),
            ('La de Annual', False, 'Fue en 1921, en Marruecos.'),
            ('La de Lepanto', False, 'Fue en 1571.')]),
        dict(q='Durante la guerra, Cartagena…', o=[
            ('Fue la principal base naval republicana', True, 'Hasta marzo de 1939.'),
            ('Cayó en julio de 1936', False, 'El golpe fracasó.'),
            ('Fue capital de la República', False, 'Lo fueron Madrid, Valencia y Barcelona.'),
            ('Fue neutral', False, 'No.')]),
    ],
    trucos=['Cinco fases con un nombre cada una: Madrid, Norte, Teruel, Ebro, Cataluña.', 'Compara siempre las dos zonas: política, economía, represión.', 'La No Intervención perjudicó a la República.'],
    errores=['Decir que el golpe triunfó en toda España.', 'Olvidar la dimensión internacional.', 'Usar sin explicar el lenguaje de propaganda de la época.'],
    videos=[('2o7VDF2wwvg', 'La Guerra Civil española (1936-1939)', 'La cuna de Halicarnaso'), ('yj9N9DTtdas', 'La Guerra Civil española', 'Academia Play')],
    mas=r'''<p>Los refugios antiaéreos de Cartagena (Museo Refugio de la Guerra Civil) muestran cómo vivió la población civil los bombardeos.</p>''',
)
