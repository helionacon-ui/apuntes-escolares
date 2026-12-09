from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Meteorización', ['rotura de la roca', 'sin transporte'], MU), ('Erosión', ['arranque', 'de materiales'], C4), ('Transporte', ['agua, viento,', 'hielo'], C2),
                ('Sedimentación', ['depósito', 'en cuencas'], C5), ('Roca sedimentaria', ['compactación', 'y cementación'], C6)], label='Procesos geológicos externos')
    rows = [('Ramblas', 'cauces secos con avenidas súbitas', C2), ('Cárcavas (badlands)', 'erosión de margas: Abanilla, Mula', C4),
            ('Kárstico', 'disolución de caliza: simas y cuevas', AC), ('Litoral', 'acantilados, playas, Mar Menor y La Manga', C5),
            ('Riesgo sísmico', 'Lorca 2011', C3), ('Riesgo de inundación', 'DANA y gota fría', C6)]
    f2 = tabla(rows, x2=170, size=12.5, label='Relieve y riesgos en la Región de Murcia')
    return [('Procesos externos', f1, 'El Sol y la gravedad mueven estos procesos.'),
            ('Relieve local', f2, 'El clima semiárido y las lluvias torrenciales marcan el paisaje murciano.')]


T = dict(
    n=11, id='relieve', titulo='El modelado del relieve y los riesgos geológicos', bloque='Geología', saberes=['B3'],
    objetivo='Diferenciar procesos geológicos internos y externos, explicar la acción de los agentes geológicos sobre el relieve, y analizar los riesgos geológicos de la Región de Murcia y su prevención.',
    flash=[
        'Procesos internos (energía interna): levantan el relieve. Externos (Sol, gravedad): lo desgastan.',
        'Meteorización, erosión, transporte y sedimentación.',
        'Agentes: aguas superficiales y subterráneas, viento, mar, hielo y seres vivos.',
        'Riesgo = peligrosidad × exposición × vulnerabilidad.',
        'En Murcia: inundaciones (DANA), terremotos, erosión del suelo y desertificación.',
    ],
    cero=[
        'El paisaje cambia: unas fuerzas levantan montañas y otras las desgastan.',
        'El agua, el viento y el mar llevan materiales de un sitio a otro.',
        'Algunos procesos naturales pueden causar daños: son riesgos.',
    ],
    fondo=[
        ('Procesos externos', r'''<p>La <b>meteorización</b> rompe o altera la roca sin moverla: física (cambios de temperatura, cuñas de hielo) o química (disolución de la caliza). La <b>erosión</b> arranca los materiales, que se <b>transportan</b> y se <b>depositan</b> en zonas bajas. Con el tiempo, los sedimentos se compactan y forman rocas sedimentarias.</p>'''),
        ('Agentes y paisajes', r'''<p>Las <b>aguas superficiales</b> excavan valles y, en clima semiárido como el murciano, forman <b>ramblas</b> y <b>cárcavas</b> en las margas. Las <b>aguas subterráneas</b> disuelven la caliza y crean cuevas y simas (modelado kárstico). El <b>mar</b> forma acantilados, playas y flechas de arena como <b>La Manga</b>, que cierra el Mar Menor. El viento forma dunas, como las de Calblanque.</p>'''),
        ('Riesgos geológicos', r'''<p>El <b>riesgo</b> depende de la peligrosidad (probabilidad e intensidad del fenómeno), la exposición (personas y bienes en la zona) y la vulnerabilidad (cuánto daño sufren). En la Región, los más importantes son las <b>inundaciones</b> por lluvias torrenciales, los <b>terremotos</b> y la <b>desertificación</b>. Se reducen con <b>ordenación del territorio</b> (no construir en cauces), normas sismorresistentes, mapas de riesgo, sistemas de alerta y educación.</p>
<div class="box trap"><b>Cuidado</b> Una rambla seca no es un lugar seguro: con lluvias intensas puede llevar una avenida en minutos.</div>'''),
    ],
    reel='bg1e-t11-relieve', sim=('riesgo', 'Calcula el riesgo', 'Ajusta peligrosidad, exposición y vulnerabilidad de un municipio y aplica medidas de prevención para ver cómo baja el riesgo.'),
    ejemplos=[
        dict(t='Riesgo', enun='Dos pueblos sufren el mismo terremoto. Uno tiene edificios sismorresistentes. ¿Qué factor del riesgo es menor en él?',
             sol='<p>La vulnerabilidad: los edificios resisten mejor.</p><p class="sol-ok">Vulnerabilidad.</p>'),
        dict(t='Paisaje', enun='¿Qué proceso forma las cárcavas de Abanilla?',
             sol='<p>La erosión por aguas de arroyada sobre margas blandas, con poca vegetación y lluvias intensas.</p><p class="sol-ok">Erosión hídrica.</p>'),
        dict(t='Prevención', enun='Propón dos medidas frente a las inundaciones.',
             sol='<p>No construir en zonas inundables y mantener limpios los cauces; además, avisos de alerta y planes de evacuación.</p><p class="sol-ok">Ordenación y alerta.</p>'),
    ],
    test=[
        dict(q='Los procesos externos se deben sobre todo a…', o=[
            ('la energía del Sol y la gravedad', True, 'Mueven agua y aire.'),
            ('el calor interno', False, 'Es de los internos.'),
            ('el campo magnético', False, 'No.'),
            ('la Luna', False, 'Solo mareas.')]),
        dict(q='El modelado kárstico se forma sobre…', o=[
            ('calizas', True, 'Por disolución.'),
            ('granito', False, 'No.'),
            ('arena', False, 'No.'),
            ('basalto', False, 'No.')]),
        dict(q='La Manga del Mar Menor es…', o=[
            ('una flecha litoral de arena', True, 'Formada por el mar.'),
            ('un volcán', False, 'Aunque tiene islas volcánicas cerca.'),
            ('un glaciar', False, 'No.'),
            ('un delta', False, 'No.')]),
        dict(q='Construir lejos de las ramblas reduce…', o=[
            ('la exposición', True, 'Menos bienes en peligro.'),
            ('la peligrosidad', False, 'La lluvia sigue igual.'),
            ('la magnitud', False, 'No.'),
            ('la erosión', False, 'No directamente.')]),
    ],
    trucos=['Internos construyen, externos destruyen.', 'METS: meteorización, erosión, transporte, sedimentación.', 'Riesgo: peligro, exposición, vulnerabilidad.'],
    errores=['Confundir meteorización con erosión.', 'Pensar que las ramblas secas no son peligrosas.', 'Creer que el riesgo solo depende de la naturaleza.'],
    videos=[('h9tvU2bAJw0', 'Modelado del relieve: meteorización, erosión, transporte y sedimentación', 'Ángel Bardasco')],
    mas=r'''<p>Visita el Parque Regional de Calblanque o los badlands de Abanilla-Fortuna y fotografía ejemplos de erosión y sedimentación.</p>''',
)
