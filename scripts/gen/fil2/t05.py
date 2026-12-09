from svgs import *
from ._fig import tabla


def figs():
    W, H = 440, 180
    b = arrow_defs()
    b += f'<circle cx="150" cy="90" r="70" fill="{AC}" opacity=".12"/><circle cx="290" cy="90" r="70" fill="{C4}" opacity=".12"/>'
    b += txt(110, 40, 'RAZÓN', AC, 13, 'middle', True) + txt(330, 40, 'FE', C4, 13, 'middle', True)
    b += txt(110, 90, 'verdades', FG, 11, 'middle') + txt(110, 106, 'naturales', FG, 11, 'middle')
    b += txt(330, 90, 'misterios', FG, 11, 'middle') + txt(330, 106, '(Trinidad)', FG, 11, 'middle')
    b += txt(220, 84, 'preámbulos', C6, 11, 'middle', True) + txt(220, 100, 'de la fe', C6, 11, 'middle', True) + txt(220, 116, '(existe Dios)', FG, 10, 'middle')
    b += txt(220, 174, 'No puede haber contradicción: ambas vienen de Dios', MU, 10.5, 'middle')
    f1 = svg(W, H, b, 'Relación entre fe y razón en Tomás de Aquino')
    rows = [('1. Movimiento', 'primer motor inmóvil', AC),
            ('2. Causalidad', 'primera causa eficiente', C4),
            ('3. Contingencia', 'ser necesario', C6),
            ('4. Grados de perfección', 'ser perfectísimo', C3),
            ('5. Orden del mundo', 'inteligencia ordenadora', C5)]
    f2 = tabla(rows, x2=190, size=11.5, label='Las cinco vías de Tomás de Aquino')
    return [('Fe y razón', f1, 'Dos fuentes de conocimiento distintas que coinciden en los preámbulos de la fe.'),
            ('Las cinco vías', f2, 'Todas parten de un hecho de experiencia y, como no cabe una serie infinita, concluyen en Dios.')]


