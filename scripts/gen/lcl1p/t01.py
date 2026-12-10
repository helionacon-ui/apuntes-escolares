from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Emisor', ['quien habla'], AC), ('Mensaje', ['lo que dice'], C3), ('Receptor', ['quien escucha'], C6)], label='Comunicarnos', bw=120, gap=30, h=64, size=15)
    rows = [('Hola', 'al llegar', AC), ('Por favor', 'al pedir', C3), ('Gracias', 'al recibir', C4), ('Adiós', 'al irte', C6)]
    f2 = tabla(rows, w=320, x2=110, size=16, label='Palabras amables')
    return [('Quién habla y quién escucha', f1, 'Nos comunicamos con palabras, con gestos y con dibujos.'),
            ('Palabras mágicas', f2, 'Con ellas todo el mundo se siente mejor.')]


T = dict(
    n=1, id='comunicacion', titulo='Hablamos y escuchamos', bloque='Comunicación', saberes=['A1', 'B1', 'B2'],
    objetivo='Saber que nos comunicamos hablando, escuchando, leyendo, escribiendo y con gestos; escuchar con atención, esperar el turno y respetar todas las lenguas.',
    flash=[
        'Hablamos, escuchamos, leemos y escribimos.',
        'También con gestos y dibujos.',
        'Escucha y espera tu turno.',
        'Hola, por favor, gracias, adiós.',
        'Todas las lenguas son valiosas.',
    ],
    cero=[
        'Saludas a la maestra al entrar en clase.',
        'Un pulgar arriba quiere decir «bien».',
        'En tu clase quizá alguien habla otra lengua en casa.',
    ],
    fondo=[
        ('Comunicarnos', '<p>Cuando <b>hablamos</b>, alguien nos <b>escucha</b>. Quien habla es el <b>emisor</b>; quien escucha, el <b>receptor</b>; y lo que dice, el <b>mensaje</b>. También nos comunicamos con <b>gestos</b>, con <b>dibujos</b> y <b>escribiendo</b>.</p>'),
        ('Saber escuchar', '<p>Para hablar en grupo: <b>miramos</b> a quien habla, <b>escuchamos</b> sin interrumpir y <b>levantamos la mano</b> para pedir el turno. Hablamos claro y sin gritar.</p>'),
        ('Muchas lenguas', '<p>En España se habla castellano, y también catalán, gallego y euskera. En tu clase puede haber niños que hablen árabe, rumano, inglés… ¡Todas las lenguas son importantes! Cada persona habla a su manera, y la respetamos.</p>\n<div class="box tip"><b>Juego</b> Aprende a decir «hola» en otra lengua que hable alguien de tu clase.</div>'),
    ],
    reel='l1p-t1-hablar', sim=('normas', 'Normas para hablar', 'Elige qué harías en cada situación.'),
    ejemplos=[
        dict(t='Turno', enun='Tu amigo te está contando algo. ¿Qué haces?',
             sol='<p>Primero escuchar.</p><p class="sol-ok">Le miro y le escucho sin interrumpir.</p>'),
        dict(t='Saludar', enun='¿Qué dices al llegar a casa de tu abuela?',
             sol='<p>Al llegar, saludamos.</p><p class="sol-ok">«¡Hola, abuela!»</p>'),
        dict(t='Gestos', enun='¿Qué quiere decir mover la cabeza de lado a lado?',
             sol='<p>Es un gesto.</p><p class="sol-ok">Quiere decir «no».</p>'),
    ],
    test=[
        dict(q='Quien escucha se llama…', o=[
            ('receptor', True, 'Recibe el mensaje.'),
            ('emisor', False, 'Es quien habla.'),
            ('mensaje', False, 'Es lo que se dice.'),
            ('maestro', False, 'No siempre.')]),
        dict(q='Para hablar en clase…', o=[
            ('levanto la mano', True, 'Pido el turno.'),
            ('grito', False, 'No.'),
            ('interrumpo', False, 'No.'),
            ('hablo todos a la vez', False, 'No.')]),
        dict(q='Al pedir algo, decimos…', o=[
            ('por favor', True, 'Palabra amable.'),
            ('ya', False, 'No.'),
            ('dame', False, 'Suena brusco.'),
            ('adiós', False, 'Es para despedirse.')]),
        dict(q='¿Qué lengua es importante?', o=[
            ('todas', True, 'Todas valen.'),
            ('solo una', False, 'No.'),
            ('ninguna', False, 'No.'),
            ('la más difícil', False, 'No.')]),
    ],
    trucos=['Ojos que miran, boca que espera.', 'Hola, por favor, gracias, adiós.'],
    errores=['Interrumpir a quien habla.', 'Gritar para que te oigan.', 'Reírse de cómo habla otra persona.'],
    videos=[('y8gc0I75J3U', 'Técnicas para hablar en público', 'Teacher Kerly Pabón')],
    mas='<p>En la cena, jugad a que cada uno cuente algo de su día mientras los demás escuchan sin interrumpir.</p>',
)
