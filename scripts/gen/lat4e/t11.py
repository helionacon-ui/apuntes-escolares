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
    n=11, id='sociedad', titulo='Vida cotidiana, mitos y literatura', bloque='La Antigüedad clásica', saberes=['D2', 'C1'],
    objetivo='Describir la sociedad y la vida cotidiana de Roma, reconocer los dioses y mitos principales y su huella en nuestra cultura, y conocer algunos autores latinos.',
    flash=[
        'Sociedad: patricios, plebeyos, esclavos y libertos.',
        'Familia: el pater familias tenía autoridad sobre todos.',
        'Casa: domus (ricos) e insula (bloque de pisos).',
        'Dioses: Júpiter, Juno, Minerva, Marte, Venus, Neptuno…',
        'Autores: Virgilio (Eneida), Ovidio (Metamorfosis), Cicerón, César.',
    ],
    cero=[
        'Los romanos vivían en ciudades con foros, termas y teatros.',
        'Creían en muchos dioses, parecidos a los griegos.',
        'Sus mitos inspiran todavía películas, cuadros y nombres de marcas.',
    ],
    fondo=[
        ('La sociedad y la familia', r'''<p>Había personas <b>libres</b> (ciudadanos y no ciudadanos) y <b>esclavos</b>. Entre los ciudadanos, los <b>patricios</b> eran las familias antiguas y los <b>plebeyos</b>, la mayoría. Un esclavo liberado era un <b>liberto</b>. En la familia mandaba el <i>pater familias</i>. Los ricos vivían en una <i>domus</i>, con atrio y peristilo, como la Casa de la Fortuna de Cartagena; la mayoría, en <i>insulae</i>, edificios de pisos.</p>'''),
        ('Ocio y educación', r'''<p>Los niños aprendían a leer con el <i>litterator</i>, después gramática y, algunos, retórica. Para el ocio había <b>termas</b>, <b>teatro</b> (comedias y tragedias, como en el teatro de Carthago Nova), <b>anfiteatro</b> (gladiadores) y <b>circo</b> (carreras de carros).</p>'''),
        ('Dioses, mitos y autores', r'''<p>Los romanos identificaron sus dioses con los griegos: Júpiter-Zeus, Juno-Hera, Minerva-Atenea, Marte-Ares, Venus-Afrodita, Neptuno-Poseidón. Muchos nombres siguen vivos: los planetas, los meses (marzo, de Marte) y los días (martes, miércoles, jueves, viernes). <b>Virgilio</b> contó en la <i>Eneida</i> el viaje de Eneas desde Troya; <b>Ovidio</b> reunió en las <i>Metamorfosis</i> mitos como los de Dédalo e Ícaro, Eco y Narciso o Faetón.</p>
<div class="box trap"><b>Cuidado</b> Los dioses griegos y romanos no son «los mismos con otro nombre»: los romanos adaptaron los mitos griegos a su religión.</div>'''),
    ],
    reel='la4-t11-sociedad', sim=('mitos', 'Explorador de mitos', 'Elige un mito: verás sus personajes, qué ocurre, qué simboliza y en qué obra latina se cuenta.'),
    ejemplos=[
        dict(t='Huella', enun='¿De qué dioses vienen martes, miércoles, jueves y viernes?',
             sol='<p>Martes (Marte), miércoles (Mercurio), jueves (Júpiter), viernes (Venus).</p><p class="sol-ok">Dies Martis, Mercurii, Iovis, Veneris.</p>'),
        dict(t='Mito', enun='¿Qué enseña el mito de Dédalo e Ícaro?',
             sol='<p>Ícaro voló con alas de cera y plumas, se acercó demasiado al sol y cayó al mar: advierte contra la imprudencia y la desmesura.</p><p class="sol-ok">Ovidio, Metamorfosis VIII.</p>'),
        dict(t='Vivienda', enun='¿Qué diferencia hay entre domus e insula?',
             sol='<p>La <i>domus</i> era la casa unifamiliar de los ricos; la <i>insula</i>, un bloque de pisos para la mayoría.</p><p class="sol-ok">De insula viene «isla».</p>'),
    ],
    test=[
        dict(q='Un liberto era…', o=[
            ('un esclavo liberado', True, 'Libre, con limitaciones.'),
            ('un patricio', False, 'No.'),
            ('un soldado', False, 'No.'),
            ('un sacerdote', False, 'No.')]),
        dict(q='La equivalente romana de Atenea es…', o=[
            ('Minerva', True, 'Sabiduría.'),
            ('Venus', False, 'Afrodita.'),
            ('Juno', False, 'Hera.'),
            ('Diana', False, 'Ártemis.')]),
        dict(q='La Eneida la escribió…', o=[
            ('Virgilio', True, 'Época de Augusto.'),
            ('Ovidio', False, 'Metamorfosis.'),
            ('Cicerón', False, 'Discursos.'),
            ('César', False, 'Comentarios.')]),
        dict(q='En Cartagena se conserva una domus llamada…', o=[
            ('Casa de la Fortuna', True, 'Con pinturas y mosaicos.'),
            ('Casa de Augusto', False, 'Está en Roma.'),
            ('Domus Aurea', False, 'Nerón, Roma.'),
            ('Villa Adriana', False, 'Tívoli.')]),
    ],
    trucos=['Días de la semana = dioses.', 'Domus rica, insula popular.', 'Virgilio Eneida; Ovidio Metamorfosis.'],
    errores=['Llamar «gladiadores» a los actores del teatro.', 'Pensar que todos los romanos eran ciudadanos.', 'Confundir mitos griegos y romanos sin matiz.'],
    videos=[('IPe9cgIOnFE', 'La religión y los dioses de la antigua Roma', 'Clases Particulares en Ávila')],
    mas=r'''<p>Visita el Museo del Teatro Romano y la Casa de la Fortuna en Cartagena y anota tres objetos de la vida cotidiana.</p>''',
)
