from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Estereotipo', ['idea', 'simplificada'], C2), ('Prejuicio', ['juicio', 'negativo'], C5), ('Discriminación', ['trato', 'injusto'], C4), ('Delito de odio', ['violencia', 'o amenaza'], AC)],
               label='La escalera de la discriminación', bw=110)
    rows = [('Origen y cultura', 'racismo, xenofobia', AC), ('Religión', 'intolerancia religiosa', C2), ('Discapacidad', 'capacitismo; barreras de accesibilidad', C3),
            ('Orientación e identidad', 'LGTBIfobia', C4), ('Pobreza', 'aporofobia: rechazo al pobre', C5), ('Aspecto', 'burlas por el físico', C6)]
    f2 = tabla(rows, x2=185, size=12.5, label='Formas de discriminación')
    return [('Cómo crece el odio', f1, 'Frenar los estereotipos a tiempo evita que acaben en discriminación o violencia.'),
            ('Nombres de la discriminación', f2, 'La palabra «aporofobia» la acuñó la filósofa valenciana Adela Cortina.')]


T = dict(
    n=8, id='diversidad', titulo='Diversidad, inclusión y no discriminación', bloque='Sociedad, justicia y democracia', saberes=['B4'],
    objetivo='Valorar la diversidad cultural, funcional, afectivo-sexual y de creencias como riqueza, distinguir estereotipo, prejuicio y discriminación, y proponer medidas de inclusión en el entorno cercano.',
    flash=[
        'Diversidad: diferencias de origen, cultura, creencias, capacidades, orientación…',
        'Estereotipo → prejuicio → discriminación.',
        'Inclusión: adaptar el entorno para que todos participen.',
        'Interculturalidad: convivir e intercambiar respetando los derechos humanos.',
        'Art. 14 de la Constitución: no discriminación.',
    ],
    cero=[
        'En tu clase hay personas con orígenes, gustos y capacidades muy distintas.',
        'Lo diferente no es peor.',
        'Incluir es que nadie se quede fuera.',
    ],
    fondo=[
        ('Una sociedad diversa', r'''<p>En la Región de Murcia conviven personas nacidas aquí y de más de cien países (Marruecos, Ecuador, Colombia, Reino Unido, Ucrania…). También hay diversidad de <b>creencias</b>, de <b>capacidades</b>, de <b>orientación sexual</b> e identidad, de formas de familia. La <b>interculturalidad</b> propone convivir, aprender unos de otros y compartir unos valores comunes: los derechos humanos.</p>'''),
        ('Del estereotipo a la discriminación', r'''<p>Un <b>estereotipo</b> es una idea simplificada sobre un grupo («todos los de tal país son…»). Si le añadimos un juicio negativo, se convierte en <b>prejuicio</b>. Cuando el prejuicio se traduce en un trato injusto (no alquilar un piso, excluir del grupo, insultar) hay <b>discriminación</b>. En su forma más grave, se convierte en <b>delito de odio</b>, castigado por el Código Penal.</p>'''),
        ('Inclusión', r'''<p>Incluir es adaptar el entorno para que todas las personas puedan participar: rampas y ascensores, textos de <b>lectura fácil</b>, subtítulos, lengua de signos, adaptar un juego en Educación Física. La <b>discapacidad</b> no está solo en la persona, sino también en las barreras que pone la sociedad. Frente a cualquier comentario discriminatorio, el silencio también cuenta: decir «eso no está bien» marca la diferencia.</p>
<div class="box trap"><b>Cuidado</b> Respetar la diversidad no significa aceptar prácticas que vulneran derechos humanos.</div>'''),
    ],
    reel='val3-t8-diversidad', sim=('prejuicio', '¿Estereotipo, prejuicio o discriminación?', 'Clasifica cada situación en el escalón que le corresponde.'),
    ejemplos=[
        dict(t='Clasificar', enun='«No te alquilo el piso porque eres extranjero.» ¿Estereotipo, prejuicio o discriminación?',
             sol='<p>¿Hay un trato injusto?</p><p class="sol-ok">Discriminación: el prejuicio se convierte en un acto que niega un derecho.</p>'),
        dict(t='Inclusión', enun='Propón dos adaptaciones para que una compañera en silla de ruedas participe en una excursión a Cartagena.',
             sol='<p>Transporte y recorrido.</p><p class="sol-ok">Autobús con rampa y elegir museos accesibles (por ejemplo, con ascensor), comprobando el recorrido antes.</p>'),
        dict(t='Aporofobia', enun='Explica qué es la aporofobia con un ejemplo.',
             sol='<p>Rechazo al pobre.</p><p class="sol-ok">Tratar con desprecio a una persona sin hogar; muchas veces el rechazo al extranjero es en realidad rechazo al extranjero pobre.</p>'),
    ],
    test=[
        dict(q='El paso de un prejuicio a un acto injusto se llama…', o=[
            ('discriminación', True, 'Trato desigual.'),
            ('estereotipo', False, 'Es solo una idea.'),
            ('inclusión', False, 'Es lo contrario.'),
            ('interculturalidad', False, 'No.')]),
        dict(q='La aporofobia es el rechazo…', o=[
            ('a las personas pobres', True, 'Término de Adela Cortina.'),
            ('a los extranjeros', False, 'Es xenofobia.'),
            ('a las arañas', False, 'No.'),
            ('a otras religiones', False, 'No.')]),
        dict(q='Una medida de inclusión es…', o=[
            ('ofrecer textos en lectura fácil', True, 'Facilita la comprensión.'),
            ('separar al alumnado diferente', False, 'Es exclusión.'),
            ('ignorar las diferencias', False, 'No basta.'),
            ('poner escaleras', False, 'Pueden ser una barrera.')]),
        dict(q='La interculturalidad propone…', o=[
            ('convivir e intercambiar respetando los derechos humanos', True, 'Diálogo entre culturas.'),
            ('que cada cultura viva aislada', False, 'No.'),
            ('que todos sean iguales', False, 'No.'),
            ('eliminar las culturas minoritarias', False, 'No.')]),
    ],
    trucos=['Idea → juicio → acto: estereotipo, prejuicio, discriminación.', 'Inclusión: cambiar el entorno, no a la persona.', 'El silencio también es una forma de tomar partido.'],
    errores=['Pensar que un chiste discriminatorio «no hace daño».', 'Confundir integración con inclusión.', 'Creer que la discapacidad depende solo de la persona.'],
    videos=[],
    mas=r'''<p>Haz un «mapa de barreras» de tu instituto: escaleras sin rampa, carteles poco legibles, espacios ruidosos. Propón tres mejoras al equipo directivo a través del delegado.</p>''',
)
