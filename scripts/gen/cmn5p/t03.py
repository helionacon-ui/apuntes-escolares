from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Digestivo', ['saca los nutrientes', 'de los alimentos'], C4), ('Respiratorio', ['toma oxígeno,', 'expulsa CO₂'], AC), ('Circulatorio', ['reparte todo', 'por la sangre'], C5), ('Excretor', ['elimina', 'desechos (orina)'], C3)],
               label='La nutrición', bw=110, gap=24, h=82, size=13.5, filas=2)
    rows = [('Boca', 'mastica y ensaliva', AC), ('Estómago', 'mezcla con jugos', C2), ('Intestino delgado', 'absorbe los nutrientes', C3), ('Intestino grueso', 'forma las heces', C4), ('Pulmones', 'intercambian gases', C5), ('Corazón', 'bombea la sangre', C6)]
    f2 = tabla(rows, x2=150, size=14, label='Órganos clave')
    return [('Cuatro aparatos en equipo', f1, 'Los nutrientes y el oxígeno llegan a cada célula gracias a la sangre.'),
            ('Qué hace cada órgano', f2, 'El corazón late unas 70 veces por minuto en reposo en un adulto; en un niño, algo más.')]


T = dict(
    n=3, id='nutricion', titulo='El cuerpo humano: la nutrición', bloque='Cultura científica', saberes=['A3'],
    objetivo='Explicar cómo trabajan juntos los aparatos digestivo, respiratorio, circulatorio y excretor para nutrir el cuerpo, y relacionarlo con hábitos saludables.',
    flash=[
        'Digestivo: boca, esófago, estómago, intestinos.',
        'Respiratorio: nariz, tráquea, bronquios, pulmones.',
        'Circulatorio: corazón, arterias, venas, capilares.',
        'Excretor: riñones, vejiga; también el sudor.',
        'La sangre lleva nutrientes y oxígeno a las células.',
    ],
    cero=[
        'Comer no es lo mismo que nutrirse: el cuerpo tiene que aprovechar lo que comes.',
        'Al correr respiras más deprisa y el corazón late más rápido.',
        'Beber agua ayuda a los riñones.',
    ],
    fondo=[
        ('El aparato digestivo', r'''<p>En la <b>boca</b> se mastica y la saliva empieza la digestión. El alimento baja por el <b>esófago</b> al <b>estómago</b>, que lo mezcla con jugos. En el <b>intestino delgado</b> los nutrientes pasan a la sangre. Lo que no se aprovecha sale por el <b>intestino grueso</b> como heces.</p>'''),
        ('Respiración y circulación', r'''<p>El aire entra por la nariz, baja por la <b>tráquea</b> y los <b>bronquios</b> y llega a los <b>pulmones</b>. Allí la sangre toma <b>oxígeno</b> y deja <b>dióxido de carbono</b>.</p>
<p>El <b>corazón</b> es un músculo que bombea la sangre. Las <b>arterias</b> la llevan desde el corazón; las <b>venas</b> la devuelven; los <b>capilares</b>, muy finos, llegan a cada célula.</p>'''),
        ('Excreción y salud', r'''<p>Los <b>riñones</b> filtran la sangre y forman la <b>orina</b>, que se guarda en la vejiga. El sudor también elimina desechos.</p>
<p>Hábitos: comer variado, beber agua, no fumar nunca, hacer ejercicio y lavarse las manos antes de comer.</p>
<div class="box key"><b>Idea clave</b> Los cuatro aparatos trabajan como un equipo: si uno falla, los demás lo notan.</div>'''),
    ],
    reel='c5p-t3-nutricion', sim=('aparatos', '¿Qué aparato es?', 'Lee lo que pasa en el cuerpo y elige qué aparato de la nutrición actúa.'),
    ejemplos=[
        dict(t='Recorrido', enun='Ordena el camino de un trozo de pan: estómago, boca, intestino delgado, esófago.',
             sol='<p>De arriba abajo.</p><p class="sol-ok">Boca → esófago → estómago → intestino delgado.</p>'),
        dict(t='Ejercicio', enun='¿Por qué respiras más deprisa al subir corriendo las escaleras?',
             sol='<p>Los músculos trabajan más.</p><p class="sol-ok">Los músculos necesitan más oxígeno; los pulmones y el corazón trabajan más rápido para dárselo.</p>'),
        dict(t='Excreción', enun='¿Qué órgano forma la orina?',
             sol='<p>Filtra la sangre.</p><p class="sol-ok">Los riñones.</p>'),
    ],
    test=[
        dict(q='Los nutrientes pasan a la sangre en…', o=[
            ('el intestino delgado', True, 'Allí se absorben.'),
            ('la boca', False, 'Allí empieza la digestión.'),
            ('el esófago', False, 'Es solo un tubo de paso.'),
            ('los pulmones', False, 'Allí pasa el oxígeno.')]),
        dict(q='Las arterias llevan la sangre…', o=[
            ('desde el corazón al cuerpo', True, 'Salen del corazón.'),
            ('desde el cuerpo al corazón', False, 'Eso hacen las venas.'),
            ('a la vejiga', False, 'No.'),
            ('al estómago solo', False, 'No.')]),
        dict(q='En los pulmones la sangre toma…', o=[
            ('oxígeno', True, 'Y deja dióxido de carbono.'),
            ('orina', False, 'No.'),
            ('nutrientes', False, 'Eso es en el intestino.'),
            ('saliva', False, 'No.')]),
        dict(q='¿Qué aparato forma la orina?', o=[
            ('el excretor', True, 'Riñones y vejiga.'),
            ('el digestivo', False, 'Forma las heces.'),
            ('el respiratorio', False, 'No.'),
            ('el circulatorio', False, 'Transporta, pero no forma la orina.')]),
    ],
    trucos=['Arterias = salen (A de «a fuera»). Venas = vuelven.', 'Dibuja el recorrido del alimento con flechas.'],
    errores=['Pensar que la digestión termina en el estómago.', 'Confundir arterias y venas.', 'Creer que solo respiramos por la boca.'],
    videos=[('TL88Ejn906k', 'El aparato digestivo', 'La BiBlioTHeKa')],
    mas=r'''<p>Mide tus pulsaciones en reposo y después de saltar un minuto. ¿Cuánto suben? En ESO estudiarás cada aparato con más detalle.</p>''',
)
