from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Andar', 'paso a paso', AC), ('Correr', 'más rápido', C4), ('Cuadrupedia', 'a cuatro patas', C3), ('Reptar', 'tumbado, como una serpiente', C6)], w=397, x2=135, size=16, label='Formas de desplazarse')
    f2 = tabla([('Adelante', 'hacia delante', AC), ('Atrás', 'de espaldas, con cuidado', C4), ('De lado', 'como un cangrejo', C3), ('En zigzag', 'esquivando', C6)], w=360, x2=116, size=16, label='Direcciones')
    return [('Formas de desplazarse', f1, 'Cambia la velocidad y la dirección.'),
            ('Direcciones', f2, 'Mira siempre por dónde vas.')]


T = dict(
    n=2, id='desplazamientos', titulo='Andar, correr y desplazarse', bloque='Habilidades', saberes=['C1', 'A1'],
    objetivo='Desplazarse de muchas formas (andar, correr, a cuatro patas, reptar), cambiar de dirección y de velocidad y esquivar sin chocar.',
    flash=[
        'Andar, correr, cuadrupedia, reptar.',
        'Adelante, atrás, de lado.',
        'Lento y rápido.',
        'Esquivar sin chocar.',
        'Parar a tiempo.',
    ],
    cero=[
        'En el patio corremos jugando al pilla-pilla.',
        'Los gatos andan a cuatro patas.',
        'En una carrera, al final paramos poco a poco.',
    ],
    fondo=[
        ('Moverse de sitio', '<p>Para ir de un sitio a otro podemos <b>andar</b>, <b>correr</b>, ir a <b>cuatro patas</b> (cuadrupedia) o <b>reptar</b> por el suelo como una serpiente.</p>'),
        ('Dirección y velocidad', '<p>Nos movemos <b>adelante</b>, <b>atrás</b>, <b>de lado</b> o en <b>zigzag</b>. Podemos ir <b>despacio</b> o <b>deprisa</b>, y debemos saber <b>pararnos</b> a tiempo.</p>'),
        ('Sin chocar', '<p>Cuando corremos con otros, <b>miramos</b> por dónde vamos y <b>esquivamos</b> a los compañeros. Así nadie se hace daño.</p>\n<div class="box tip"><b>Juego</b> «Semáforo»: verde corres, amarillo andas, rojo te paras.</div>'),
    ],
    reel='e2p-t2-desplazar', sim=('habilidades', '¿Qué acción es?', 'Di si cada acción es un desplazamiento, un salto o un giro.'),
    ejemplos=[
        dict(t='Forma', enun='¿Cómo se desplaza una serpiente?',
             sol='<p>Por el suelo.</p><p class="sol-ok">Reptando.</p>'),
        dict(t='Dirección', enun='¿Cómo andan los cangrejos?',
             sol='<p>Hacia un lado.</p><p class="sol-ok">De lado.</p>'),
        dict(t='Seguridad', enun='Vas corriendo y hay un compañero delante. ¿Qué haces?',
             sol='<p>Sin chocar.</p><p class="sol-ok">Lo esquivo o freno.</p>'),
    ],
    test=[
        dict(q='Ir a cuatro patas es…', o=[
            ('cuadrupedia', True, 'Manos y pies.'),
            ('reptar', False, 'No.'),
            ('saltar', False, 'No.'),
            ('girar', False, 'No.')]),
        dict(q='Para no chocar…', o=[
            ('miro por dónde voy', True, 'Atención.'),
            ('cierro los ojos', False, 'No.'),
            ('empujo', False, 'No.'),
            ('corro sin mirar', False, 'No.')]),
        dict(q='En el juego del semáforo, en rojo…', o=[
            ('me paro', True, 'Rojo: parar.'),
            ('corro', False, 'No.'),
            ('salto', False, 'No.'),
            ('ando', False, 'No.')]),
        dict(q='Reptar es moverse…', o=[
            ('tumbado por el suelo', True, 'Como una serpiente.'),
            ('de puntillas', False, 'No.'),
            ('saltando', False, 'No.'),
            ('volando', False, 'No.')]),
    ],
    trucos=['Mira, esquiva, para.', 'Adelante, atrás, de lado.'],
    errores=['Correr sin mirar.', 'Frenar de golpe delante de otro.', 'Ir hacia atrás deprisa.'],
    videos=[('EaaUQTZS9X0', 'Habilidades motrices básicas', 'Nacho Pérez EF')],
    mas='<p>En el parque, prueba a ir de un banco a otro de cuatro formas distintas.</p>',
)
