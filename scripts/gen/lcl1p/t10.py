from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('ca · co · cu', 'casa, cola, cuna', AC), ('que · qui', 'queso, quiosco', C4), ('ga · go · gu', 'gato, goma, gusano', C3), ('gue · gui', 'guerra, guiso', C6)]
    f1 = tabla(rows, w=380, x2=130, size=16, label='Sonido K y sonido G')
    rows2 = [('rr', 'entre vocales: perro, carro', AC), ('r', 'al principio: ratón, rosa', C4), ('mp · mb', 'campo, hombre', C3), ('Mayúscula', 'al empezar y en nombres propios', C6)]
    f2 = tabla(rows2, w=400, x2=120, size=15, label='Más normas')
    return [('Letras con truco', f1, 'Con e, i cambiamos: que, qui, gue, gui.'),
            ('Recuerda', f2, 'Antes de p y b siempre va m.')]


T = dict(
    n=10, id='ortografia', titulo='Escribimos sin faltas', bloque='Reflexión sobre la lengua', saberes=['D5'],
    objetivo='Usar la mayúscula y el punto, escribir bien ca-co-cu y que-qui, ga-go-gu y gue-gui, r y rr, y m antes de p y b.',
    flash=[
        'Mayúscula al empezar y en nombres propios.',
        'ca, co, cu / que, qui.',
        'ga, go, gu / gue, gui.',
        'r al principio; rr entre vocales.',
        'm antes de p y b.',
    ],
    cero=[
        '«Queso» se escribe con qu.',
        '«Perro» lleva rr; «pero», una r.',
        '«Campo» lleva m antes de p.',
    ],
    fondo=[
        ('Mayúscula y punto', '<p>Escribimos con <b>mayúscula</b> la primera palabra de un escrito, la que va después de un punto y los <b>nombres propios</b>: Ana, Cartagena, Toby. Al acabar una frase ponemos <b>punto</b>.</p>'),
        ('Sonidos con truco', '<p>El sonido <b>K</b> se escribe <b>c</b> con a, o, u (casa, coche, cuna) y <b>qu</b> con e, i (queso, quince). El sonido <b>G</b> suave se escribe <b>g</b> con a, o, u (gato) y <b>gu</b> con e, i (guerra, guitarra). En que, qui, gue y gui la <b>u no suena</b>.</p>'),
        ('r, rr, mp y mb', '<p>El sonido fuerte de la r se escribe <b>rr</b> entre vocales (perro) y <b>r</b> al principio (rosa). Antes de <b>p</b> y <b>b</b> siempre escribimos <b>m</b>: ca<b>mp</b>o, ha<b>mb</b>re.</p>\n<div class="box tip"><b>Dictado</b> Pide a tu familia que te dicte cinco palabras con estas letras.</div>'),
    ],
    reel='l1p-t10-ortografia', sim=('orto', 'Completa la palabra', 'Elige las letras que faltan.'),
    ejemplos=[
        dict(t='qu', enun='Completa: ___ince (el número 15).',
             sol='<p>Con i: qui.</p><p class="sol-ok">quince</p>'),
        dict(t='rr', enun='Completa: to___e (de un castillo).',
             sol='<p>Sonido fuerte entre vocales.</p><p class="sol-ok">torre</p>'),
        dict(t='mb', enun='Completa: so___rero.',
             sol='<p>Antes de b, m.</p><p class="sol-ok">sombrero</p>'),
    ],
    test=[
        dict(q='¿Cuál está bien escrita?', o=[
            ('queso', True, 'qu con e.'),
            ('keso', False, 'No.'),
            ('cueso', False, 'No.'),
            ('qeso', False, 'No.')]),
        dict(q='¿Cuál está bien escrita?', o=[
            ('carro', True, 'rr entre vocales.'),
            ('caro de juguete', False, 'Caro es otra palabra.'),
            ('karro', False, 'No.'),
            ('carrro', False, 'No.')]),
        dict(q='Antes de p y b se escribe…', o=[
            ('m', True, 'Siempre.'),
            ('n', False, 'No.'),
            ('ñ', False, 'No.'),
            ('l', False, 'No.')]),
        dict(q='¿Qué palabra va con mayúscula?', o=[
            ('Murcia', True, 'Nombre propio.'),
            ('ciudad', False, 'Común.'),
            ('río', False, 'Común.'),
            ('casa', False, 'Común.')]),
    ],
    trucos=['Con e, i: que, qui, gue, gui.', 'm antes de p y b.'],
    errores=['Escribir «kasa» o «qeso».', 'Escribir «ratón» con rr.', 'Escribir «canpo».'],
    videos=[('RJrzzkDGQYo', 'Mayúsculas y minúsculas', 'Smile and Learn - Español')],
    mas='<p>Busca en los carteles de la calle palabras con qu, gu, rr y mb.</p>',
)
