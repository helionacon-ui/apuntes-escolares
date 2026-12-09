from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('¿Qué pasa?', ['entender', 'el problema'], AC), ('Opciones', ['qué puedo', 'hacer'], C2), ('Consecuencias', ['a quién', 'afecta'], C3), ('Decido', ['y asumo', 'la decisión'], C6)],
               label='Pensar antes de actuar', bw=112, gap=20, h=78, size=14)
    rows = [('Honestidad', 'decir la verdad', AC), ('Respeto', 'tratar bien a todos', C4), ('Responsabilidad', 'cumplir y asumir', C3), ('Solidaridad', 'ayudar a quien lo necesita', C6), ('Justicia', 'dar a cada uno lo que le toca', C2)]
    f2 = tabla(rows, x2=170, size=15, label='Algunos valores')
    return [('Cuatro pasos', f1, 'Una buena pregunta: ¿me gustaría que me lo hicieran a mí?'),
            ('Lo que nos guía', f2, 'Los valores son ideas que nos ayudan a decidir qué está bien.')]


T = dict(
    n=2, id='valores', titulo='Valores y decisiones', bloque='Autoconocimiento y autonomía moral', saberes=['A2'],
    objetivo='Reconocer valores como la honestidad, el respeto o la solidaridad, analizar dilemas sencillos y tomar decisiones pensando en las consecuencias para uno mismo y para los demás.',
    flash=[
        'Los valores nos ayudan a decidir qué está bien.',
        'Un dilema es una situación en la que dos valores chocan.',
        'Pensar: qué pasa, opciones, consecuencias, decido.',
        'Regla de oro: trata a los demás como quieres que te traten.',
        'Equivocarse es humano; lo importante es reparar.',
    ],
    cero=[
        'Si encuentras una cartera, devolverla es honestidad.',
        'Cuando tu amigo copia y te pregunta el profesor, chocan lealtad y honestidad.',
        'Pedir perdón y arreglar lo roto es responsabilidad.',
    ],
    fondo=[
        ('¿Qué son los valores?', r'''<p>Los <b>valores</b> son ideas sobre lo que es bueno y nos guían al actuar: <b>honestidad</b>, <b>respeto</b>, <b>responsabilidad</b>, <b>solidaridad</b>, <b>justicia</b>, <b>amistad</b>… Los aprendemos en casa, en el colegio y con nuestros amigos.</p>'''),
        ('Los dilemas', r'''<p>A veces dos valores chocan: quieres ser leal a un amigo, pero también decir la verdad. Eso es un <b>dilema</b>. Para decidir bien: entiende <b>qué pasa</b>, piensa en las <b>opciones</b>, imagina las <b>consecuencias</b> para todos y <b>decide</b>. Muchas veces hay una salida que respeta los dos valores.</p>'''),
        ('La regla de oro', r'''<p>Casi todas las culturas tienen una idea parecida: <b>trata a los demás como te gustaría que te trataran</b>. Es una buena brújula cuando dudas.</p>
<div class="box tip"><b>Idea</b> Si te equivocas, pide perdón y repara el daño: eso también es un valor.</div>'''),
    ],
    reel='v5p-t2-valores', sim=('dilema', 'Analiza un dilema', 'Elige un dilema, mira qué valores chocan y valora cada opción.'),
    ejemplos=[
        dict(t='Dilema', enun='Tu amigo copia en un examen y el profesor pregunta si alguien ha visto algo. ¿Qué valores chocan?',
             sol='<p>Lealtad con tu amigo y honestidad con la clase.</p><p class="sol-ok">Una salida: hablar con tu amigo y animarle a reconocerlo él.</p>'),
        dict(t='Consecuencias', enun='Te encuentras 10 € en el suelo del cole. ¿Qué consecuencias tiene quedártelos?',
             sol='<p>Alguien lo ha perdido y puede necesitarlo.</p><p class="sol-ok">Lo justo es entregarlo en conserjería o al tutor.</p>'),
        dict(t='Reparar', enun='Sin querer rompes el estuche de un compañero. ¿Qué haces?',
             sol='<p>Responsabilidad.</p><p class="sol-ok">Pedir perdón y ofrecerte a arreglarlo o reponerlo.</p>'),
    ],
    test=[
        dict(q='Un dilema es…', o=[
            ('una situación en la que chocan dos valores', True, 'Hay que pensar.'),
            ('un juego de mesa', False, 'No.'),
            ('una ley', False, 'No.'),
            ('una emoción', False, 'No.')]),
        dict(q='Decir la verdad aunque cueste es…', o=[
            ('honestidad', True, 'Un valor.'),
            ('egoísmo', False, 'No.'),
            ('miedo', False, 'No.'),
            ('pereza', False, 'No.')]),
        dict(q='La regla de oro dice…', o=[
            ('trata a los demás como quieres que te traten', True, 'Muy antigua y extendida.'),
            ('gana siempre', False, 'No.'),
            ('no ayudes a nadie', False, 'No.'),
            ('haz lo que quieras', False, 'No.')]),
        dict(q='Si te equivocas, lo mejor es…', o=[
            ('pedir perdón y reparar', True, 'Responsabilidad.'),
            ('echar la culpa a otro', False, 'No.'),
            ('esconderlo', False, 'No.'),
            ('enfadarte', False, 'No.')]),
    ],
    trucos=['Pregúntate: ¿me gustaría que me lo hicieran a mí?', 'Busca la opción que respete a todos.'],
    errores=['Decidir sin pensar en los demás.', 'Creer que solo hay dos opciones.', 'No asumir las consecuencias.'],
    videos=[],
    mas=r'''<p>Inventa un dilema con tu familia en la cena y discutid las opciones. En ESO estudiarás cómo han pensado sobre el bien los grandes filósofos.</p>''',
)
