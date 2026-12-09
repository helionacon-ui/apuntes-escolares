from svgs import *
from ._fig import tabla


def figs():
    W, H = 440, 220
    b = arrow_defs()
    pasos = [(60, 'Sentidos', 'lo exterior', MU), (175, 'Interioridad', '«entra en ti mismo»', C4), (290, 'Razón', 'verdades eternas', C6), (395, 'Dios', 'la Verdad', AC)]
    for k, (x, a, e, c) in enumerate(pasos):
        y = 170 - k * 40
        b += f'<rect x="{x-52}" y="{y-22}" width="104" height="44" rx="8" fill="{c}" opacity=".12"/>' + txt(x, y - 3, a, c, 12, 'middle', True) + txt(x, y + 13, e, FG, 10, 'middle')
        if k:
            b += line(pasos[k - 1][0] + 52, 170 - (k - 1) * 40, x - 54, y + 2, c, 1.8, arrow=True)
    b += txt(W / 2, 206, 'Iluminación: Dios hace posible que la mente vea lo verdadero', MU, 10.5, 'middle')
    f1 = svg(W, H, b, 'El camino de la interioridad en Agustín de Hipona')
    rows = [('Ciudad de Dios', 'amor a Dios hasta el desprecio de sí', AC),
            ('Ciudad terrena', 'amor a sí hasta el desprecio de Dios', C5),
            ('Historia', 'lucha de ambas, con un final', C6),
            ('Estado', 'debe someterse a la ley de Dios', C4)]
    f2 = tabla(rows, x2=130, size=11.5, label='Las dos ciudades de Agustín de Hipona')
    return [('Hacia dentro y hacia arriba', f1, 'La verdad no se halla fuera, sino en el interior del alma, donde Dios ilumina la razón.'),
            ('Las dos ciudades', f2, 'No son dos Estados: son dos amores que conviven mezclados en la historia.')]


