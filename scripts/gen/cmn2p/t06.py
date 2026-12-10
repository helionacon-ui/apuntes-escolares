from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Mucho', 'fruta, verdura, agua', C6), ('Bastante', 'pan, legumbres, pescado', C3), ('Poco', 'chucherías, bollos', C4)], w=360, x2=106, size=16, label='Comer bien')
    f2 = tabla([('Higiene', 'manos, dientes, ducha', AC), ('Descanso', 'dormir unas 10 horas', C2), ('Ejercicio', 'jugar y moverse', C6)], w=360, x2=116, size=16, label='Hábitos sanos')
    return [('Comer bien', f1, 'Desayuna bien antes de ir al cole.'),
            ('Hábitos sanos', f2, 'Un cuerpo cuidado está más alegre.')]


T = dict(
    n=6, id='salud', titulo='Comer bien y crecer sano', bloque='Cultura científica', saberes=['A3'],
    objetivo='Elegir alimentos variados y sanos, conocer los hábitos de higiene, descanso y ejercicio, y saber por qué nos ayudan a crecer.',
    flash=[
        'Come variado: fruta, verdura, legumbres, pescado.',
        'Bebe agua.',
        'Chucherías, muy de vez en cuando.',
        'Lávate las manos y los dientes.',
        'Duerme y juega cada día.',
    ],
    cero=[
        'La dieta mediterránea: aceite de oliva, verduras y fruta.',
        'En la huerta de Murcia hay frutas y verduras muy frescas.',
        'Un buen almuerzo: bocadillo y fruta.',
    ],
    fondo=[
        ('Alimentos variados', '<p>Para crecer necesitamos comer <b>de todo</b>: <b>fruta</b> y <b>verdura</b> cada día, <b>legumbres</b> (lentejas, garbanzos), <b>pescado</b>, <b>huevos</b>, <b>pan</b> y <b>leche</b>. La mejor bebida es el <b>agua</b>.</p>'),
        ('Lo que conviene poco', '<p>Las <b>chucherías</b>, los <b>bollos</b> y los <b>refrescos</b> tienen mucho azúcar. Se toman <b>muy de vez en cuando</b>.</p>'),
        ('Higiene, descanso y ejercicio', '<p>Nos <b>lavamos las manos</b> antes de comer y después de ir al baño, nos <b>cepillamos los dientes</b> después de comer, <b>dormimos</b> unas diez horas y <b>jugamos</b> y nos movemos cada día.</p>\n<div class="box tip"><b>Reto</b> Esta semana, come una fruta distinta cada día.</div>'),
    ],
    reel='c2p-t6-salud', sim=('sano', 'Hábitos sanos', 'Elige la opción más sana en cada caso.'),
    ejemplos=[
        dict(t='Almuerzo', enun='¿Qué almuerzo es mejor: bollo o bocadillo con fruta?',
             sol='<p>Piensa en lo sano.</p><p class="sol-ok">Bocadillo con fruta.</p>'),
        dict(t='Higiene', enun='¿Cuándo te lavas las manos?',
             sol='<p>Para quitar microbios.</p><p class="sol-ok">Antes de comer y después de ir al baño.</p>'),
        dict(t='Descanso', enun='¿Por qué es importante dormir bien?',
             sol='<p>El cuerpo descansa.</p><p class="sol-ok">Para crecer y estar con energía.</p>'),
    ],
    test=[
        dict(q='La mejor bebida es…', o=[
            ('el agua', True, 'Sana.'),
            ('el refresco', False, 'Mucho azúcar.'),
            ('el batido', False, 'Azúcar.'),
            ('el zumo de bote', False, 'Azúcar.')]),
        dict(q='Las chucherías se comen…', o=[
            ('muy de vez en cuando', True, 'Azúcar.'),
            ('cada día', False, 'No.'),
            ('en cada comida', False, 'No.'),
            ('en el desayuno', False, 'No.')]),
        dict(q='Después de comer…', o=[
            ('me lavo los dientes', True, 'Higiene.'),
            ('me acuesto', False, 'No.'),
            ('como más dulces', False, 'No.'),
            ('no hago nada', False, 'No.')]),
        dict(q='¿Qué es un hábito sano?', o=[
            ('jugar al aire libre', True, 'Ejercicio.'),
            ('estar todo el día sentado', False, 'No.'),
            ('no dormir', False, 'No.'),
            ('no beber agua', False, 'No.')]),
    ],
    trucos=['Fruta y verdura cada día.', 'Manos, dientes, descanso y juego.'],
    errores=['Saltarse el desayuno.', 'Beber refrescos en vez de agua.', 'Usar pantallas antes de dormir.'],
    videos=[('qd_aTqVLL98', 'Hábitos de alimentación saludables', 'La BiBlioTHeKa')],
    mas='<p>Haced en familia el menú sano de una semana y pegadlo en la nevera.</p>',
)
