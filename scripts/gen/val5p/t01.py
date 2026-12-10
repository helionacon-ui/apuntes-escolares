from svgs import *
from ._fig import tabla


def figs():
    rows = [('Alegría', 'algo bueno ha pasado', C6), ('Tristeza', 'he perdido algo', C2), ('Miedo', 'hay un peligro', C5), ('Enfado', 'algo me parece injusto', C4), ('Asco', 'algo me hace daño', C3), ('Sorpresa', 'algo inesperado', AC)]
    f1 = tabla(rows, x2=130, size=15, label='Emociones básicas')
    rows2 = [('Para', 'detente un momento', C4), ('Respira', 'despacio, tres veces', C2), ('Nombra', '«estoy enfadado»', C3), ('Elige', 'qué hacer sin hacer daño', C6)]
    f2 = tabla(rows2, x2=110, size=15, label='Gestionar una emoción fuerte')
    return [('Todas sirven', f1, 'No hay emociones buenas ni malas: todas nos dan información.'),
            ('El semáforo de las emociones', f2, 'Lo que sientes no se elige; lo que haces, sí.')]


T = dict(
    n=1, id='quien-soy', titulo='Quién soy y cómo me siento', bloque='Autoconocimiento y autonomía moral', saberes=['A1'],
    objetivo='Conocer tus cualidades, reconocer y nombrar tus emociones, gestionarlas sin hacer daño a nadie y ponerte en el lugar de los demás.',
    flash=[
        'Cada persona es única: cualidades, gustos y cosas que mejorar.',
        'Emociones básicas: alegría, tristeza, miedo, enfado, asco y sorpresa.',
        'Ponerles nombre ayuda a controlarlas.',
        'Para, respira, nombra y elige.',
        'Empatía: ponerse en el lugar del otro.',
    ],
    cero=[
        'Antes de un examen es normal sentir nervios: es el miedo que te avisa.',
        'Si un amigo está triste, preguntarle «¿qué te pasa?» es empatía.',
        'Decir «estoy enfadado porque…» es mejor que gritar.',
    ],
    fondo=[
        ('Conocerme', r'''<p>Tu <b>identidad</b> es todo lo que te hace ser tú: tu forma de ser, tus gustos, tu familia, tus amistades, el lugar donde vives. La <b>autoestima</b> es cómo te valoras: quererse no es creerse mejor que nadie, sino aceptar tus cualidades y lo que puedes mejorar.</p>'''),
        ('Las emociones', r'''<p>Las <b>emociones</b> son reacciones del cuerpo y de la mente ante lo que pasa: <b>alegría</b>, <b>tristeza</b>, <b>miedo</b>, <b>enfado</b>, <b>asco</b> y <b>sorpresa</b>. Todas son útiles: el miedo nos protege y el enfado nos avisa de algo injusto. Lo importante es qué hacemos con ellas: <b>para</b>, <b>respira</b>, <b>ponle nombre</b> y <b>elige</b> una respuesta que no haga daño.</p>'''),
        ('Empatía y asertividad', r'''<p>La <b>empatía</b> es entender cómo se siente otra persona. La <b>asertividad</b> es decir lo que piensas y sientes con respeto: ni callarte siempre ni gritar.</p>
<div class="box tip"><b>Idea</b> Si algo te preocupa mucho, cuéntaselo a un adulto de confianza: tu familia, tu tutor o tu tutora.</div>'''),
    ],
    reel='v5p-t1-emociones', sim=('emociones', '¿Qué emoción es?', 'Lee cada situación y elige la emoción. Después, elige la respuesta asertiva.'),
    ejemplos=[
        dict(t='Nombrar', enun='Tu hermano rompe tu dibujo sin querer y notas calor en la cara. ¿Qué emoción es y qué haces?',
             sol='<p>Es enfado. Para y respira antes de reaccionar.</p><p class="sol-ok">«Me he enfadado porque me gustaba mucho; ¿me ayudas a arreglarlo?»</p>'),
        dict(t='Empatía', enun='Una compañera nueva come sola en el recreo. ¿Qué puede sentir y qué haces?',
             sol='<p>Puede sentir tristeza o vergüenza.</p><p class="sol-ok">Invitarla a sentarse con tu grupo y presentarle a tus amigos.</p>'),
        dict(t='Autoestima', enun='Escribe una cualidad tuya y algo que quieras mejorar.',
             sol='<p>Conocerse es ver las dos cosas.</p><p class="sol-ok">Por ejemplo: «Soy buen compañero» y «quiero ser más ordenado con mis cosas».</p>'),
    ],
    test=[
        dict(q='El miedo sirve para…', o=[
            ('avisarnos de un peligro', True, 'Nos protege.'),
            ('nada', False, 'Todas las emociones sirven.'),
            ('hacer daño', False, 'No.'),
            ('ganar siempre', False, 'No.')]),
        dict(q='Ponerse en el lugar del otro es…', o=[
            ('empatía', True, 'Entender cómo se siente.'),
            ('autoestima', False, 'Es cómo te valoras tú.'),
            ('enfado', False, 'No.'),
            ('egoísmo', False, 'Lo contrario.')]),
        dict(q='Ante un enfado fuerte, lo primero es…', o=[
            ('parar y respirar', True, 'Antes de actuar.'),
            ('gritar', False, 'No.'),
            ('pegar', False, 'Nunca.'),
            ('romper algo', False, 'No.')]),
        dict(q='Tener buena autoestima es…', o=[
            ('valorarse y aceptar lo que puedes mejorar', True, 'Sin creerse superior.'),
            ('creerse mejor que nadie', False, 'Eso es arrogancia.'),
            ('no equivocarse nunca', False, 'Todos nos equivocamos.'),
            ('ser el más popular', False, 'No.')]),
    ],
    trucos=['Para, respira, nombra, elige.', '«Me siento… porque…»: la frase mágica.'],
    errores=['Pensar que hay emociones prohibidas.', 'Esconder siempre lo que sientes.', 'Reírse de cómo se siente otro.'],
    videos=[('niydnirJM6E', 'Aprende sobre la alegría y las emociones', 'Smile and Learn - Español')],
    mas=r'''<p>Haz un «diario de emociones» una semana: cada noche apunta qué sentiste y por qué. Compártelo con tu familia si quieres.</p>''',
)
