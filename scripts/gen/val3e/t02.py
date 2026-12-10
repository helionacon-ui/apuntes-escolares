from svgs import *
from ._fig import tabla, rejilla


def figs():
    rows = [('Alegría', 'algo bueno ocurre: compartir', C6), ('Tristeza', 'una pérdida: pedir apoyo', C2), ('Miedo', 'un peligro: protegerse', C3),
            ('Ira', 'una injusticia u obstáculo: poner límites', C4), ('Asco', 'algo dañino: alejarse', C5), ('Sorpresa', 'algo inesperado: prestar atención', AC)]
    f1 = tabla(rows, x2=100, size=12.5, label='Emociones básicas y para qué sirven')
    f2 = rejilla(['Pasiva', 'Agresiva', 'Asertiva'],
                 [('Qué hace', ['calla, cede', 'ataca, grita', 'dice lo que piensa']), ('Respeta a', ['a los demás', 'a sí mismo', 'a ambos']),
                  ('Ejemplo', ['«vale…»', '«¡eres tonto!»', '«prefiero que no»'])],
                 w0=82, cw=110, rh=30, size=12, label='Tres estilos de comunicación')
    return [('Emociones', f1, 'Todas las emociones son útiles; lo importante es qué hacemos con ellas.'),
            ('Ser asertivo', f2, 'La asertividad defiende tus derechos sin pisar los de los demás.')]


T = dict(
    n=2, id='identidad-emociones', titulo='Identidad, emociones y autoestima', bloque='Autoconocimiento y autonomía moral', saberes=['A2'],
    objetivo='Reconocer y regular las propias emociones, construir una autoestima sana, comunicarse de forma asertiva y distinguir relaciones afectivas sanas de relaciones de control.',
    flash=[
        'Identidad: lo que soy, construido con mi historia, mis gustos y mis relaciones.',
        'Emociones básicas: alegría, tristeza, miedo, ira, asco, sorpresa.',
        'Regular una emoción no es reprimirla: es expresarla de forma adecuada.',
        'Asertividad: decir lo que pienso respetando al otro.',
        'Relación sana: confianza, respeto y libertad; no control.',
    ],
    cero=[
        'En la adolescencia cambia el cuerpo y también cómo te ves.',
        'Sentir enfado no es malo; pegar o insultar sí.',
        'Quererte bien es la base para querer bien.',
    ],
    fondo=[
        ('Identidad y autoestima', r'''<p>La <b>identidad</b> se forma poco a poco con la familia, los amigos, la cultura y tus propias decisiones. La <b>autoestima</b> es cómo te valoras. Una autoestima sana no es creerse perfecto, sino aceptar tus límites y reconocer tus capacidades. Las redes sociales, con imágenes retocadas y «likes», pueden distorsionar cómo nos vemos.</p>'''),
        ('Inteligencia emocional', r'''<p>Consiste en <b>reconocer</b> lo que sientes, <b>nombrarlo</b>, entender qué lo causa y <b>regularlo</b>: respirar, esperar, hablar con alguien, hacer deporte. También implica <b>empatía</b>: reconocer las emociones de los demás. Pedir ayuda cuando algo nos supera es un signo de fortaleza; en el centro educativo puedes hablar con tu tutor o con orientación.</p>'''),
        ('Relaciones sanas', r'''<p>En una relación (de amistad o de pareja) sana hay <b>respeto</b>, confianza, comunicación y espacio propio. Son señales de alarma: controlar el móvil, decidir con quién puedes salir, celos constantes, humillar o aislar. Eso no es amor, es <b>control</b>, y puede ser el inicio de la violencia. El teléfono 016 atiende de forma gratuita y no deja rastro en la factura.</p>
<div class="box trap"><b>Cuidado</b> Los celos no son una prueba de amor.</div>'''),
    ],
    reel='val3-t2-emociones', sim=('emociones', 'Nombra la emoción', 'Lee la situación, identifica la emoción y elige la respuesta más asertiva.'),
    ejemplos=[
        dict(t='Asertividad', enun='Un compañero te pide siempre los deberes para copiarlos. Escribe una respuesta asertiva.',
             sol='<p>Di lo que piensas, sin atacar.</p><p class="sol-ok">«Entiendo que vas justo, pero no me gusta que copies mis deberes. Si quieres, los repasamos juntos en el recreo.»</p>'),
        dict(t='Regular', enun='Te enfadas mucho porque pierdes un partido. Propón tres formas de regular la ira.',
             sol='<p>Antes, durante y después.</p><p class="sol-ok">Respirar hondo y contar hasta diez, alejarse un momento y hablar después con calma sobre lo que ha pasado.</p>'),
        dict(t='Señal de alarma', enun='Tu amiga dice que su novio le revisa el móvil «porque la quiere». ¿Qué le dirías?',
             sol='<p>Distingue amor y control.</p><p class="sol-ok">Que revisar el móvil es control, no amor; que tiene derecho a su intimidad y que puede pedir ayuda a un adulto de confianza o al 016.</p>'),
    ],
    test=[
        dict(q='La asertividad consiste en…', o=[
            ('expresar lo que piensas respetando a los demás', True, 'Ni pasivo ni agresivo.'),
            ('callar para evitar conflictos', False, 'Eso es pasividad.'),
            ('imponer tu opinión', False, 'Eso es agresividad.'),
            ('hacer lo que dice el grupo', False, 'No.')]),
        dict(q='Regular una emoción significa…', o=[
            ('expresarla de forma adecuada', True, 'No reprimirla.'),
            ('no sentir nada', False, 'No.'),
            ('ocultarla siempre', False, 'No.'),
            ('dejarla explotar', False, 'No.')]),
        dict(q='Es una señal de relación de control…', o=[
            ('revisar el móvil de la pareja', True, 'Vulnera su intimidad.'),
            ('respetar sus amistades', False, 'Es sano.'),
            ('hablar de los problemas', False, 'Es sano.'),
            ('tener aficiones propias', False, 'Es sano.')]),
        dict(q='La empatía es…', o=[
            ('ponerse en el lugar del otro', True, 'Entender lo que siente.'),
            ('estar siempre de acuerdo', False, 'No.'),
            ('tener muchos amigos', False, 'No.'),
            ('no enfadarse nunca', False, 'No.')]),
    ],
    trucos=['Reconocer, nombrar, entender, regular.', 'Mensajes en primera persona: «yo me siento…».', 'Amor = libertad; control = alarma.'],
    errores=['Pensar que hay emociones «malas».', 'Confundir asertividad con agresividad.', 'Normalizar los celos.'],
    videos=[('mT8qVzEhiEA', 'Cuatro pilares para una buena autoestima', 'AprendemosJuntos')],
    mas=r'''<p>Lleva un diario emocional durante una semana: cada noche apunta una emoción del día, qué la causó y cómo reaccionaste. ¿Ves algún patrón?</p>''',
)
