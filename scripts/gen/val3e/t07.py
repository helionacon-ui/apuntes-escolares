from svgs import *
from ._fig import tabla


def figs():
    rows = [('1931', 'la Constitución de la II República reconoce el voto femenino', AC), ('1933', 'las españolas votan por primera vez en elecciones generales', C2),
            ('1978', 'la Constitución prohíbe la discriminación por sexo (art. 14)', C3), ('2004', 'Ley de medidas de protección integral contra la violencia de género', C4),
            ('2007', 'Ley para la igualdad efectiva de mujeres y hombres', C5), ('8 de marzo', 'Día Internacional de la Mujer', C6)]
    f1 = tabla(rows, x2=100, size=12.5, label='Hitos de la igualdad en España')
    rows2 = [('Sexismo', 'trato desigual por razón de sexo', AC), ('Estereotipo', '«los chicos no lloran», «las chicas no son de ciencias»', C2), ('Brecha salarial', 'diferencia media de sueldo', C3),
             ('Techo de cristal', 'barreras invisibles para llegar a puestos altos', C4), ('Corresponsabilidad', 'repartir por igual las tareas y los cuidados', C6), ('016', 'teléfono gratuito que no deja rastro en la factura', C5)]
    f2 = tabla(rows2, x2=155, size=12.5, label='Conceptos para entender la desigualdad')
    return [('Un camino largo', f1, 'La igualdad legal se ha conseguido en pocas décadas; la igualdad real aún avanza.'),
            ('Ponerle nombre', f2, 'Nombrar los estereotipos ayuda a desmontarlos.')]


T = dict(
    n=7, id='igualdad', titulo='Igualdad entre mujeres y hombres', bloque='Sociedad, justicia y democracia', saberes=['B3'],
    objetivo='Distinguir igualdad legal e igualdad real, reconocer estereotipos sexistas y desigualdades como la brecha salarial, valorar la lucha por los derechos de las mujeres y saber identificar y prevenir la violencia de género.',
    flash=[
        'Igualdad legal: mismos derechos en las leyes. Igualdad real: en la vida diaria.',
        'Estereotipo: idea simplificada sobre cómo «deben» ser chicos y chicas.',
        'España: voto femenino en 1931; art. 14 de la Constitución.',
        'Brecha salarial, techo de cristal, reparto desigual de los cuidados.',
        'Violencia de género: 016, gratuito y sin rastro en la factura.',
    ],
    cero=[
        'Hasta hace menos de cien años las mujeres no podían votar en España.',
        'Muchos juguetes y anuncios todavía separan «cosas de chicos» y «cosas de chicas».',
        'La igualdad beneficia a todos.',
    ],
    fondo=[
        ('Una conquista reciente', r'''<p>Durante siglos las mujeres no pudieron votar, estudiar en la universidad o tener una cuenta bancaria sin permiso del marido. Las <b>sufragistas</b> lucharon por el voto; en España lo defendió en las Cortes <b>Clara Campoamor</b> y se aprobó en <b>1931</b>. Durante el franquismo las mujeres perdieron muchos derechos, que la democracia recuperó. La Constitución de 1978 (art. 14) prohíbe toda discriminación por sexo.</p>'''),
        ('Igualdad real', r'''<p>Aunque la ley es igual para todos, persisten desigualdades: la <b>brecha salarial</b>, el <b>techo de cristal</b>, la menor presencia de mujeres en ingenierías o de hombres en enfermería, y el reparto desigual de las tareas de casa y del cuidado de hijos y mayores. Los <b>estereotipos</b> que aprendemos desde pequeños limitan a chicas y chicos. La <b>corresponsabilidad</b> en casa y la educación son claves.</p>'''),
        ('Violencia de género', r'''<p>Es la violencia que se ejerce sobre las mujeres por el hecho de serlo, sobre todo en la pareja o expareja. No es solo física: también psicológica (insultos, control, aislamiento), sexual o económica, y puede empezar en relaciones adolescentes con <b>control del móvil y celos</b>. Ante cualquier sospecha se puede llamar al <b>016</b> (gratuito, 24 horas, no deja rastro en la factura) o, en emergencia, al 112.</p>
<div class="box trap"><b>Cuidado</b> Feminismo no significa que las mujeres valgan más, sino igualdad de derechos y oportunidades.</div>'''),
    ],
    reel='val3-t7-igualdad', sim=('brecha', 'Calcula la brecha', 'Introduce el salario medio de mujeres y hombres: verás la brecha salarial y cuántos días «trabajaría gratis» una mujer al año.'),
    ejemplos=[
        dict(t='Estereotipo', enun='Un anuncio de juguetes muestra a niñas con muñecas y a niños con herramientas. ¿Qué mensaje transmite?',
             sol='<p>¿Qué se espera de cada uno?</p><p class="sol-ok">Que el cuidado es cosa de chicas y la técnica de chicos: es un estereotipo que limita a ambos.</p>'),
        dict(t='Brecha', enun='Si una mujer cobra 22 000 € al año y un hombre en un puesto equivalente 25 000 €, ¿cuál es la brecha?',
             sol='<p>Brecha = (H − M) / H × 100.</p><p class="sol-ok">(25 000 − 22 000) / 25 000 × 100 = 12 %.</p>'),
        dict(t='Señales', enun='Cita tres conductas de control que pueden anunciar violencia en una pareja adolescente.',
             sol='<p>No solo golpes.</p><p class="sol-ok">Revisar el móvil, decidir cómo vestirse o con quién salir y aislarla de sus amistades.</p>'),
    ],
    test=[
        dict(q='Las mujeres españolas consiguieron el derecho al voto en…', o=[
            ('1931', True, 'Constitución de la II República.'),
            ('1978', False, 'No.'),
            ('1900', False, 'No.'),
            ('1975', False, 'No.')]),
        dict(q='El techo de cristal es…', o=[
            ('una barrera invisible para llegar a puestos de dirección', True, 'No está escrita, pero existe.'),
            ('un tipo de edificio', False, 'No.'),
            ('la brecha salarial', False, 'Están relacionados, pero no es lo mismo.'),
            ('una ley', False, 'No.')]),
        dict(q='El teléfono contra la violencia de género es…', o=[
            ('016', True, 'Gratuito y sin rastro.'),
            ('017', False, 'Es de ciberseguridad.'),
            ('091', False, 'Policía.'),
            ('010', False, 'No.')]),
        dict(q='Corresponsabilidad significa…', o=[
            ('repartir por igual tareas y cuidados', True, 'En casa y en la familia.'),
            ('que cada uno haga lo suyo', False, 'No.'),
            ('ayudar de vez en cuando', False, 'No basta.'),
            ('pagar a medias', False, 'No es solo eso.')]),
    ],
    trucos=['Igualdad legal ≠ igualdad real.', 'Detecta el estereotipo: ¿lo dirías igual del otro sexo?', '016: recuérdalo.'],
    errores=['Pensar que la igualdad ya está conseguida del todo.', 'Confundir celos con amor.', 'Creer que la violencia solo es física.'],
    videos=[('j7f_c5XhX4s', 'Ni más ni menos: ¿qué es la igualdad de género?', 'Gobierno de Aragón')],
    mas=r'''<p>Investiga la vida de una científica o inventora (por ejemplo, Margarita Salas o Hedy Lamarr) y prepara una ficha para el 11 de febrero, Día de la Mujer y la Niña en la Ciencia.</p>''',
)
