from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Nota', 'un mensaje corto', AC), ('Lista', 'cosas una debajo de otra', C3), ('Invitación', 'qué, cuándo, dónde', C4), ('Felicitación', 'para un día especial', C6)]
    f1 = tabla(rows, w=360, x2=120, size=16, label='Textos de cada día')
    f2 = flujo([('Pienso', ['qué quiero decir'], AC), ('Escribo', ['letra clara'], C3), ('Repaso', ['¿falta algo?'], C6)], label='Para escribir bien', bw=120, gap=28, h=64, size=14)
    return [('Escribimos para algo', f1, 'Cada texto sirve para una cosa.'),
            ('Tres pasos', f2, 'Repasa mayúsculas, puntos y letras.')]


T = dict(
    n=5, id='escribir', titulo='Escribimos frases y textos cortos', bloque='Comunicación', saberes=['B4', 'B5', 'D3'],
    objetivo='Escribir frases claras con mayúscula y punto, y textos cortos de la vida diaria (notas, listas, invitaciones, felicitaciones y cartas sencillas), pensando, escribiendo y repasando.',
    flash=[
        'Pienso, escribo y repaso.',
        'Mayúscula al empezar, punto al acabar.',
        'Una nota: mensaje corto.',
        'Una invitación: qué, cuándo y dónde.',
        'Letra clara y limpia.',
    ],
    cero=[
        'La lista de la compra.',
        'Una nota para tu madre: «Estoy en casa de Ana».',
        'La invitación a tu cumpleaños.',
    ],
    fondo=[
        ('Frases', '<p>Una <b>frase</b> dice algo completo: «El perro corre en el parque». Empieza con <b>mayúscula</b> y acaba con <b>punto</b>. Responde a <b>¿quién?</b> y <b>¿qué hace?</b></p>'),
        ('Textos de cada día', '<p>Escribimos <b>notas</b> (mensajes cortos), <b>listas</b> (la compra, los deberes), <b>invitaciones</b> (qué celebramos, cuándo y dónde), <b>felicitaciones</b> y <b>cartas</b> (saludo, mensaje y despedida con tu nombre).</p>'),
        ('Escribir bien', '<p>Antes de escribir, <b>pienso</b> qué quiero decir. Después <b>escribo</b> con letra clara, dejando espacio entre palabras. Al final <b>repaso</b>: ¿hay mayúsculas?, ¿hay puntos?, ¿falta alguna letra?</p>\n<div class="box tip"><b>Reto</b> Escribe una nota amable a alguien de tu familia y déjala en la nevera.</div>'),
    ],
    reel='l2p-t5-escribir', sim=('frase', 'Construye una frase', 'Elige quién, qué hace y dónde. Mira cómo queda la frase con mayúscula y punto.'),
    ejemplos=[
        dict(t='Frase', enun='Ordena y escribe bien: «juega / Luis / en el patio».',
             sol='<p>¿Quién? Luis. ¿Qué hace? Juega.</p><p class="sol-ok">Luis juega en el patio.</p>'),
        dict(t='Invitación', enun='¿Qué tres cosas no pueden faltar en una invitación?',
             sol='<p>Piensa en lo que necesitan saber los invitados.</p><p class="sol-ok">Qué celebramos, cuándo y dónde.</p>'),
        dict(t='Repasar', enun='Corrige: «mi gata se llama nube»',
             sol='<p>Mayúsculas al empezar y en los nombres; punto al final.</p><p class="sol-ok">Mi gata se llama Nube.</p>'),
    ],
    test=[
        dict(q='Una frase empieza con…', o=[
            ('mayúscula', True, 'Siempre.'),
            ('punto', False, 'El punto va al final.'),
            ('minúscula', False, 'No.'),
            ('número', False, 'No.')]),
        dict(q='Para la compra escribimos…', o=[
            ('una lista', True, 'Una cosa debajo de otra.'),
            ('un poema', False, 'No.'),
            ('un cuento', False, 'No.'),
            ('una adivinanza', False, 'No.')]),
        dict(q='En una carta, al final ponemos…', o=[
            ('la despedida y nuestro nombre', True, 'Así saben quién escribe.'),
            ('el título', False, 'No.'),
            ('nada', False, 'No.'),
            ('una pregunta', False, 'No.')]),
        dict(q='Después de escribir…', o=[
            ('repaso', True, 'Busco errores.'),
            ('rompo el papel', False, 'No.'),
            ('no miro', False, 'No.'),
            ('borro todo', False, 'No.')]),
    ],
    trucos=['Mayúscula al principio, punto al final.', 'Pienso, escribo, repaso.'],
    errores=['Juntar todas las palabras sin espacios.', 'Olvidar el punto final.', 'No decir cuándo y dónde en una invitación.'],
    videos=[('YaNKlC8z3Kc', 'Sujeto y predicado (Superlexia)', 'Smile and Learn - Español')],
    mas='<p>Escribe con tu familia la lista de la compra de esta semana.</p>',
)
