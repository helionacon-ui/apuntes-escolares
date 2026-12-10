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
    objetivo='Relacionar la alimentación equilibrada, el agua y el sueño con la actividad física, y distinguir mitos y realidades sobre comida y deporte.',
    flash=[
        'Dieta mediterránea: fruta, verdura, legumbres, pan, aceite de oliva, pescado.',
        'Agua antes, durante y después del ejercicio.',
        'Desayunar bien da energía para la mañana.',
        'A tu edad se recomienda dormir entre 9 y 12 horas.',
        'Bebidas energéticas: no son para niños.',
    ],
    cero=[
        'Un coche sin gasolina no anda: tu cuerpo necesita comida para moverse.',
        'Si tienes sed, ya te falta agua: bebe antes.',
        'Después de una noche corta, en EF te cansas antes.',
    ],
    fondo=[
        ('Comer bien', r'''<p>La <b>dieta mediterránea</b> es un modelo saludable: muchas frutas, verduras y legumbres, cereales (mejor integrales), aceite de oliva, pescado, y poca comida ultraprocesada. La huerta de Murcia produce muchos de estos alimentos.</p>
<p>Antes de hacer deporte, come algo ligero una o dos horas antes. Después, repón con fruta, un bocadillo o un yogur.</p>'''),
        ('Beber agua', r'''<p>Al sudar perdemos agua. Hay que beber <b>antes, durante y después</b> del ejercicio, a pequeños sorbos. Para la actividad del colegio, el <b>agua</b> es la mejor bebida. Las <b>bebidas energéticas</b> no se recomiendan a niños ni adolescentes por su cafeína y su azúcar.</p>'''),
        ('Descansar', r'''<p>Durante el <b>sueño</b> el cuerpo crece, repara los músculos y la mente ordena lo aprendido. A tu edad se recomiendan entre <b>9 y 12 horas</b>. Apaga las pantallas un rato antes de dormir.</p>
<div class="box tip"><b>Idea</b> Lleva siempre tu botella de agua y rellénala en las fuentes del colegio.</div>'''),
    ],
    reel='e5p-t5-alimentacion', sim=('mitos', '¿Mito o realidad?', 'Lee cada frase sobre comida, bebida y deporte y decide si es un mito o una realidad.'),
    ejemplos=[
        dict(t='Almuerzo', enun='Tienes partido a las 12. ¿Qué almuerzas en el recreo de las 10:30?',
             sol='<p>Algo ligero que dé energía.</p><p class="sol-ok">Una fruta o un bocadillo pequeño y agua.</p>'),
        dict(t='Sueño', enun='Te acuestas a las 23:30 y te levantas a las 7:30. ¿Duermes lo recomendado?',
             sol='<p>De 23:30 a 7:30 son 8 horas.</p><p class="sol-ok">No: deberías dormir al menos 9 horas; acuéstate antes.</p>'),
        dict(t='Bebida', enun='Un amigo te ofrece una bebida energética antes de EF. ¿Qué le dices?',
             sol='<p>Tiene mucha cafeína y azúcar.</p><p class="sol-ok">Que no: para la clase basta con agua.</p>'),
    ],
    test=[
        dict(q='La mejor bebida para la clase de EF es…', o=[
            ('el agua', True, 'Sencilla y suficiente.'),
            ('un refresco', False, 'Mucho azúcar.'),
            ('una bebida energética', False, 'No es para niños.'),
            ('nada', False, 'Hay que beber.')]),
        dict(q='¿Cuándo hay que beber agua?', o=[
            ('antes, durante y después', True, 'A pequeños sorbos.'),
            ('solo al final', False, 'No.'),
            ('nunca', False, 'No.'),
            ('solo si hace frío', False, 'No.')]),
        dict(q='¿Cuántas horas se recomienda dormir a tu edad?', o=[
            ('entre 9 y 12', True, 'El cuerpo se recupera.'),
            ('5', False, 'Muy poco.'),
            ('15', False, 'Demasiado.'),
            ('da igual', False, 'No da igual.')]),
        dict(q='La dieta mediterránea incluye mucho…', o=[
            ('fruta, verdura y legumbres', True, 'Y aceite de oliva.'),
            ('bollería', False, 'Poca.'),
            ('refrescos', False, 'No.'),
            ('comida rápida', False, 'No.')]),
    ],
    trucos=['Botella siempre a mano.', 'Antes de dormir: pantallas apagadas.'],
    errores=['Esperar a tener mucha sed para beber.', 'Hacer deporte justo después de una comida copiosa.', 'Pensar que hace falta comer «suplementos».'],
    videos=[('hz7Nhi3klfo', 'Plato saludable de la Universidad de Harvard en Educación Física', 'Mi Educación Física')],
    mas=r'''<p>Prepara con tu familia un almuerzo saludable para un día de excursión. En Conocimiento del Medio estudiaste el plato saludable: ¡relaciónalo!</p>''',
)
