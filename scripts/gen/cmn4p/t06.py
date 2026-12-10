from svgs import *
from ._fig import tabla


def figs():
    rows = [('½ plato', 'verduras, hortalizas y fruta', C6), ('¼ plato', 'cereales integrales: pan, arroz, pasta', C2), ('¼ plato', 'proteínas: legumbres, pescado, huevos', C5), ('Bebida', 'agua', AC)]
    f1 = tabla(rows, x2=100, size=15, label='El plato saludable')
    rows2 = [('Alimentación', 'variada, 5 comidas', AC), ('Higiene', 'manos, dientes, ducha', C2), ('Descanso', 'unas 10 horas de sueño', C3), ('Ejercicio', 'una hora al día', C4), ('Pantallas', 'poco tiempo', C6)]
    f2 = tabla(rows2, x2=120, size=15, label='Hábitos saludables')
    return [('Comer bien', f1, 'La dieta mediterránea es una de las más sanas del mundo.'),
            ('Vivir sano', f2, 'Los dulces y la bollería, solo de vez en cuando.')]


T = dict(
    n=6, id='salud', titulo='Alimentación y hábitos saludables', bloque='Cultura científica', saberes=['A3'],
    objetivo='Clasificar los alimentos según lo que aportan, componer un plato saludable, conocer la dieta mediterránea y adquirir hábitos de higiene, descanso y ejercicio.',
    flash=[
        'Mitad del plato: verduras y fruta.',
        'Un cuarto: cereales. Un cuarto: proteínas.',
        'Agua para beber.',
        'Dormir unas 10 horas y moverse cada día.',
        'Lavarse las manos y los dientes.',
    ],
    cero=[
        'La huerta de Murcia nos da tomates, pimientos, lechugas y limones.',
        'El aceite de oliva es la grasa de la dieta mediterránea.',
        'Un desayuno completo: fruta, lácteo y cereal.',
    ],
    fondo=[
        ('Los alimentos', r'''<p>Los alimentos nos dan <b>energía</b> (pan, arroz, pasta, aceite), <b>materiales para crecer</b> (legumbres, pescado, huevos, carne, leche) y <b>vitaminas y minerales</b> (frutas y verduras). Ninguno lo tiene todo: por eso hay que comer <b>variado</b>.</p>'''),
        ('La dieta mediterránea', r'''<p>Se basa en frutas, verduras, legumbres, cereales, pescado y aceite de oliva, con poca carne roja y pocos dulces. En la Región tenemos muchos de estos productos cerca de casa.</p>'''),
        ('Hábitos', r'''<p>Además de comer bien: <b>lavarse las manos</b> antes de comer, <b>cepillarse los dientes</b> después de las comidas, <b>dormir</b> lo suficiente, hacer <b>ejercicio</b> cada día y no pasar mucho tiempo ante las pantallas.</p>
<div class="box tip"><b>Idea</b> Prepara con tu familia el menú de un día siguiendo el plato saludable.</div>'''),
    ],
    reel='c4p-t6-salud', sim=('plato', 'Llena tu plato', 'Reparte el plato entre los grupos de alimentos y comprueba si es saludable.'),
    ejemplos=[
        dict(t='Grupo', enun='¿Qué nos aportan las lentejas?',
             sol='<p>Legumbre.</p><p class="sol-ok">Proteínas para crecer, además de energía y hierro.</p>'),
        dict(t='Mejorar', enun='Un niño desayuna solo bollería. ¿Qué le cambiarías?',
             sol='<p>Plato equilibrado.</p><p class="sol-ok">Pan con tomate y aceite, un vaso de leche y una pieza de fruta.</p>'),
        dict(t='Hábito', enun='¿Por qué hay que lavarse las manos antes de comer?',
             sol='<p>Microbios.</p><p class="sol-ok">Para quitar los microbios que pueden hacernos enfermar.</p>'),
    ],
    test=[
        dict(q='La mitad del plato saludable debe ser…', o=[
            ('verduras y fruta', True, 'Vitaminas y fibra.'),
            ('dulces', False, 'Solo de vez en cuando.'),
            ('carne', False, 'Un cuarto, como mucho, de proteínas.'),
            ('patatas fritas', False, 'No.')]),
        dict(q='La mejor bebida en las comidas es…', o=[
            ('el agua', True, 'Sin azúcar.'),
            ('un refresco', False, 'Tiene mucho azúcar.'),
            ('un batido', False, 'No a diario.'),
            ('un zumo envasado', False, 'Tiene azúcar.')]),
        dict(q='¿Qué grasa usa la dieta mediterránea?', o=[
            ('aceite de oliva', True, 'Saludable.'),
            ('mantequilla', False, 'No es la principal.'),
            ('manteca', False, 'No.'),
            ('margarina', False, 'No.')]),
        dict(q='A tu edad conviene dormir unas…', o=[
            ('10 horas', True, 'Entre 9 y 11.'),
            ('4 horas', False, 'Muy poco.'),
            ('6 horas', False, 'Poco.'),
            ('15 horas', False, 'Demasiado.')]),
    ],
    trucos=['Medio plato verde.', 'Agua siempre; refrescos, casi nunca.'],
    errores=['Saltarse el desayuno.', 'Comer muchos ultraprocesados.', 'Pensar que la fruta en zumo envasado es igual que la fruta.'],
    videos=[('qd_aTqVLL98', 'Hábitos de alimentación saludables', 'La BiBlioTHeKa')],
    mas=r'''<p>Ve al mercado con tu familia y apunta qué frutas y verduras son de temporada.</p>''',
)
