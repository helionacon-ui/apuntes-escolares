from svgs import *
from ._fig import tabla, rejilla


def figs():
    rows = [('Patricios', 'familias antiguas; al principio, todo el poder', C3), ('Plebeyos', 'la mayoría libre; lograron igualdad política', AC), ('Clientes', 'dependían de un patrono a cambio de apoyo', C2),
            ('Esclavos', 'sin derechos; propiedad de su dueño', C4), ('Libertos', 'esclavos liberados; libres con limitaciones', C5), ('Pater familias', 'autoridad sobre toda la familia', C6)]
    f1 = tabla(rows, x2=120, size=12, label='Sociedad romana')
    f2 = rejilla(['Roma', 'Grecia', 'Ámbito'], [('', ['Júpiter', 'Zeus', 'cielo, rey']), ('', ['Juno', 'Hera', 'matrimonio']), ('', ['Minerva', 'Atenea', 'sabiduría']), ('', ['Marte', 'Ares', 'guerra']),
                                               ('', ['Venus', 'Afrodita', 'amor']), ('', ['Neptuno', 'Poseidón', 'mar']), ('', ['Mercurio', 'Hermes', 'comercio']), ('', ['Vesta', 'Hestia', 'hogar'])],
                 w0=10, cw=120, rh=24, size=12.5, label='Dioses romanos y griegos')
    return [('Sociedad romana', f1, 'Las diferencias de derechos dependían de ser libre o esclavo, ciudadano o no, y del patrimonio.'),
            ('Dioses', f2, 'Los romanos identificaron sus dioses con los griegos y adoptaron sus mitos. Muchos dan nombre a planetas, meses y días: martes, miércoles, jueves, viernes.')]