T = dict(
    n=5, id='tomas', titulo='Tomás de Aquino: fe y razón, cinco vías y ley natural', bloque='Filosofía medieval', saberes=['A4', 'D1'],
    objetivo='Explicar la armonía entre fe y razón en Tomás de Aquino, la distinción entre esencia y existencia, las cinco vías y la teoría de la ley natural, y compararlo con Agustín y Aristóteles.',
    flash=[
        'Fe y razón son distintas pero no se contradicen. Coinciden en los preámbulos de la fe (existencia de Dios, inmortalidad del alma).',
        'Adapta a Aristóteles: hilemorfismo, potencia y acto, conocimiento por abstracción desde los sentidos.',
        'En las criaturas, esencia y existencia son distintas; solo en Dios coinciden.',
        'Cinco vías a posteriori: movimiento, causalidad, contingencia, grados de perfección y finalidad.',
        'Ley eterna → ley natural (conservarse, procrear y educar, conocer la verdad y vivir en sociedad) → ley positiva humana.',
    ],
    cero=[
        'En el siglo XIII llegaron a Europa, a través de traducciones árabes y judías, las obras de Aristóteles. Muchos teólogos las veían como un peligro.',
        'Tomás de Aquino demostró que se podía ser cristiano y aristotélico: la razón y la fe no se oponen.',
        'También pensó que hay una ley moral que todos pueden conocer con la razón y que ninguna ley humana debe contradecir.',
    ],
    fondo=[
        ('Contexto', r'''<p>Tomás de Aquino (1225-1274), fraile dominico, profesor en la Universidad de París. En su época las universidades se enfrentaban a la recepción de Aristóteles, transmitida por pensadores como <b>Averroes</b> (Córdoba) y <b>Maimónides</b>. El averroísmo latino defendía una «doble verdad». Frente a él y frente al agustinismo tradicional, Tomás construye una síntesis. Obras: <i>Suma contra gentiles</i> y <i>Suma teológica</i>.</p>'''),
        ('Fe, razón y metafísica', r'''<p>La <b>razón</b> y la <b>fe</b> son dos fuentes de conocimiento <b>distintas</b> (por su método y por su objeto) pero <b>compatibles</b>, porque las dos proceden de Dios. Algunas verdades solo se conocen por revelación (la Trinidad); otras se pueden demostrar racionalmente y también están reveladas: son los <b>preámbulos de la fe</b>. Si la razón llega a una conclusión contraria a la fe, es que ha razonado mal. La filosofía es así «sierva» de la teología, pero tiene autonomía en su campo. De Aristóteles toma el <b>hilemorfismo</b>, la teoría del <b>acto y la potencia</b> y el conocimiento por <b>abstracción</b>: nada hay en el entendimiento que no haya pasado antes por los sentidos. Añade la distinción entre <b>esencia</b> (qué es algo) y <b>existencia</b> (que sea): en las criaturas son distintas, porque podrían no existir; reciben el ser de Dios, en quien esencia y existencia son lo mismo.</p>'''),
        ('Las cinco vías y la ley natural', r'''<p>La existencia de Dios no es evidente para nosotros, por eso Tomás rechaza el argumento ontológico de Anselmo. Propone demostraciones <b>a posteriori</b>, desde los efectos: las <b>cinco vías</b>. Todas tienen la misma estructura: un hecho de experiencia, la aplicación del principio de causalidad y la imposibilidad de una serie infinita. En ética, sigue a Aristóteles: el fin último es la felicidad, que solo se alcanza plenamente en la contemplación de Dios. La <b>ley eterna</b> es el plan de Dios para el universo. La <b>ley natural</b> es su participación en la criatura racional; su primer principio es «hay que hacer el bien y evitar el mal», y sus preceptos siguen las inclinaciones naturales: <b>conservar la vida</b>, <b>procrear y educar a los hijos</b>, <b>conocer la verdad</b> y <b>vivir en sociedad</b>. Es universal e inmutable en sus principios. La <b>ley positiva</b> humana concreta la natural; una ley que la contradiga no es ley, sino corrupción de la ley. Es una base del <b>iusnaturalismo</b> y de la idea moderna de derechos humanos.</p>
<div class="box trap"><b>Cuidado</b> Las vías no prueban el Dios cristiano completo (Trinidad, encarnación): solo que existe un primer motor, una primera causa, un ser necesario…</div>'''),
    ],
    reel='f-t5-tomas', sim=('vias', 'Constructor de las cinco vías', 'Elige una vía y recorre paso a paso su argumento: hecho de experiencia, principio, imposibilidad de una serie infinita y conclusión.'),
    ejemplos=[
        dict(t='Compara', enun=r'''<p>Compara la relación entre fe y razón en Agustín y en Tomás.</p>''',
             sol=r'''<p><b>Agustín</b>: unidad; fe y razón colaboran en una única búsqueda de la verdad y no se distinguen campos. <b>Tomás</b>: distinción y armonía; son dos fuentes autónomas, con objetos parcialmente distintos (verdades naturales y misterios) que coinciden en los preámbulos. Agustín se apoya en Platón (iluminación, interioridad); Tomás en Aristóteles (abstracción, experiencia).</p>'''),
        dict(t='Explica', enun=r'''<p>Explica la tercera vía.</p>''',
             sol=r'''<p>Vemos seres <b>contingentes</b>: nacen y mueren, pueden ser y no ser. Si todo fuera contingente, en algún momento nada habría existido, y entonces nada existiría ahora, porque de la nada no sale nada. Por tanto, debe existir algún ser <b>necesario</b>, que no pueda no existir y que no reciba su necesidad de otro: Dios.</p>'''),
        dict(t='Disertación', enun=r'''<p>¿Puede una ley ser legal pero injusta?</p>''',
             sol=r'''<p>Esquema: <b>Tomás</b>: sí; si una ley positiva contradice la ley natural no obliga en conciencia. <b>Positivismo jurídico</b>: la validez de la ley depende de que se apruebe por el procedimiento debido. <b>Ejemplos</b>: leyes de segregación racial, desobediencia civil de Martin Luther King. <b>Conclusión</b>: las democracias incorporan principios morales en las constituciones (derechos fundamentales) para que una ley pueda anularse si los viola.</p>'''),
    ],
    test=[
        dict(q='Los preámbulos de la fe son…', o=[
            ('Verdades reveladas que también se demuestran por la razón', True, 'Por ejemplo, que Dios existe.'),
            ('Misterios que la razón no alcanza', False, 'Esos son los artículos de fe.'),
            ('Las oraciones previas a la misa', False, 'No.'),
            ('Verdades opuestas a la fe', False, 'No hay contradicción.')]),
        dict(q='Las cinco vías son argumentos…', o=[
            ('A posteriori, desde los efectos', True, 'Parten de la experiencia.'),
            ('A priori, desde el concepto de Dios', False, 'Ese es el argumento ontológico, que rechaza.'),
            ('Basados en la iluminación', False, 'Agustín.'),
            ('Basados en la fe', False, 'Son racionales.')]),
        dict(q='¿Cuál NO es una inclinación de la ley natural?', o=[
            ('Acumular riqueza', True, 'No figura entre ellas.'),
            ('Conservar la vida', False, 'Sí lo es.'),
            ('Conocer la verdad', False, 'Sí lo es.'),
            ('Vivir en sociedad', False, 'Sí lo es.')]),
        dict(q='En las criaturas, esencia y existencia son…', o=[
            ('Distintas', True, 'Pueden no existir.'),
            ('Idénticas', False, 'Solo en Dios.'),
            ('Ilusorias', False, 'No.'),
            ('Ideas separadas', False, 'No.')]),
    ],
    trucos=['Tomás = Aristóteles cristianizado.', 'Memoriza las vías con la regla MCC-GO: movimiento, causa, contingencia, grados, orden.', 'Ley natural: muy útil para disertaciones sobre derechos humanos y leyes injustas.'],
    errores=['Decir que Tomás subordina por completo la razón a la fe: le da autonomía.', 'Confundir ley eterna (en Dios) con ley natural (en el ser humano).', 'Citar el argumento ontológico como una de sus vías.'],
    videos=[('2bRGMTm9Y3Q', 'Tomás de Aquino (más fácil de lo que piensas)', 'Titi CLB')],
    mas=r'''<p>Averroes nació en Córdoba e Ibn Arabi en Murcia (1165): el pensamiento andalusí fue clave para que Aristóteles llegara a la Europa de Tomás. El <a href="https://www.cervantesvirtual.com/" rel="noopener" target="_blank">Cervantes Virtual</a> tiene textos de la <i>Suma teológica</i>.</p>''',
)
