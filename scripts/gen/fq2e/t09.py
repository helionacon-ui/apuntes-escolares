from svgs import *
from ._fig import tabla


def figs():
    w, b = 440, ''
    y0 = 120
    b += f'<rect x="20" y="{y0}" width="400" height="80" fill="{C2}" opacity=".18"/>' + line(20, y0, 420, y0, FG, 1.5)
    b += line(220, 20, 220, 210, MU, 1, dash=True)
    b += line(120, 30, 220, y0, AC, 2.5, arrow=True) + line(220, y0, 320, 30, C6, 2.5, arrow=True) + line(220, y0, 268, 200, C4, 2.5, arrow=True)
    b += txt(150, 50, 'rayo incidente', AC, 12) + txt(300, 50, 'reflejado', C6, 12) + txt(300, 185, 'refractado', C4, 12)
    b += txt(60, 110, 'aire', MU, 12) + txt(60, 145, 'agua', MU, 12) + txt(226, 16, 'normal', MU, 11, 'start')
    b += txt(220, 228, 'Al entrar en el agua la luz va más despacio y se acerca a la normal', FG, 12)
    f1 = svg(w, 240, b, 'Reflexión y refracción')
    rows = [('Propagación', 'en línea recta: sombras y eclipses', AC), ('Velocidad', 'unos 300 000 km/s en el vacío', C2), ('Reflexión', 'rebota: espejos; ángulo incidente = reflejado', C6),
            ('Refracción', 'se desvía al cambiar de medio: lápiz «roto» en un vaso', C4), ('Dispersión', 'la luz blanca se separa en colores: arcoíris', C5), ('Espectro', 'visible, infrarrojo, ultravioleta…', C3)]
    f2 = tabla(rows, x2=120, size=12.5, label='Propiedades de la luz')
    return [('Un rayo que cambia de medio', f1, 'La normal es la línea perpendicular a la superficie en el punto de incidencia.'),
            ('Cómo se comporta la luz', f2, 'Vemos los objetos porque reflejan la luz que llega a nuestros ojos.')]


