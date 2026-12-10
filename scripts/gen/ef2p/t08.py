from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Lento', 'pasos largos', C2), ('Rápido', 'pasos cortos', C4), ('Fuerte', 'pisotones', AC), ('Suave', 'de puntillas', C3)], w=360, x2=100, size=16, label='Moverse con música')
    f2 = tabla([('Solo', 'a mi manera', AC), ('En pareja', 'de la mano', C3), ('En corro', 'todos en círculo', C6)], w=360, x2=116, size=16, label='Bailar')
    return [('Moverse con música', f1, 'La música nos dice cómo movernos.'),
            ('Bailar', f2, 'Bailar es divertido y nos une.')]


T = dict(
    n=8, id='ritmo', titulo='Ritmo y baile', bloque='Expresión', saberes=['E2', 'E1'],
    objetivo='Seguir el ritmo de la música con el cuerpo, moverse lento o rápido, fuerte o suave, y bailar solos, en pareja y en corro.',
    flash=[
        'La música tiene ritmo.',
        'Lento o rápido.',
        'Fuerte o suave.',
        'Bailar solo, en pareja o en corro.',
        'Bailes de la Región.',
    ],
    cero=[
        'En las fiestas del pueblo se baila en la plaza.',
        'Los corros se bailan de la mano.',
        'Las parrandas son bailes de la Región.',
    ],
    fondo=[
        ('Seguir el ritmo', '<p>La música tiene un <b>ritmo</b> que podemos seguir con <b>palmas</b> y <b>pasos</b>. Si la música va <b>lenta</b>, nos movemos despacio; si va <b>rápida</b>, deprisa.</p>'),
        ('Fuerte y suave', '<p>Si suena <b>fuerte</b>, damos pisotones; si suena <b>suave</b>, andamos de puntillas. Así el cuerpo “escucha” la música.</p>'),
        ('Bailar', '<p>Bailamos <b>solos</b>, en <b>pareja</b> o en <b>corro</b>. En la Región se bailan <b>parrandas</b> y <b>jotas</b> en las fiestas.</p>\n<div class="box tip"><b>Juego</b> «Las estatuas musicales»: cuando para la música, ¡quietos!</div>'),
    ],
    reel='e2p-t8-ritmo', sim=('ritmo', 'Sigue el ritmo', 'Elige la velocidad, pulsa iniciar y da un paso en cada círculo.'),
    ejemplos=[
        dict(t='Lento', enun='La música va muy lenta. ¿Cómo te mueves?',
             sol='<p>Igual que la música.</p><p class="sol-ok">Despacio, con pasos largos.</p>'),
        dict(t='Suave', enun='Suena muy suave. ¿Cómo andas?',
             sol='<p>Sin ruido.</p><p class="sol-ok">De puntillas.</p>'),
        dict(t='Corro', enun='¿Cómo se baila en corro?',
             sol='<p>Forma.</p><p class="sol-ok">En círculo, de la mano.</p>'),
    ],
    test=[
        dict(q='Si la música va rápida…', o=[
            ('me muevo deprisa', True, 'Sigo el ritmo.'),
            ('me quedo quieto', False, 'No.'),
            ('me tumbo', False, 'No.'),
            ('ando muy lento', False, 'No.')]),
        dict(q='Si suena suave…', o=[
            ('ando de puntillas', True, 'Sin ruido.'),
            ('doy pisotones', False, 'No.'),
            ('grito', False, 'No.'),
            ('corro', False, 'No.')]),
        dict(q='En las estatuas musicales, si para la música…', o=[
            ('me quedo quieto', True, 'Estatua.'),
            ('sigo bailando', False, 'No.'),
            ('me voy', False, 'No.'),
            ('salto', False, 'No.')]),
        dict(q='La parranda es…', o=[
            ('un baile de la Región', True, 'Tradición.'),
            ('un deporte', False, 'No.'),
            ('un juguete', False, 'No.'),
            ('una comida', False, 'No.')]),
    ],
    trucos=['El cuerpo escucha la música.', 'Lento, rápido, fuerte, suave.'],
    errores=['Moverse sin escuchar la música.', 'Empujar al bailar en corro.', 'Reírse de cómo baila otro.'],
    videos=[],
    mas='<p>Poned música en casa y jugad a las estatuas musicales.</p>',
)
