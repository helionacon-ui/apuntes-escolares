from svgs import *
from ._fig import tabla


def figs():
    rows = [('Antes', 'comer algo ligero 1-2 horas antes', C3), ('Durante', 'beber agua a pequeños sorbos', C2), ('Después', 'agua y fruta o bocadillo', C6), ('Por la noche', 'dormir 9-12 horas', AC)]
    f1 = tabla(rows, x2=140, size=15, label='Comer, beber y descansar')
    rows2 = [('Sí', 'agua, fruta, frutos secos, bocadillo', C6), ('A veces', 'zumos, bollería casera', C3), ('No', 'bebidas energéticas', C4)]
    f2 = tabla(rows2, x2=110, size=15, label='Para hacer deporte')
    return [('Energía para moverse', f1, 'Dormir bien también es entrenar: el cuerpo se recupera mientras duermes.'),
            ('¿Qué tomo?', f2, 'Las bebidas energéticas tienen mucha cafeína: no son para niños.')]


T = dict(
    n=5, id='alimentacion', titulo='Alimentación, hidratación y descanso', bloque='Vida activa y saludable', saberes=['A1'],
    objetivo='Relacionar alimentación, agua y descanso con la energía para moverse, elegir almuerzos saludables y desmontar falsas creencias sobre la comida y el deporte.',
    flash=[
        'Comida variada: energía para jugar.',
        'Agua antes, durante y después.',
        'Almuerzo: fruta, bocadillo casero.',
        'Dormir unas 10 horas.',
        'Bebidas azucaradas: casi nunca.',
    ],
    cero=[
        'Un plátano es un buen almuerzo antes del recreo.',
        'En verano en Murcia hace mucho calor: bebe agua a menudo.',
        'Si duermes poco, al día siguiente te cansas antes.',
    ],
    fondo=[
        ('Energía para moverse', '<p>Los alimentos son la <b>gasolina</b> del cuerpo. El pan, el arroz y la pasta dan energía; la fruta y la verdura, vitaminas; las legumbres, el pescado o el huevo ayudan a crecer. Lo mejor es comer <b>variado</b>.</p>'),
        ('El agua', '<p>Al movernos sudamos y perdemos agua. Hay que <b>beber agua</b> antes, durante y después de jugar, sobre todo con calor. El agua es la mejor bebida; los refrescos tienen mucho azúcar.</p>'),
        ('El descanso', '<p>Dormir es cuando el cuerpo se recupera y crece. A tu edad se recomiendan unas <b>10 horas</b>. Evita las pantallas antes de dormir.</p>\n<div class="box tip"><b>Almuerzo ideal</b> Fruta, un bocadillo casero y agua.</div>'),
    ],
    reel='e3p-t5-alimentacion', sim=('mitos', '¿Mito o realidad?', 'Lee cada frase sobre comida, bebida y deporte y decide si es un mito o una realidad.'),
    ejemplos=[
        dict(t='Almuerzo', enun='Elige el almuerzo más sano: bollería, fruta, patatas fritas.',
             sol='<p>Natural y sin azúcar añadido.</p><p class="sol-ok">La fruta.</p>'),
        dict(t='Agua', enun='¿Cuándo hay que beber agua en un partido?',
             sol='<p>No solo al final.</p><p class="sol-ok">Antes, en los descansos y al acabar.</p>'),
        dict(t='Descanso', enun='Te acuestas a las 23:00 y te levantas a las 7:30. ¿Duermes lo suficiente?',
             sol='<p>Cuenta las horas.</p><p class="sol-ok">No: 8 horas y media, y conviene dormir unas 10.</p>'),
    ],
    test=[
        dict(q='La mejor bebida para hacer deporte es…', o=[
            ('el agua', True, 'Hidrata sin azúcar.'),
            ('un refresco', False, 'Mucho azúcar.'),
            ('un batido de chocolate', False, 'No.'),
            ('nada', False, 'Hay que beber.')]),
        dict(q='Un buen almuerzo es…', o=[
            ('fruta y bocadillo casero', True, 'Energía sana.'),
            ('bollería', False, 'Mucho azúcar y grasa.'),
            ('golosinas', False, 'No.'),
            ('nada', False, 'Necesitas energía.')]),
        dict(q='A tu edad conviene dormir unas…', o=[
            ('10 horas', True, 'Para recuperarte y crecer.'),
            ('5 horas', False, 'Muy poco.'),
            ('7 horas', False, 'Poco.'),
            ('15 horas', False, 'Demasiado.')]),
        dict(q='Con mucho calor hay que…', o=[
            ('beber agua a menudo y buscar la sombra', True, 'Evita golpes de calor.'),
            ('correr a mediodía al sol', False, 'Peligroso.'),
            ('no beber', False, 'Peligroso.'),
            ('abrigarse', False, 'No.')]),
    ],
    trucos=['Agua antes, durante y después.', 'Fruta en la mochila.'],
    errores=['Hacer ejercicio sin desayunar.', 'Beber refrescos en vez de agua.', 'Acostarse tarde con el móvil.'],
    videos=[('hz7Nhi3klfo', 'Plato saludable de la Universidad de Harvard en Educación Física', 'Mi Educación Física')],
    mas='<p>Prepara con tu familia un menú de almuerzos saludables para toda la semana.</p>',
)