T = dict(
    n=9, id='luz', titulo='La luz', bloque='La energía', saberes=['C3'],
    objetivo='Describir la naturaleza y la propagación de la luz, explicar la reflexión, la refracción y la dispersión con ejemplos cotidianos, y relacionar el color y la radiación ultravioleta con la salud.',
    flash=[
        'La luz se propaga en línea recta a unos 300 000 km/s en el vacío.',
        'Cuerpos luminosos (emiten luz) e iluminados (la reflejan).',
        'Reflexión: el ángulo de incidencia es igual al de reflexión.',
        'Refracción: la luz se desvía al cambiar de medio.',
        'La luz blanca es mezcla de colores; un objeto rojo refleja el rojo.',
    ],
    cero=[
        'La luz del Sol tarda unos ocho minutos en llegar a la Tierra.',
        'Sin luz no vemos nada: los ojos captan la luz reflejada.',
        'El arcoíris es luz del Sol separada por las gotas de lluvia.',
    ],
    fondo=[
        ('Naturaleza y propagación', r'''<p>La luz es una forma de energía que viaja como una <b>onda electromagnética</b> y no necesita un medio material: atraviesa el vacío del espacio. Se propaga en <b>línea recta</b>, por eso se forman <b>sombras</b> y <b>eclipses</b>. Los materiales pueden ser <b>transparentes</b> (vidrio), <b>translúcidos</b> (papel vegetal) u <b>opacos</b> (madera). En el vacío viaja a unos 300 000 km/s; en el agua o el vidrio, más despacio.</p>'''),
        ('Reflexión y refracción', r'''<p>En la <b>reflexión</b> la luz rebota en una superficie: en un espejo plano el ángulo de incidencia es igual al de reflexión y la imagen parece estar detrás del espejo. En la <b>refracción</b> la luz cambia de dirección al pasar a un medio donde su velocidad es distinta: por eso una cuchara parece quebrada dentro de un vaso de agua y una piscina parece menos profunda de lo que es. Las <b>lentes</b> de las gafas y de las cámaras usan la refracción.</p>'''),
        ('Color y salud', r'''<p>La luz blanca contiene todos los colores; un prisma o las gotas de lluvia la <b>dispersan</b>. Un objeto verde absorbe los demás colores y refleja el verde; uno negro los absorbe casi todos (y se calienta más). Más allá del violeta está la <b>radiación ultravioleta</b>: en la Región, con muchas horas de sol, el índice UV en verano es muy alto, y protegerse con gorra, gafas homologadas y crema solar evita quemaduras y daños en la piel y los ojos.</p>
<div class="box trap"><b>Cuidado</b> Nunca mires directamente al Sol, ni siquiera durante un eclipse, sin gafas especiales homologadas.</div>'''),
    ],
    reel='fq2-t9-luz', sim=('rayos', 'Reflexión y refracción', 'Cambia el ángulo de incidencia y el segundo medio: verás el rayo reflejado y el refractado.'),
    ejemplos=[
        dict(t='Tiempo', enun='La Luna está a unos 384 000 km. ¿Cuánto tarda su luz reflejada en llegarnos?',
             sol=r'<p>\(t=\frac dv=\frac{384\,000}{300\,000}\).</p><p class="sol-ok">Unos 1,3 s.</p>'),
        dict(t='Reflexión', enun='Un rayo llega a un espejo formando 35° con la normal. ¿Qué ángulo forma el rayo reflejado?',
             sol='<p>Ley de la reflexión.</p><p class="sol-ok">35° con la normal, al otro lado.</p>'),
        dict(t='Color', enun='¿Por qué en verano conviene vestir de colores claros en Murcia?',
             sol='<p>Absorber o reflejar.</p><p class="sol-ok">Porque los colores claros reflejan más luz y absorben menos energía, así que la ropa se calienta menos.</p>'),
    ],
    test=[
        dict(q='La luz viaja más rápido en…', o=[
            ('el vacío', True, 'Unos 300 000 km/s.'),
            ('el agua', False, 'Más lenta.'),
            ('el vidrio', False, 'Más lenta.'),
            ('el hierro', False, 'Es opaco.')]),
        dict(q='Un lápiz parece roto dentro de un vaso de agua por…', o=[
            ('la refracción', True, 'Cambio de medio.'),
            ('la reflexión', False, 'No.'),
            ('la dispersión', False, 'No.'),
            ('la absorción', False, 'No.')]),
        dict(q='Un material translúcido…', o=[
            ('deja pasar la luz pero no se ve nítido a través de él', True, 'Como el papel vegetal.'),
            ('no deja pasar la luz', False, 'Eso es opaco.'),
            ('se ve perfectamente a través', False, 'Eso es transparente.'),
            ('emite luz', False, 'Eso es luminoso.')]),
        dict(q='Un objeto se ve rojo porque…', o=[
            ('refleja la luz roja y absorbe las demás', True, 'El color que vemos es el reflejado.'),
            ('absorbe la luz roja', False, 'Es al revés.'),
            ('emite luz roja', False, 'No, salvo que sea luminoso.'),
            ('está caliente', False, 'No.')]),
    ],
    trucos=['Reflexión: rebota. Refracción: se tuerce.', 'Los ángulos se miden desde la normal.', 'Color visto = color reflejado.'],
    errores=['Medir los ángulos desde la superficie.', 'Pensar que la luz necesita aire para viajar.', 'Creer que un día nublado no hay radiación UV.'],
    videos=[('SlnmjvYvkKE', 'Propiedades de la luz: reflexión y refracción', 'Fabro Phys')],
    mas=r'''<p>Construye una cámara oscura con una caja de zapatos, papel vegetal y un agujero pequeño. Apunta a una ventana iluminada: ¿cómo aparece la imagen? Explícalo con la propagación rectilínea.</p>''',
)
