from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Alegría', 'saltar y sonreír', C3), ('Tristeza', 'despacio, cabeza baja', C2), ('Enfado', 'puños y pisotones', C4), ('Miedo', 'encogerse', AC)], w=360, x2=106, size=16, label='Expresar emociones')
    f2 = tabla([('Elefante', 'pasos pesados', AC), ('Conejo', 'saltitos', C3), ('Cangrejo', 'de lado', C4), ('Pájaro', 'brazos como alas', C6)], w=360, x2=106, size=16, label='Imitar')
    return [('Expresar emociones', f1, 'El cuerpo habla sin palabras.'),
            ('Imitar', f2, 'Imitar es un juego de expresión.')]


T = dict(
    n=9, id='expresion', titulo='Expreso con mi cuerpo', bloque='Expresión', saberes=['E2', 'D1'],
    objetivo='Expresar emociones, personajes y animales con el cuerpo y la cara, sin hablar, y adivinar lo que expresan los demás.',
    flash=[
        'El cuerpo habla sin palabras.',
        'Cara y gestos.',
        'Alegría, tristeza, enfado, miedo.',
        'Imitar animales.',
        'Mímica: adivina sin hablar.',
    ],
    cero=[
        'Con un abrazo decimos «te quiero» sin hablar.',
        'Los mimos actúan sin palabras.',
        'Imitar animales es un juego muy antiguo.',
    ],
    fondo=[
        ('El cuerpo habla', '<p>Sin decir nada, con la <b>cara</b> y el <b>cuerpo</b> podemos expresar cómo nos sentimos: <b>alegría</b>, <b>tristeza</b>, <b>enfado</b>, <b>miedo</b>, <b>sorpresa</b>.</p>'),
        ('Imitar', '<p>Podemos imitar <b>animales</b> (un elefante, un conejo, un cangrejo) y <b>personajes</b> (un robot, un pirata, una bailarina) moviendo el cuerpo de forma distinta.</p>'),
        ('Mímica', '<p>En la <b>mímica</b> contamos algo sin hablar y los demás adivinan. Es importante mirar a los demás y respetar cuando actúan.</p>\n<div class="box tip"><b>Juego</b> Juega a las películas sin hablar con tu familia.</div>'),
    ],
    reel='e2p-t9-expresion', sim=('mimica', 'Expresa sin hablar', 'Elige una emoción o un animal y mira cómo representarlo.'),
    ejemplos=[
        dict(t='Emoción', enun='¿Cómo expresas alegría con el cuerpo?',
             sol='<p>Movimiento alegre.</p><p class="sol-ok">Saltando y sonriendo.</p>'),
        dict(t='Animal', enun='¿Cómo imitas a un elefante?',
             sol='<p>Grande y pesado.</p><p class="sol-ok">Pasos lentos y pesados y el brazo como trompa.</p>'),
        dict(t='Respeto', enun='¿Qué hacemos cuando actúa un compañero?',
             sol='<p>Público.</p><p class="sol-ok">Mirar, no reírnos de él y aplaudir.</p>'),
    ],
    test=[
        dict(q='La mímica es…', o=[
            ('expresar sin hablar', True, 'Con gestos.'),
            ('cantar', False, 'No.'),
            ('correr', False, 'No.'),
            ('leer', False, 'No.')]),
        dict(q='Para expresar tristeza…', o=[
            ('ando despacio y con la cabeza baja', True, 'Triste.'),
            ('salto', False, 'Alegría.'),
            ('doy pisotones', False, 'Enfado.'),
            ('me río', False, 'No.')]),
        dict(q='Un conejo se imita…', o=[
            ('con saltitos', True, 'Pies juntos.'),
            ('reptando', False, 'No.'),
            ('de lado', False, 'Es el cangrejo.'),
            ('volando', False, 'No.')]),
        dict(q='Cuando otro actúa…', o=[
            ('le miro con respeto', True, 'Público.'),
            ('me río de él', False, 'No.'),
            ('hablo', False, 'No.'),
            ('me voy', False, 'No.')]),
    ],
    trucos=['El cuerpo habla.', 'Respeto cuando otros actúan.'],
    errores=['Reírse de los compañeros.', 'Hablar en la mímica.', 'Hacer gestos tan pequeños que no se ven.'],
    videos=[],
    mas='<p>Haced en casa tarjetas con emociones y animales y jugad a representarlas.</p>',
)
