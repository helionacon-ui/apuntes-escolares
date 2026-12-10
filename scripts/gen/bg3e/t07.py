from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Estímulo', ['luz, sonido,', 'calor…'], AC), ('Receptor', ['ojo, oído,', 'piel…'], C2), ('Nervio sensitivo', ['lleva', 'el impulso'], C3),
                ('Centro nervioso', ['encéfalo o', 'médula: decide'], C4), ('Efector', ['músculo', 'o glándula'], C5)], label='Del estímulo a la respuesta', bw=100, h=72)
    rows = [('Encéfalo', 'cerebro (voluntario, pensamiento), cerebelo (equilibrio), tronco (vital)', AC), ('Médula espinal', 'conduce impulsos y controla actos reflejos', C2),
            ('Nervios', 'sensitivos, motores y mixtos', C3), ('Ojo', 'retina con conos (color) y bastones (poca luz)', C4), ('Oído', 'audición (cóclea) y equilibrio', C5),
            ('Piel, lengua, nariz', 'tacto, temperatura, dolor, gusto y olfato', C6)]
    f2 = tabla(rows, x2=140, size=12.5, label='Sistema nervioso y sentidos')
    return [('La respuesta nerviosa', f1, 'En un acto reflejo, la médula responde sin esperar al cerebro.'),
            ('Partes', f2, 'El sistema nervioso central (encéfalo y médula) procesa; el periférico (nervios) comunica.')]


T = dict(
    n=7, id='nervioso', titulo='El sistema nervioso y los sentidos', bloque='El cuerpo humano', saberes=['C3', 'D2'],
    objetivo='Describir la neurona y el impulso nervioso, las partes del sistema nervioso central y periférico, los actos voluntarios y reflejos, y los órganos de los sentidos con sus cuidados.',
    flash=[
        'Neurona: cuerpo celular, dendritas y axón; se comunican en la sinapsis.',
        'SNC: encéfalo (cerebro, cerebelo, tronco) y médula espinal.',
        'SNP: nervios sensitivos (hacia el SNC) y motores (hacia los efectores).',
        'Acto reflejo: rápido, involuntario, lo controla la médula.',
        'Sentidos: vista, oído, olfato, gusto y tacto.',
    ],
    cero=[
        'El sistema nervioso es como una red de cables con un ordenador central.',
        'Los receptores captan lo que pasa fuera y dentro del cuerpo.',
        'El encéfalo tiene unos 86 000 millones de neuronas.',
    ],
    fondo=[
        ('Neuronas e impulso', r'''<p>La <b>neurona</b> recibe señales por las <b>dendritas</b> y las transmite por el <b>axón</b>, cubierto a menudo de mielina que acelera el impulso (hasta unos 100 m/s). En la <b>sinapsis</b>, la neurona libera neurotransmisores que activan a la siguiente. Algunas drogas y el alcohol alteran los neurotransmisores: por eso dañan la atención, la memoria y los reflejos, sobre todo en un cerebro que aún se está desarrollando.</p>'''),
        ('Voluntario y reflejo', r'''<p>Coger el móvil cuando suena es un acto <b>voluntario</b>: interviene la corteza cerebral, que decide. Retirar la mano de una olla caliente es un acto <b>reflejo</b>: el arco reflejo pasa por la médula y la respuesta llega antes de que sintamos el dolor. El cerebelo coordina el equilibrio y los movimientos aprendidos, como montar en bici.</p>'''),
        ('Los sentidos', r'''<p>En el <b>ojo</b>, la córnea y el cristalino enfocan la imagen en la <b>retina</b>; la miopía se corrige con lentes divergentes. En el <b>oído</b>, el tímpano y los huesecillos transmiten las vibraciones a la cóclea; el oído interno también controla el equilibrio. Escuchar música muy alta con auriculares puede causar pérdida auditiva permanente: regla 60/60 (no más del 60 % del volumen ni más de 60 minutos seguidos).</p>
<div class="box trap"><b>Cuidado</b> Los reflejos no los decide el cerebro, aunque luego el cerebro sí se entera.</div>'''),
    ],
    reel='bg3-t7-nervioso', sim=('reflejo', 'Mide tu tiempo de reacción', 'Pulsa cuando el recuadro se ponga verde: verás tu tiempo de reacción y por qué no es un reflejo.'),
    ejemplos=[
        dict(t='Clasificar', enun='¿Voluntario o reflejo? a) parpadear cuando algo se acerca al ojo; b) escribir un mensaje; c) salivar al oler comida.',
             sol='<p>Los reflejos son automáticos y rápidos.</p><p class="sol-ok">a) reflejo; b) voluntario; c) reflejo.</p>'),
        dict(t='Arco reflejo', enun='Ordena el arco reflejo al pincharte un dedo: músculo, receptor del dolor, médula, nervio motor, nervio sensitivo.',
             sol='<p>Receptor → vía de entrada → centro → vía de salida → efector.</p><p class="sol-ok">Receptor del dolor → nervio sensitivo → médula → nervio motor → músculo.</p>'),
        dict(t='Velocidad', enun='Un impulso viaja a 100 m/s. ¿Cuánto tarda en recorrer 1 m, del pie a la médula?',
             sol=r'''<p>\(t=\frac{1}{100}\) s.</p><p class="sol-ok">0,01 s = 10 ms.</p>'''),
    ],
    test=[
        dict(q='¿Qué parte del encéfalo controla el equilibrio?', o=[
            ('el cerebelo', True, 'Coordina movimientos y equilibrio.'),
            ('el cerebro', False, 'Controla los actos voluntarios.'),
            ('el bulbo raquídeo', False, 'Controla funciones vitales.'),
            ('la médula', False, 'No es parte del encéfalo.')]),
        dict(q='Los actos reflejos los controla…', o=[
            ('la médula espinal', True, 'Respuesta rápida.'),
            ('la corteza cerebral', False, 'Esa controla los voluntarios.'),
            ('el corazón', False, 'No.'),
            ('el cerebelo', False, 'No.')]),
        dict(q='Los conos de la retina permiten ver…', o=[
            ('los colores', True, 'Necesitan bastante luz.'),
            ('con poca luz', False, 'Eso son los bastones.'),
            ('el movimiento solo', False, 'No.'),
            ('en blanco y negro', False, 'Eso son los bastones.')]),
        dict(q='La sinapsis es…', o=[
            ('la conexión entre dos neuronas', True, 'Con neurotransmisores.'),
            ('una parte del oído', False, 'No.'),
            ('un tipo de nervio', False, 'No.'),
            ('el cuerpo de la neurona', False, 'No.')]),
    ],
    trucos=['Sensitivo = Sube información; motor = Manda la orden.', 'Regla 60/60 con los auriculares.', 'Dibuja el arco reflejo con cinco cajas.'],
    errores=['Pensar que el cerebro decide los reflejos.', 'Confundir cerebro y encéfalo.', 'Creer que la médula está en el cerebro.'],
    videos=[('YPVK5eegApM', 'Sistema nervioso central y periférico (3.º ESO)', 'Víctor Blanco Gozalo')],
    mas=r'''<p>Haz el experimento de la regla: un compañero suelta una regla y tú la atrapas. La distancia que cae indica tu tiempo de reacción (\(t=\sqrt{2d/9,8}\)). Compara con el simulador.</p>''',
)
