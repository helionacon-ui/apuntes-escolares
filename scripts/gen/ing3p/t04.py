from svgs import *
from ._fig import tabla


def figs():
    rows = [('head', 'cabeza', AC), ('eyes', 'ojos', C2), ('ears', 'orejas', C3), ('nose · mouth', 'nariz · boca', C4), ('arms · hands', 'brazos · manos', C5), ('legs · feet', 'piernas · pies', C6)]
    f1 = tabla(rows, x2=140, size=15, label='My body')
    rows2 = [('long / short hair', 'pelo largo / corto', AC), ('curly / straight', 'rizado / liso', C3), ('blue / brown eyes', 'ojos azules / marrones', C4), ('tall / short', 'alto / bajo', C6)]
    f2 = tabla(rows2, x2=160, size=15, label='Describe people')
    return [('Parts of the body', f1, 'Foot → feet: un plural irregular.'),
            ('What do they look like?', f2, 'She’s got long hair. He’s tall.')]


T = dict(
    n=4, id='body', titulo='My body and my face', bloque='Me and my world', saberes=['A3', 'A4', 'A5'],
    objetivo='Nombrar las partes del cuerpo y de la cara, y describir a personas y animales con have got y be.',
    flash=[
        'head, face, eyes, ears, nose, mouth.',
        'arms, hands, fingers, legs, feet.',
        'She’s got long hair. He’s got blue eyes.',
        'He’s tall. She’s short.',
        'Has she got…? — Yes, she has / No, she hasn’t.',
    ],
    cero=[
        'Una araña has got eight legs.',
        'Foot (pie) en plural es feet.',
        'Hair (pelo) no lleva -s.',
    ],
    fondo=[
        ('The body', r'''<p><i>head, hair, face, eyes, ears, nose, mouth, teeth, neck, shoulders, arms, hands, fingers, legs, knees, feet</i>. Algunos plurales son irregulares: <i>foot → feet, tooth → teeth</i>.</p>'''),
        ('Describing people', r'''<p>Con <b>have got</b> describimos rasgos: <i>She’s got long, curly hair and brown eyes.</i> Con <b>be</b>, cómo es: <i>He’s tall. She’s short. My granny is kind.</i></p>'''),
        ('Questions', r'''<p><i>Has he got a beard? — Yes, he has. / No, he hasn’t. Have you got glasses? — Yes, I have.</i></p>
<div class="box tip"><b>Juego</b> «Guess who?»: describe a un compañero y los demás adivinan quién es.</div>'''),
    ],
    reel='i3p-t4-body', sim=('body', 'Body quiz', 'Completa las frases sobre el cuerpo con have got o has got y el vocabulario.'),
    ejemplos=[
        dict(t='Describe', enun='Describe a friend: hair and eyes.',
             sol='<p>She’s got / He’s got.</p><p class="sol-ok">She’s got short straight hair and green eyes.</p>'),
        dict(t='Plural', enun='Plural of foot and tooth.',
             sol='<p>Irregulares.</p><p class="sol-ok">feet, teeth</p>'),
        dict(t='Question', enun='Ask if your teacher has got glasses.',
             sol='<p>Has + he/she + got?</p><p class="sol-ok">Has she got glasses?</p>'),
    ],
    test=[
        dict(q='We see with our…', o=[
            ('eyes', True, 'Ojos.'),
            ('ears', False, 'Oímos.'),
            ('nose', False, 'Olemos.'),
            ('feet', False, 'Andamos.')]),
        dict(q='My dog ___ got a long tail.', o=[
            ('has', True, 'It → has.'),
            ('have', False, 'No.'),
            ('is', False, 'No.'),
            ('are', False, 'No.')]),
        dict(q='The plural of «foot» is…', o=[
            ('feet', True, 'Irregular.'),
            ('foots', False, 'No existe.'),
            ('feets', False, 'No.'),
            ('foot', False, 'No.')]),
        dict(q='«Pelo rizado» is…', o=[
            ('curly hair', True, 'Adjetivo delante.'),
            ('hair curly', False, 'Orden.'),
            ('straight hair', False, 'Es liso.'),
            ('curly hairs', False, 'Sin -s.')]),
    ],
    trucos=['Canta «Head, shoulders, knees and toes» tocándote cada parte.', 'Hair, sin -s.'],
    errores=['Decir *foots.', 'Decir *She has got long hairs.', 'Confundir he/she.'],
    videos=[('ZanHgPprl-0', 'Head, shoulders, knees and toes (sing it)', 'Super Simple Songs - Kids Songs')],
    mas=r'''<p>Dibuja un monstruo y descríbelo: «It’s got three eyes and six legs».</p>''',
)
