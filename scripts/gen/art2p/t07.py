from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Fuerte · suave', 'trueno · susurro', AC), ('Largo · corto', 'sirena · palmada', C3), ('Agudo · grave', 'pajarito · león', C4)], w=360, x2=164, size=16, label='Cualidades del sonido')
    f2 = tabla([('Sonido', 'lo que oímos', C6), ('Silencio', 'cuando no suena nada', C2), ('Ruido', 'sonido molesto', C4)], w=360, x2=106, size=16, label='Sonido y silencio')
    return [('Cualidades del sonido', f1, 'Escucha con atención los sonidos de tu alrededor.'),
            ('Sonido y silencio', f2, 'El silencio también es parte de la música.')]


T = dict(
    n=7, id='sonido', titulo='Sonidos y silencio', bloque='Música', saberes=['B5'],
    objetivo='Escuchar y distinguir sonidos fuertes y suaves, largos y cortos, agudos y graves, y valorar el silencio.',
    flash=[
        'Fuerte o suave.',
        'Largo o corto.',
        'Agudo o grave.',
        'El silencio también cuenta.',
        'Cuidamos los oídos.',
    ],
    cero=[
        'La sirena de un barco en el puerto de Cartagena es larga y grave.',
        'Un pajarito canta agudo.',
        'Un susurro es suave.',
    ],
    fondo=[
        ('Fuerte y suave', '<p>Un sonido puede ser <b>fuerte</b> (un tambor, un trueno) o <b>suave</b> (un susurro, la lluvia fina).</p>'),
        ('Largo y corto, agudo y grave', '<p>Puede ser <b>largo</b> (una sirena) o <b>corto</b> (una palmada). Y puede ser <b>agudo</b>, como un pajarito o un silbato, o <b>grave</b>, como un león o la bocina de un barco.</p>'),
        ('El silencio', '<p>El <b>silencio</b> es cuando no suena nada. En la música es muy importante. El <b>ruido</b> es un sonido molesto: cuidamos nuestros oídos y no gritamos.</p>\n<div class="box tip"><b>Juego</b> Cierra los ojos un minuto y apunta todos los sonidos que oigas.</div>'),
    ],
    reel='a2p-t7-sonido', sim=('sonidos', 'Escucha la diferencia', 'Pulsa los botones y compara: fuerte y suave, largo y corto, agudo y grave.'),
    ejemplos=[
        dict(t='Agudo o grave', enun='El maullido de un gatito, ¿agudo o grave?',
             sol='<p>Piensa en su voz.</p><p class="sol-ok">Agudo.</p>'),
        dict(t='Largo o corto', enun='Un golpe en la mesa, ¿largo o corto?',
             sol='<p>Dura poco.</p><p class="sol-ok">Corto.</p>'),
        dict(t='Fuerte o suave', enun='La campana de la iglesia, ¿fuerte o suave?',
             sol='<p>Se oye desde lejos.</p><p class="sol-ok">Fuerte.</p>'),
    ],
    test=[
        dict(q='Un trueno es…', o=[
            ('fuerte', True, 'Se oye mucho.'),
            ('suave', False, 'No.'),
            ('silencio', False, 'No.'),
            ('agudo siempre', False, 'No.')]),
        dict(q='Un silbato es…', o=[
            ('agudo', True, 'Fino.'),
            ('grave', False, 'No.'),
            ('silencioso', False, 'No.'),
            ('largo siempre', False, 'No.')]),
        dict(q='Cuando no suena nada hay…', o=[
            ('silencio', True, 'Nada suena.'),
            ('ruido', False, 'No.'),
            ('música', False, 'No.'),
            ('eco', False, 'No.')]),
        dict(q='Una palmada es un sonido…', o=[
            ('corto', True, 'Dura poco.'),
            ('largo', False, 'No.'),
            ('grave siempre', False, 'No.'),
            ('silencioso', False, 'No.')]),
    ],
    trucos=['Fuerte/suave, largo/corto, agudo/grave.', 'El silencio también es música.'],
    errores=['Confundir fuerte con agudo.', 'Gritar en vez de cantar.', 'Ponerse cascos muy altos.'],
    videos=[('vviXL9u_2V4', 'Cualidades del sonido explicadas paso a paso', 'Canal domisol - Música Fácil y Divertida')],
    mas='<p>Haz un «paseo de sonidos» con tu familia y clasificad lo que oís: fuerte o suave, agudo o grave.</p>',
)
