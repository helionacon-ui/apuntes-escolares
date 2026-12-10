from svgs import *
from ._fig import tabla


def figs():
    rows = [('Cuerda', 'violín, guitarra, laúd, arpa', C4), ('Viento madera', 'flauta, clarinete, oboe', C6), ('Viento metal', 'trompeta, trombón, tuba', C3),
            ('Percusión', 'tambor, timbales, xilófono', C5), ('Teclado', 'piano, órgano', C2)]
    f1 = tabla(rows, x2=160, size=15, label='Familias de instrumentos')
    rows2 = [('Soprano', 'mujer o niño, aguda', C4), ('Contralto', 'mujer, grave', C3), ('Tenor', 'hombre, aguda', AC), ('Bajo', 'hombre, grave', C2)]
    f2 = tabla(rows2, x2=130, size=15, label='Tipos de voz')
    return [('Cómo suenan', f1, 'Se clasifican por lo que vibra: una cuerda, el aire de un tubo o una superficie que se golpea.'),
            ('La voz humana', f2, 'Antes de cambiar la voz en la pubertad, niños y niñas cantan como sopranos o contraltos.')]


T = dict(
    n=10, id='instrumentos', titulo='La voz y los instrumentos', bloque='Creación e interpretación', saberes=['B6'],
    objetivo='Cuidar la voz al cantar, clasificar instrumentos en familias (cuerda, viento y percusión) y reconocer instrumentos de la orquesta y de la tradición murciana.',
    flash=[
        'La voz es nuestro primer instrumento.',
        'Cuerda: violín, guitarra.',
        'Viento: flauta, trompeta.',
        'Percusión: tambor, pandereta, castañuelas.',
        'Orquesta: muchas familias juntas.',
    ],
    cero=[
        'Las cuadrillas murcianas tocan guitarra, laúd, violín y pandereta.',
        'La flauta dulce es un instrumento de viento.',
        'Las castañuelas son de percusión.',
    ],
    fondo=[
        ('La voz', r'''<p>Para cantar bien: <b>postura</b> recta, <b>respirar</b> tomando aire por la nariz, <b>articular</b> bien las palabras y no gritar. Beber agua y descansar la voz la cuidan. Las voces pueden ser <b>agudas</b> o <b>graves</b>.</p>'''),
        ('Familias de instrumentos', r'''<p>Los instrumentos se agrupan según lo que vibra: <b>cuerda</b> (violín, guitarra, laúd, arpa), <b>viento</b> (flauta, clarinete, trompeta, tuba) y <b>percusión</b> (tambor, platillos, xilófono, pandereta). El piano tiene cuerdas que golpean unos martillos.</p>'''),
        ('La orquesta', r'''<p>Una <b>orquesta</b> reúne muchas familias de instrumentos y la dirige un <b>director</b> o una <b>directora</b> con la batuta. Una <b>banda</b> tiene sobre todo viento y percusión; en la Región hay muchas bandas de música en los pueblos.</p>
<div class="box tip"><b>Fabrica</b> Unas maracas con una botella pequeña y arroz, o una guitarra con una caja y gomas.</div>'''),
    ],
    reel='a3p-t10-instrumentos', sim=('orquesta', 'Instrumentos de la orquesta', 'Elige un instrumento, lee a qué familia pertenece y escucha cómo suena más o menos.'),
    ejemplos=[
        dict(t='Familia', enun='¿A qué familia pertenecen el violín, la trompeta y el tambor?',
             sol='<p>Qué vibra.</p><p class="sol-ok">Cuerda, viento y percusión.</p>'),
        dict(t='Voz', enun='Escribe dos consejos para cuidar la voz.',
             sol='<p>Hábitos.</p><p class="sol-ok">No gritar y beber agua.</p>'),
        dict(t='Cuadrilla', enun='Nombra dos instrumentos de una cuadrilla murciana.',
             sol='<p>Cuerda y percusión.</p><p class="sol-ok">El laúd y la pandereta.</p>'),
    ],
    test=[
        dict(q='La guitarra es de la familia de…', o=[
            ('cuerda', True, 'Vibran sus cuerdas.'),
            ('viento', False, 'No.'),
            ('percusión', False, 'No.'),
            ('voz', False, 'No.')]),
        dict(q='La flauta es de…', o=[
            ('viento', True, 'Vibra el aire.'),
            ('cuerda', False, 'No.'),
            ('percusión', False, 'No.'),
            ('teclado', False, 'No.')]),
        dict(q='Quien dirige la orquesta usa…', o=[
            ('una batuta', True, 'Un palito fino.'),
            ('un tambor', False, 'No.'),
            ('una guitarra', False, 'No.'),
            ('un micrófono', False, 'No.')]),
        dict(q='Para cuidar la voz…', o=[
            ('no gritamos', True, 'Y bebemos agua.'),
            ('gritamos mucho', False, 'La daña.'),
            ('cantamos sin respirar', False, 'No.'),
            ('susurramos siempre', False, 'Tampoco es bueno.')]),
    ],
    trucos=['¿Qué vibra? Cuerda, aire o parche.', 'Voz: postura, respiración, sin gritar.'],
    errores=['Gritar en vez de cantar.', 'Pensar que el piano es de viento.', 'Confundir orquesta y banda.'],
    videos=[('Ieuxuvo3wF0', 'Los instrumentos de cuerda para niños (episodio 1)', 'Smile and Learn - Español')],
    mas=r'''<p>Busca con tu familia la banda de música de tu pueblo o barrio y ve a escuchar un concierto gratuito.</p>''',
)