T = dict(
    n=11, id='sociedad', titulo='Sociedad, vida cotidiana, religión y mitos', bloque='La Antigüedad clásica', saberes=['D2', 'C1'],
    objetivo='Describir la organización social y familiar romana, la vida cotidiana (casa, educación, ocio, alimentación), la religión pública y doméstica y los principales mitos, leyendo textos latinos traducidos que los cuentan.',
    flash=[
        'Libres (ciudadanos o no) y esclavos; patricios y plebeyos; patronos y clientes.',
        'Pater familias: autoridad legal sobre mujer, hijos y esclavos de la casa.',
        'Nombre del ciudadano: praenomen, nomen (familia), cognomen: Marcus Tullius Cicero.',
        'Religión: dioses públicos (Júpiter, Juno, Minerva), lares y penates en casa; muy ritual.',
        'Ocio: termas, teatro, anfiteatro (gladiadores) y circo (carreras de carros).',
    ],
    cero=[
        'La sociedad romana era muy desigual: no tenía los mismos derechos un senador que un esclavo.',
        'La familia giraba en torno al padre, que tenía mucho poder.',
        'Los romanos creían en muchos dioses y tomaron gran parte de sus mitos de los griegos.',
    ],
    fondo=[
        ('Grupos sociales', r'''<p>La gran división era entre <b>libres</b> y <b>esclavos</b>. Entre los libres, los <b>ciudadanos</b> romanos tenían derechos políticos (votar, ser elegidos) y civiles; los extranjeros, no. Al principio los <b>patricios</b> monopolizaban el poder y los <b>plebeyos</b> lucharon durante siglos hasta lograr la igualdad política. Más tarde contó sobre todo la riqueza: los <b>senadores</b> y los <b>caballeros</b> (equites, ricos comerciantes) formaban la élite. Muchos pobres eran <b>clientes</b> de un patrono poderoso, que les ayudaba a cambio de apoyo político. Los <b>esclavos</b>, prisioneros de guerra o hijos de esclavas, no tenían derechos; podían ser liberados y convertirse en <b>libertos</b>.</p>'''),
        ('Familia y vida cotidiana', r'''<p>La <b>familia</b> incluía a todos los que vivían bajo la autoridad del <b>pater familias</b>, que decidía matrimonios y bienes. Las mujeres no votaban, pero las matronas tenían prestigio y gestionaban la casa; algunas, como Livia o Cornelia, tuvieron gran influencia. Los ricos vivían en la <b>domus</b>, con atrio e impluvio para recoger el agua de lluvia, y peristilo; los pobres, en pisos de alquiler (<b>insulae</b>). Los niños aprendían a leer con el <i>litterator</i>, luego gramática y después retórica. La comida principal era la <i>cena</i>, por la tarde. El ocio público incluía las <b>termas</b>, el <b>teatro</b>, el <b>anfiteatro</b> con combates de gladiadores y el <b>circo</b> con carreras de carros.</p>'''),
        ('Religión', r'''<p>La religión romana era <b>politeísta</b> y muy ritual: importaba cumplir correctamente los ritos y sacrificios para mantener la <i>pax deorum</i> (el favor de los dioses). Había un culto <b>público</b> a cargo de sacerdotes y magistrados (pontífices, vestales, augures que interpretaban señales) y un culto <b>doméstico</b> a los <b>lares</b> (protectores de la casa), los <b>penates</b> (de la despensa) y los antepasados. Los romanos asimilaron dioses de otros pueblos y, en época imperial, se rendía culto al emperador. El cristianismo, perseguido a ratos, fue legalizado en el 313 y declarado religión oficial en el 380.</p>'''),
        ('Mitos y textos', r'''<p>Los romanos adaptaron la <b>mitología</b> griega y la mezclaron con sus propias leyendas: Eneas, el troyano que llegó a Italia (contado por <b>Virgilio</b> en la <i>Eneida</i>), Rómulo y Remo, la loba. <b>Ovidio</b> recogió más de doscientos mitos de transformaciones en las <i>Metamorfosis</i> (Apolo y Dafne, Píramo y Tisbe, Ícaro). <b>Fedro</b> escribió fábulas en verso con animales, a imitación de Esopo. <b>Plauto</b> escribió comedias de enredos que siguen inspirando el teatro y el cine. Leer estos textos traducidos permite conocer qué temían, valoraban o les hacía reír.</p>
<div class="box trap"><b>Cuidado</b> No confundas los nombres griegos y romanos: en un texto latino es Venus, no Afrodita, y Hércules, no Heracles.</div>'''),
    ],
    reel='lat1-t11-sociedad', sim=('mitos', 'Explorador de mitos', 'Elige un mito: verás sus personajes, qué ocurre, qué simboliza y en qué obra latina se cuenta.'),
    ejemplos=[
        dict(t='Nombres romanos', enun=r'''<p>Analiza el nombre de <i>Gaius Iulius Caesar</i> y explica por qué su hija se llamaba Julia.</p>''',
             sol=r'''<p><i>Gaius</i>: praenomen (nombre personal); <i>Iulius</i>: nomen (la familia o gens Julia); <i>Caesar</i>: cognomen (rama de la familia, a veces un apodo). Las mujeres solían llevar solo el nomen en femenino: <b>Iulia</b>.</p>'''),
        dict(t='Origen de palabras', enun=r'''<p>¿Qué dios o qué costumbre romana hay detrás de: <i>miércoles, cereal, enero, candidato</i>?</p>''',
             sol=r'''<p><i>miércoles</i>: día de Mercurio. <i>cereal</i>: de Ceres, diosa de la agricultura. <i>enero</i>: de Ianuarius, mes de Jano, dios de las puertas y los comienzos. <i>candidato</i>: de <i>candidus</i> «blanco», porque quienes se presentaban a un cargo vestían una toga blanqueada.</p>'''),
        dict(t='Leer un mito', enun=r'''<p>Resume el mito de Ícaro (Ovidio, <i>Metamorfosis</i> VIII) y di qué enseñanza transmite.</p>''',
             sol=r'''<p>Dédalo construye alas de plumas y cera para escapar de Creta con su hijo Ícaro y le advierte que no vuele ni muy bajo ni muy alto. Ícaro, entusiasmado, se acerca al sol, la cera se derrite y cae al mar. Enseñanza: los peligros de la <b>imprudencia</b> y de no escuchar los consejos; el término medio.</p>'''),
    ],
    test=[
        dict(q='Un liberto era…', o=[
            ('Un antiguo esclavo liberado', True, 'Libre, con algunas limitaciones.'),
            ('Un patricio', False, 'No.'),
            ('Un extranjero', False, 'No.'),
            ('Un sacerdote', False, 'No.')]),
        dict(q='En «Marcus Tullius Cicero», Tullius es…', o=[
            ('El nomen: la familia', True, 'Gens Tullia.'),
            ('El praenomen', False, 'Es Marcus.'),
            ('El cognomen', False, 'Es Cicero.'),
            ('Un apodo', False, 'No.')]),
        dict(q='La diosa romana equivalente a Atenea es…', o=[
            ('Minerva', True, 'Sabiduría.'),
            ('Juno', False, 'Es Hera.'),
            ('Venus', False, 'Es Afrodita.'),
            ('Vesta', False, 'Es Hestia.')]),
        dict(q='En el circo romano se celebraban…', o=[
            ('Carreras de carros', True, 'Como en el Circo Máximo.'),
            ('Combates de gladiadores', False, 'Eso era en el anfiteatro.'),
            ('Comedias', False, 'Eso era en el teatro.'),
            ('Baños', False, 'Eso eran las termas.')]),
    ],
    trucos=['Circo, carros; anfiteatro, gladiadores; teatro, obras.', 'Los días de la semana esconden dioses: lunes (Luna), martes (Marte)…', 'Para los mitos, recuerda personaje + transformación + enseñanza.'],
    errores=['Llamar «circo» al anfiteatro.', 'Usar nombres griegos para dioses romanos.', 'Imaginar que todos los romanos eran ricos: la mayoría vivía con poco.'],
    videos=[('IPe9cgIOnFE', 'La religión y los dioses de la antigua Roma', 'Clases Particulares en Ávila')],
    mas=r'''<p>Visita la Casa de la Fortuna en Cartagena, una domus romana con pinturas y mosaicos, y localiza el atrio y las habitaciones. Después dibuja el plano de una domus y señala cada parte con su nombre latino.</p>''',
)
