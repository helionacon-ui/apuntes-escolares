from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Bando de la Huerta', 'Murcia, primavera', C6), ('Carthagineses y Romanos', 'Cartagena, septiembre', C4), ('Caballos del Vino', 'Caravaca, mayo', AC), ('Moros y Cristianos', 'muchos pueblos', C3)], w=460, x2=250, size=16, label='Fiestas de la Región')
    f2 = tabla([('Parranda', 'baile de la Región', AC), ('Jota', 'baile por parejas', C3), ('Corro', 'en círculo, de la mano', C4)], w=360, x2=106, size=16, label='Danzar')
    return [('Fiestas de la Región', f1, 'Hay música, danza y trajes tradicionales.'),
            ('Danzar', f2, 'Bailar es expresarse con el cuerpo.')]


T = dict(
    n=11, id='fiestas', titulo='Fiestas, música y danza de mi tierra', bloque='Patrimonio', saberes=['A2', 'B7'],
    objetivo='Conocer fiestas, bailes y música tradicional de la Región de Murcia y bailar danzas sencillas siguiendo la música.',
    flash=[
        'Bando de la Huerta.',
        'Carthagineses y Romanos.',
        'Caballos del Vino.',
        'Parrandas y jotas.',
        'Cuadrillas y aguilandos.',
    ],
    cero=[
        'En el Bando de la Huerta la gente se viste de huertanos.',
        'Carthagineses y Romanos recuerda la historia de Cartagena.',
        'En Caravaca corren los Caballos del Vino.',
    ],
    fondo=[
        ('Fiestas', '<p>En la Región celebramos muchas fiestas: el <b>Bando de la Huerta</b> en Murcia, <b>Carthagineses y Romanos</b> en Cartagena, los <b>Caballos del Vino</b> en Caravaca y <b>Moros y Cristianos</b> en muchos pueblos.</p>'),
        ('Música tradicional', '<p>Las <b>cuadrillas</b> tocan con guitarras, laúdes, bandurrias, violines y castañuelas. En Navidad cantan <b>aguilandos</b>.</p>'),
        ('Bailes', '<p>Bailamos <b>parrandas</b> y <b>jotas</b> por parejas, y <b>danzas de corro</b> en círculo. Al bailar seguimos el <b>pulso</b> de la música y nos movemos juntos.</p>\n<div class="box tip"><b>Pregunta</b> ¿Qué fiesta se celebra en tu pueblo o barrio? ¿Hay música y baile?</div>'),
    ],
    reel='a2p-t11-fiestas', sim=('fiestas', 'Fiestas de la Región', 'Responde sobre fiestas, música y bailes de la Región de Murcia.'),
    ejemplos=[
        dict(t='Fiesta', enun='¿En qué fiesta de Murcia se viste la gente de huertano?',
             sol='<p>En primavera.</p><p class="sol-ok">En el Bando de la Huerta.</p>'),
        dict(t='Música', enun='¿Qué cantan las cuadrillas en Navidad?',
             sol='<p>Canción tradicional.</p><p class="sol-ok">Aguilandos.</p>'),
        dict(t='Bailar', enun='¿Cómo se baila un corro?',
             sol='<p>Forma.</p><p class="sol-ok">En círculo, de la mano.</p>'),
    ],
    test=[
        dict(q='Carthagineses y Romanos se celebra en…', o=[
            ('Cartagena', True, 'En septiembre.'),
            ('Lorca', False, 'No.'),
            ('Caravaca', False, 'No.'),
            ('Madrid', False, 'No.')]),
        dict(q='La parranda es…', o=[
            ('un baile', True, 'Tradicional.'),
            ('un instrumento', False, 'No.'),
            ('una comida', False, 'No.'),
            ('un cuadro', False, 'No.')]),
        dict(q='Los Caballos del Vino corren en…', o=[
            ('Caravaca', True, 'En mayo.'),
            ('Cartagena', False, 'No.'),
            ('Águilas', False, 'No.'),
            ('Murcia', False, 'No.')]),
        dict(q='Las cuadrillas tocan…', o=[
            ('guitarras, laúdes y castañuelas', True, 'Música tradicional.'),
            ('solo tambores', False, 'No.'),
            ('ordenadores', False, 'No.'),
            ('pianos', False, 'No.')]),
    ],
    trucos=['Fiestas, música y bailes de mi tierra.', 'Bailar siguiendo el pulso.'],
    errores=['Pensar que todas las fiestas son iguales.', 'No respetar el turno al bailar en pareja.', 'Olvidar que la tradición se aprende de los mayores.'],
    videos=[('xdTySknuYvo', 'Rituales navideños en la Región de Murcia', 'Un Patrimonio de Cine')],
    mas='<p>Busca fotos de una fiesta de tu localidad y cuéntale a tu clase qué se celebra.</p>',
)
