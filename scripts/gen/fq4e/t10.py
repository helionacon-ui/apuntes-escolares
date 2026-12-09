from svgs import *
from ._fig import tabla


def figs():
    b = f'<rect x="40" y="70" width="320" height="10" fill="{MU}" opacity=".35"/>'
    b += f'<rect x="170" y="40" width="60" height="30" fill="{C4}" opacity=".3" stroke="{C4}"/>' + txt(200, 60, 'm', C4, 13, 'middle', True)
    b += line(230, 55, 310, 55, AC, 3) + txt(315, 59, 'F aplicada', AC, 12, 'start', True)
    b += line(170, 65, 110, 65, C5, 3) + txt(105, 69, 'rozamiento', C5, 12, 'end', True)
    b += line(200, 70, 200, 125, C2, 3) + txt(205, 120, 'peso P = m·g', C2, 12, 'start', True)
    b += line(195, 40, 195, 5, C6, 3) + txt(190, 15, 'normal N', C6, 12, 'end', True)
    f1 = svg(420, 135, b, 'Fuerzas sobre un bloque que se arrastra')
    rows = [('1.ª ley (inercia)', 'si ΣF = 0, reposo o MRU', AC), ('2.ª ley', 'ΣF = m·a', C4), ('3.ª ley', 'acción y reacción: iguales y opuestas, en cuerpos distintos', C2),
            ('Rozamiento', 'Fr = μ·N, se opone al movimiento', C5), ('Unidad', '1 N = 1 kg·m/s²', MU)]
    f2 = tabla(rows, x2=120, size=12.5, label='Leyes de Newton')
    return [('Diagrama de fuerzas', f1, 'Dibuja todas las fuerzas antes de aplicar la segunda ley.'),
            ('Leyes', f2, 'Tres leyes que explican casi todos los movimientos cotidianos.')]


T = dict(
    n=10, id='newton', titulo='Las fuerzas y las leyes de Newton', bloque='La interacción', saberes=['D2'],
    objetivo='Identificar y representar las fuerzas que actúan sobre un cuerpo, calcular la fuerza resultante y aplicar las tres leyes de Newton, incluido el rozamiento, a situaciones cotidianas.',
    flash=[
        'Fuerza: interacción que cambia el movimiento o deforma; vector; se mide en newtons.',
        '1.ª ley: sin fuerza neta, el cuerpo sigue en reposo o en MRU.',
        '2.ª ley: F = m·a.',
        '3.ª ley: a toda acción corresponde una reacción igual y opuesta.',
        'Rozamiento: se opone al deslizamiento; Fr = μ·N.',
    ],
    cero=[
        'Una fuerza puede poner algo en movimiento, frenarlo o deformarlo.',
        'Si empujas más fuerte, el objeto acelera más.',
        'Cuando empujas una pared, la pared te empuja a ti.',
    ],
    fondo=[
        ('Las fuerzas', r'''<p>Una fuerza es una <b>magnitud vectorial</b>: tiene módulo, dirección y sentido. Se mide con un dinamómetro, en newtons (N). Si actúan varias, se suman como vectores: si tienen la misma dirección se suman o restan; si son perpendiculares se usa Pitágoras. Fuerzas habituales: peso, normal, tensión, rozamiento y fuerzas aplicadas.</p>'''),
        ('Las tres leyes', r'''<p><b>Inercia</b>: un cuerpo mantiene su estado de reposo o MRU si la fuerza neta es nula; por eso el cinturón de seguridad es vital en una frenada brusca. <b>Fundamental</b>: ΣF = m·a; con la misma fuerza, más masa implica menos aceleración. <b>Acción y reacción</b>: las fuerzas aparecen por parejas, iguales y opuestas, pero actúan sobre cuerpos distintos, así que no se anulan; así avanza un remero en el Mar Menor o despega un cohete.</p>'''),
        ('El rozamiento', r'''<p>El rozamiento aparece entre superficies en contacto y se opone al deslizamiento. Su valor es Fr = μ·N, donde μ depende de las superficies. Sin rozamiento no podríamos andar ni frenar; en una carretera mojada μ baja y la distancia de frenado aumenta.</p>
<div class="box trap"><b>Cuidado</b> Acción y reacción no se anulan: actúan sobre cuerpos diferentes.</div>'''),
    ],
    reel='fq4-t10-newton', sim=('plano', 'Plano inclinado', 'Cambia el ángulo, la masa y el coeficiente de rozamiento: verás las fuerzas a escala y si el bloque se queda quieto o desliza, con qué aceleración.'),
    ejemplos=[
        dict(t='Segunda ley', enun='Empujamos un carro de 20 kg con 60 N y el rozamiento es de 20 N. ¿Aceleración?',
             sol='<p>ΣF = 60 − 20 = 40 N; a = 40 / 20 = 2 m/s².</p><p class="sol-ok">2 m/s².</p>'),
        dict(t='Rozamiento', enun='Un bloque de 10 kg sobre el suelo (μ = 0,3). ¿Qué fuerza mínima hay que hacer para moverlo a velocidad constante? (g = 9,8)',
             sol='<p>N = 98 N; Fr = 0,3 · 98 = 29,4 N. A velocidad constante ΣF = 0: F = 29,4 N.</p><p class="sol-ok">29,4 N.</p>'),
        dict(t='Tercera ley', enun='¿Por qué avanza un nadador al empujar el agua hacia atrás?',
             sol='<p>El agua ejerce sobre el nadador una fuerza igual y opuesta, hacia delante.</p><p class="sol-ok">Acción y reacción.</p>'),
    ],
    test=[
        dict(q='Si la fuerza neta sobre un cuerpo es cero, este…', o=[
            ('sigue en reposo o con MRU', True, 'Primera ley.'),
            ('se para siempre', False, 'No si ya se movía.'),
            ('acelera', False, 'No.'),
            ('cae', False, 'No.')]),
        dict(q='Con F = 30 N y m = 10 kg, la aceleración es…', o=[
            ('3 m/s²', True, 'a = F/m.'),
            ('300 m/s²', False, 'Has multiplicado.'),
            ('0,3 m/s²', False, 'No.'),
            ('30 m/s²', False, 'No.')]),
        dict(q='Las fuerzas de acción y reacción…', o=[
            ('actúan sobre cuerpos distintos', True, 'Por eso no se anulan.'),
            ('se anulan siempre', False, 'No.'),
            ('son de distinto valor', False, 'Son iguales.'),
            ('tienen el mismo sentido', False, 'Opuesto.')]),
        dict(q='El rozamiento…', o=[
            ('se opone al deslizamiento', True, 'Fr = μ·N.'),
            ('siempre ayuda al movimiento', False, 'No.'),
            ('solo existe en el agua', False, 'No.'),
            ('no depende de las superficies', False, 'Sí depende (μ).')]),
    ],
    trucos=['Dibuja el diagrama de fuerzas siempre.', 'ΣF = m·a con signos: elige un sentido positivo.', 'En horizontal, N = P si no hay otras fuerzas verticales.'],
    errores=['Pensar que hace falta fuerza para mantener un MRU sin rozamiento.', 'Anular acción y reacción.', 'Olvidar el rozamiento en la suma.'],
    videos=[('bloqtMUkn5Q', 'Las fuerzas: leyes de Newton (4.º ESO)', 'AntonioProfe'), ('9tbYjeOSvoM', 'Plano inclinado con rozamiento desde cero', 'seletube')],
    mas=r'''<p>Usa una goma elástica como dinamómetro casero: calíbrala con objetos de masa conocida y mide la fuerza para arrastrar un libro sobre distintas superficies.</p>''',
)