T = dict(
    n=4, id='agustin', titulo='Agustín de Hipona: fe, razón, libertad y las dos ciudades', bloque='Filosofía medieval', saberes=['A4', 'D1'],
    objetivo='Explicar la relación entre fe y razón en Agustín, su teoría de la iluminación, el problema del mal y la libertad, y su filosofía de la historia en La ciudad de Dios.',
    flash=[
        'Fe y razón colaboran: «comprende para creer, cree para comprender». La verdad es una y se halla en Dios.',
        'Contra el escepticismo: «si me engaño, existo» (si fallor, sum).',
        'Iluminación: la mente conoce las verdades eternas porque Dios la ilumina. Camino de la interioridad.',
        'El mal no es una sustancia: es privación de bien. El mal moral nace del libre albedrío mal usado; hace falta la gracia.',
        'Dos ciudades: la de Dios (amor a Dios) y la terrena (amor a sí mismo). La historia tiene sentido y un final.',
    ],
    cero=[
        'Agustín vivió en el norte de África cuando el Imperio romano se desmoronaba. De joven buscó la verdad en muchas escuelas, hasta convertirse al cristianismo.',
        'Combinó la Biblia con la filosofía de Platón: la verdad está dentro de nosotros y Dios es la luz que nos permite verla.',
        'Cuando los godos saquearon Roma en 410, escribió La ciudad de Dios para explicar qué sentido tiene la historia.',
    ],
    fondo=[
        ('Contexto', r'''<p>Agustín (354-430) nació en Tagaste (actual Argelia). Fue profesor de retórica, maniqueo durante años, se acercó al escepticismo y al neoplatonismo y se convirtió al cristianismo en Milán (386). Fue obispo de Hipona. Obras: <i>Confesiones</i>, <i>Sobre el libre albedrío</i>, <i>La Trinidad</i> y <i>La ciudad de Dios</i>, escrita tras el saqueo de Roma por Alarico (410), cuando los paganos acusaban al cristianismo de la caída. Es el gran puente entre la filosofía griega (sobre todo Platón y Plotino) y el pensamiento cristiano.</p>'''),
        ('Fe, razón y conocimiento', r'''<p>Para Agustín no hay separación entre filosofía y teología: hay una sola verdad. La razón prepara para la fe y la fe ilumina la razón («cree para comprender, comprende para creer»). Frente a los escépticos, encuentra una certeza en el propio pensamiento: <b>si me engaño, existo</b>, idea que anticipa a Descartes. El conocimiento tiene grados: la sensación, la razón inferior (ciencia de lo temporal) y la razón superior (sabiduría de lo eterno). Las verdades eternas (matemáticas, morales) no pueden venir de cosas cambiantes ni de la mente finita: las vemos gracias a la <b>iluminación</b> divina. Las Ideas de Platón pasan a ser ideas en la mente de Dios (<b>ejemplarismo</b>). El camino a Dios es la <b>interioridad</b>: «no salgas fuera, vuelve a ti mismo; en el interior del hombre habita la verdad».</p>'''),
        ('Mal, libertad e historia', r'''<p>Si Dios es bueno y creador, ¿de dónde viene el mal? Agustín rechaza el maniqueísmo (dos principios, bien y mal): el mal <b>no es un ser</b>, sino <b>privación</b> o ausencia de bien. El mal moral procede del <b>libre albedrío</b>, que el ser humano usa mal al preferir bienes inferiores a Dios. Tras el pecado original, la voluntad está debilitada y necesita la <b>gracia</b> de Dios para obrar bien; la verdadera <b>libertad</b> es querer el bien. El orden moral es un <b>orden del amor</b>: «ama y haz lo que quieras». En <b>La ciudad de Dios</b>, la humanidad se divide por dos amores: la <b>ciudad de Dios</b> y la <b>ciudad terrena</b>, mezcladas en la historia hasta el juicio final. La historia es <b>lineal</b> (creación, encarnación, fin), no cíclica como para los griegos. El Estado es necesario por el pecado y es justo solo si respeta la ley de Dios; la Iglesia es la mejor imagen de la ciudad de Dios en la tierra (lo que más tarde se llamó <b>agustinismo político</b>).</p>
<div class="box trap"><b>Cuidado</b> Las dos ciudades no son la Iglesia y el Imperio: son dos amores que atraviesan a todas las personas e instituciones.</div>'''),
    ],
    reel='f-t4-agustin', sim=('ciudades', 'Clasificador de las dos ciudades', 'Lee situaciones y decide a qué amor responden según Agustín. El simulador explica cada respuesta con su idea clave: orden del amor, libre albedrío o gracia.'),
    ejemplos=[
        dict(t='Analiza', enun=r'''<p>Explica la solución de Agustín al problema del mal.</p>''',
             sol=r'''<p>Distingue el <b>mal físico</b> (enfermedad, desastres), que forma parte de un orden finito creado y no es un ser, y el <b>mal moral</b>, que procede del mal uso del <b>libre albedrío</b>: la voluntad se aparta del Bien supremo para preferir bienes inferiores. Dios no crea el mal: crea seres libres, y la libertad es un bien aunque pueda usarse mal. Así salva la bondad de Dios y la responsabilidad humana.</p>'''),
        dict(t='Relaciona', enun=r'''<p>Relaciona «si me engaño, existo» con el cogito de Descartes.</p>''',
             sol=r'''<p>Ambos buscan una certeza frente a la duda en el propio sujeto que piensa: aunque me equivoque, para equivocarme tengo que existir. Pero en <b>Agustín</b> es un argumento contra los escépticos dentro de un camino hacia Dios desde la fe; en <b>Descartes</b> es el primer principio de un sistema racional que se construye con método y que funda la filosofía moderna del sujeto.</p>'''),
        dict(t='Disertación', enun=r'''<p>¿Tiene sentido la historia?</p>''',
             sol=r'''<p>Esquema: <b>Agustín</b>: sí, es lineal y providencial, avanza hacia un fin. <b>Marx</b> laiciza esta idea: la historia avanza por la lucha de clases hacia una sociedad sin clases. <b>Nietzsche</b> lo rechaza: el eterno retorno niega un final. <b>Postura</b>: la historia no tiene un sentido garantizado, pero los seres humanos le dan sentido con sus proyectos (como diría Ortega). Ejemplo: Cartagena ha sido púnica, romana, bizantina, musulmana y castellana sin un plan previo.</p>'''),
    ],
    test=[
        dict(q='Para Agustín, el mal es…', o=[
            ('Privación de bien', True, 'No tiene ser propio.'),
            ('Un principio eterno opuesto al bien', False, 'Eso es el maniqueísmo, que rechaza.'),
            ('Una convención social', False, 'No.'),
            ('Una ilusión de los sentidos', False, 'No.')]),
        dict(q='La teoría de la iluminación explica…', o=[
            ('Cómo conocemos verdades eternas', True, 'Dios ilumina la mente.'),
            ('La creación del mundo', False, 'No.'),
            ('El origen del Estado', False, 'No.'),
            ('La percepción sensible', False, 'No.')]),
        dict(q='La ciudad terrena se define por…', o=[
            ('El amor a sí mismo hasta el desprecio de Dios', True, 'Es un amor, no un lugar.'),
            ('Ser el Imperio romano', False, 'No es un Estado concreto.'),
            ('No tener leyes', False, 'No.'),
            ('Estar formada por paganos', False, 'Atraviesa a todos.')]),
        dict(q='Para Agustín, la historia es…', o=[
            ('Lineal y con un fin', True, 'De la creación al juicio final.'),
            ('Cíclica', False, 'Esa era la visión griega.'),
            ('Un eterno retorno', False, 'Nietzsche.'),
            ('Lucha de clases', False, 'Marx.')]),
    ],
    trucos=['Agustín = Platón cristianizado: interioridad, iluminación, Ideas en la mente de Dios.', 'Fe y razón: Agustín las une; Tomás las distingue y armoniza.', 'Para relacionar: Descartes (certeza del yo), Marx y Nietzsche (sentido de la historia).'],
    errores=['Decir que para Agustín Dios crea el mal.', 'Identificar la ciudad de Dios con la Iglesia sin matizar.', 'Confundir libre albedrío (capacidad de elegir) con libertad (elegir el bien).'],
    videos=[('_6U7Moz9w3o', 'Agustín de Hipona (más fácil de lo que piensas)', 'Titi CLB')],
    mas=r'''<p>En el Museo Arqueológico Municipal de Cartagena se pueden ver restos de la Carthago Spartaria de la Antigüedad tardía, la época en que vivió Agustín. El <a href="https://www.cervantesvirtual.com/" rel="noopener" target="_blank">Cervantes Virtual</a> tiene ediciones de las <i>Confesiones</i>.</p>''',
)
