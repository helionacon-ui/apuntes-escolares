from svgs import *
from ._fig import tabla, rejilla


def figs():
    rows = [('Auroros', 'salves y despertadores a coro, con campana', AC), ('Cuadrillas', 'parrandas, malagueñas y aguilandos', C2), ('Parranda', 'baile suelto ternario con coplas', C3),
            ('Cantes de las minas', 'taranta, cartagenera, minera', C4), ('Bando de la Huerta', 'desfile con traje huertano y grupos de coros y danzas', C5)]
    f1 = tabla(rows, x2=165, size=12, label='Tradiciones musicales de la Región')
    f2 = rejilla(['Familia', 'Papel'], [('Guitarra', ['cuerda pulsada', 'acordes y ritmo']), ('Laúd y bandurria', ['cuerda pulsada (púa)', 'melodía']), ('Violín', ['cuerda frotada', 'melodía en cuadrillas']),
                                       ('Platillos y castañuelas', ['percusión', 'ritmo y baile']), ('Pandereta y almirez', ['percusión', 'aguilandos de Navidad'])],
                 w0=150, cw=150, rh=26, size=12, label='Instrumentos del folclore murciano')
    return [('Tradiciones', f1, 'La música tradicional se transmite de forma oral, de generación en generación.'),
            ('Instrumentos', f2, 'Las rondallas y cuadrillas combinan cuerda pulsada y percusión.')]


T = dict(
    n=11, id='folclore', titulo='Música tradicional de la Región de Murcia', bloque='Música española', saberes=['A4'],
    objetivo='Conocer las principales manifestaciones de la música tradicional de la Región de Murcia, sus instrumentos, formas y contextos, y valorar su conservación como patrimonio.',
    flash=[
        'Música tradicional: transmisión oral, ligada a fiestas, trabajo y religión.',
        'Auroros: hermandades que cantan salves al amanecer.',
        'Cuadrillas: grupos de cuerda y percusión; Fiesta de las Cuadrillas de Barranda.',
        'Parranda y malagueña: formas típicas para el baile.',
        'Cantes de las minas: flamenco de La Unión y Cartagena.',
    ],
    cero=[
        'Antes de la radio, la música se aprendía escuchando a los mayores.',
        'Cada pueblo tenía sus canciones para fiestas, trabajos y celebraciones.',
        'En la Región todavía se conservan muchas.',
    ],
    fondo=[
        ('Auroros', r'''<p>Las <b>hermandades de auroros</b> cantan al amanecer <b>salves</b> y <b>despertadores</b> para llamar a la oración, recorriendo las calles con una campana que marca el ritmo. Cantan sin instrumentos melódicos: un solista lanza el verso y el coro responde. Hay hermandades en la huerta de Murcia y en otras comarcas, y algunas tienen varios siglos de historia.</p>'''),
        ('Cuadrillas y bailes', r'''<p>Las <b>cuadrillas</b> son grupos de músicos con guitarras, laúdes, bandurrias, violín, platillos y castañuelas que tocan en fiestas y en Navidad (<b>aguilandos</b>). Sus formas más típicas son la <b>parranda</b> y la <b>malagueña</b>, bailes sueltos en compás ternario con coplas de cuatro versos. La <b>Fiesta de las Cuadrillas</b> de Barranda (Caravaca de la Cruz) reúne cada año a grupos de toda la Región y de provincias vecinas.</p>'''),
        ('Patrimonio vivo', r'''<p>Los <b>grupos de coros y danzas</b> mantienen bailes y trajes huertanos, que lucen en el <b>Bando de la Huerta</b> de las Fiestas de Primavera de Murcia. En la sierra minera, los <b>cantes de las minas</b> cuentan la vida de los mineros. Conservar este patrimonio significa conocerlo, grabarlo, enseñarlo y, sobre todo, seguir tocándolo.</p>
<div class="box trap"><b>Cuidado</b> Tradicional no es lo mismo que antiguo y quieto: estas músicas cambian con cada generación que las interpreta.</div>'''),
    ],
    reel='mu1-t11-folclore', sim=('folclore', 'Explorador del folclore murciano', 'Elige una tradición musical de la Región: qué es, dónde se conserva, cómo suena y algún dato para saber más.'),
    ejemplos=[
        dict(t='Clasificar', enun='Clasifica: auroros, parranda, taranta, aguilando.',
             sol='<p>Auroros: canto religioso. Parranda: baile festivo. Taranta: cante flamenco de las minas. Aguilando: canción de Navidad de las cuadrillas.</p><p class="sol-ok">Cuatro contextos distintos.</p>'),
        dict(t='Forma', enun='¿Cómo se organiza el canto de los auroros?',
             sol='<p>Un solista canta un verso y el coro responde, con la campana marcando el pulso: forma responsorial.</p><p class="sol-ok">Solista y coro.</p>'),
        dict(t='Patrimonio', enun='Propón tres maneras de conservar la música tradicional de tu localidad.',
             sol='<p>Grabar a los músicos mayores, aprender sus canciones en clase o en una escuela de música y participar en encuentros de cuadrillas o grupos de coros y danzas.</p><p class="sol-ok">Conocer, registrar, transmitir.</p>'),
    ],
    test=[
        dict(q='Los auroros cantan principalmente…', o=[
            ('salves y despertadores', True, 'Al amanecer.'),
            ('rap', False, 'No.'),
            ('ópera', False, 'No.'),
            ('jazz', False, 'No.')]),
        dict(q='La Fiesta de las Cuadrillas se celebra en…', o=[
            ('Barranda (Caravaca de la Cruz)', True, 'Noroeste de la Región.'),
            ('La Unión', False, 'Cante de las Minas.'),
            ('San Javier', False, 'Festival de jazz.'),
            ('Cartagena', False, 'No.')]),
        dict(q='La parranda es un baile en compás…', o=[
            ('ternario', True, 'Tres tiempos.'),
            ('binario de 2/4', False, 'No.'),
            ('de 12 tiempos', False, 'No.'),
            ('libre', False, 'No.')]),
        dict(q='Un instrumento típico de las cuadrillas es…', o=[
            ('el laúd', True, 'Cuerda pulsada con púa.'),
            ('el sintetizador', False, 'No.'),
            ('la tuba', False, 'No.'),
            ('el arpa', False, 'No.')]),
    ],
    trucos=['Auroros = amanecer + campana.', 'Cuadrilla = cuerda + percusión.', 'Parranda en tres.'],
    errores=['Pensar que el folclore es solo para mayores.', 'Confundir auroros con cuadrillas.', 'Olvidar que la tradición es oral.'],
    videos=[('xdTySknuYvo', 'Rituales navideños en la Región de Murcia', 'Un Patrimonio de Cine')],
    mas=r'''<p>Pregunta en tu familia por canciones de Navidad o de fiestas que se cantaran en tu pueblo o barrio y grábalas con su permiso.</p>''',
)
