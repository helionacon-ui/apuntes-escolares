from svgs import *
from ._fig import tabla


def _hex(cx, cy, c, n):
    pts = [(cx - 30, cy - 12), (cx, cy - 28), (cx + 30, cy - 12), (cx + 30, cy + 16), (cx, cy + 30), (cx - 30, cy + 16)]
    d = ' '.join(f'{x},{y}' for x, y in pts)
    b = f'<polygon points="{d}" fill="{c}" opacity=".14" stroke="{c}" stroke-width="2"/>'
    b += txt(cx + 18, cy - 16, 'O', c, 12, 'middle', True) + txt(cx, cy + 6, n, c, 12, 'middle', True)
    return b


def figs():
    b = _hex(90, 70, AC, 'glucosa') + _hex(250, 70, AC, 'glucosa')
    b += txt(126, 94, 'C1', MU, 10.5) + txt(214, 94, 'C4', MU, 10.5)
    b += line(120, 86, 160, 104, C4, 2.5) + line(160, 104, 220, 86, C4, 2.5) + f'<circle cx="160" cy="104" r="9" fill="{C4}"/>' + txt(160, 108, 'O', '#fff', 11, 'middle', True)
    b += txt(160, 134, 'enlace O-glucosídico α(1→4)', C4, 12, 'middle', True) + txt(160, 152, 'se libera una molécula de H₂O', MU, 11)
    b += txt(360, 50, 'Maltosa', FG, 13, 'middle', True) + txt(360, 70, 'disacárido', MU, 11) + txt(360, 100, 'Repetido miles', FG, 11.5) + txt(360, 116, 'de veces:', FG, 11.5) + txt(360, 134, 'almidón, glucógeno', C6, 11.5, 'middle', True)
    b += txt(220, 186, 'Con enlaces β(1→4) se forma la celulosa, que no podemos digerir.', MU, 11.5)
    f1 = svg(440, 200, b, 'Dos glucosas unidas por un enlace O-glucosídico alfa 1-4 forman maltosa')
    rows = [('Ácidos grasos', 'saturados (sin dobles enlaces) e insaturados (con ellos)', C4),
            ('Triglicéridos', 'glicerina + 3 ácidos grasos (enlace éster): reserva', AC),
            ('Fosfolípidos', 'anfipáticos: forman la bicapa de las membranas', C6),
            ('Ceras', 'impermeabilizan hojas, plumas y piel', MU),
            ('Esteroides', 'colesterol, hormonas sexuales, vitamina D', C5),
            ('Terpenos', 'carotenos, vitaminas A, E y K', C3)]
    f2 = tabla(rows, x2=120, size=11.5, label='Clasificación de los lípidos y su función principal')
    return [('Cómo se unen dos azúcares', f1, 'El tipo de enlace (α o β) decide si el polisacárido es una reserva digerible o una fibra estructural.'),
            ('Los lípidos', f2, 'Grupo variado unido por una propiedad: no se disuelven en agua.')]


T = dict(
    n=2, id='glucidos-lipidos', titulo='Glúcidos y lípidos', bloque='Biomoléculas', saberes=['A2'],
    objetivo='Reconocer la estructura de monosacáridos, disacáridos y polisacáridos, el enlace O-glucosídico, la clasificación y funciones de los lípidos y el comportamiento anfipático de los fosfolípidos.',
    flash=[
        'Monosacáridos: aldosas y cetosas; triosas, pentosas (ribosa, desoxirribosa) y hexosas (glucosa, fructosa, galactosa).',
        'Enlace O-glucosídico: une monosacáridos liberando agua. Maltosa, lactosa y sacarosa son disacáridos.',
        'Almidón (plantas) y glucógeno (animales): reserva con enlaces α. Celulosa y quitina: estructura con enlaces β.',
        'Triglicérido = glicerina + 3 ácidos grasos por enlaces éster. Saponificación: con una base fuerte da jabón.',
        'Fosfolípidos: cabeza polar y colas apolares → bicapa lipídica.',
    ],
    cero=[
        'Los glúcidos (azúcares) son la gasolina rápida de la célula, y algunos también son ladrillos, como la celulosa de las plantas.',
        'Los lípidos (grasas) guardan mucha energía en poco espacio, forman las membranas y algunos son hormonas.',
        'Lo que distingue a los lípidos es que no se mezclan con el agua. Por eso el aceite flota en el gazpacho.',
    ],
    fondo=[
        ('Glúcidos', r'''<p>Son polihidroxialdehídos o polihidroxicetonas. Los <b>monosacáridos</b> se clasifican por el número de carbonos (triosas, tetrosas, pentosas, hexosas) y por el grupo funcional (<b>aldosas</b> si tienen aldehído, <b>cetosas</b> si tienen cetona). Tienen carbonos asimétricos, por eso presentan isómeros D y L; en los seres vivos predominan los D. En disolución, las pentosas y hexosas se cierran en anillo, y aparece un nuevo carbono asimétrico (anomérico) que da las formas <b>α</b> y <b>β</b>.</p>
<p>El <b>enlace O-glucosídico</b> une el carbono anomérico de un monosacárido con un –OH de otro y libera una molécula de agua. Disacáridos: <b>maltosa</b> (glucosa + glucosa, α1→4), <b>lactosa</b> (galactosa + glucosa, β1→4), <b>sacarosa</b> (glucosa + fructosa, α1→β2; no es reductora porque usa los dos carbonos anoméricos). Polisacáridos: <b>almidón</b> (amilosa y amilopectina, reserva vegetal), <b>glucógeno</b> (reserva animal, muy ramificado, en hígado y músculo), <b>celulosa</b> (glucosas β1→4, cadenas rectas unidas por puentes de hidrógeno, pared vegetal) y <b>quitina</b> (exoesqueleto de artrópodos y pared de hongos).</p>
<div class="box trap"><b>Cuidado</b> La sacarosa NO es reductora (da negativo con el reactivo de Fehling); la maltosa y la lactosa sí.</div>'''),
        ('Lípidos', r'''<p>Son insolubles en agua y solubles en disolventes orgánicos. Los <b>ácidos grasos</b> tienen una larga cadena hidrocarbonada y un grupo carboxilo: son <b>saturados</b> (sin dobles enlaces, sólidos a temperatura ambiente, como en el tocino) o <b>insaturados</b> (con dobles enlaces que doblan la cadena, líquidos, como el ácido oleico del aceite de oliva). Los <b>triglicéridos</b> o grasas se forman por esterificación de la glicerina con tres ácidos grasos; son la principal reserva energética (unos 9 kcal/g frente a unas 4 kcal/g de los glúcidos) y aislantes térmicos. Con una base fuerte se hidrolizan y dan jabón: <b>saponificación</b>.</p>
<p>Los <b>fosfolípidos</b> son <b>anfipáticos</b>: una cabeza polar (fosfato y alcohol) y dos colas apolares. En agua forman espontáneamente micelas o <b>bicapas</b>, la base de todas las membranas. Los lípidos insaponificables incluyen los <b>esteroides</b> (colesterol, que da fluidez estable a la membrana animal; hormonas sexuales; ácidos biliares; vitamina D) y los <b>terpenos</b> (carotenoides, vitaminas A, E y K, caucho).</p>'''),
        ('Relación con la salud', r'''<p>El exceso de grasas saturadas y de colesterol LDL se relaciona con la aterosclerosis; los ácidos grasos insaturados de la dieta mediterránea, como los del aceite de oliva, ayudan a mejorar el perfil de lípidos. Las personas con intolerancia a la lactosa producen poca <b>lactasa</b>, la enzima que rompe el enlace de la lactosa.</p>'''),
    ],
    reel='b-t2-glucidos', sim=('biomoleculas', 'Identifica la biomolécula', 'Elige una biomolécula y el simulador te dice de qué tipo es, qué enlace la forma, dónde está y para qué sirve. Úsalo para repasar las tablas del tema.'),
    ejemplos=[
        dict(t='Compara', enun=r'''<p>El almidón y la celulosa están formados solo por glucosa. ¿Por qué el ser humano digiere el almidón (pan, arroz de Calasparra) pero no la celulosa?</p>''',
             sol=r'''<p>Por el tipo de enlace. El almidón tiene enlaces <b>α(1→4)</b> (y α(1→6) en las ramificaciones), que nuestras amilasas rompen. La celulosa tiene enlaces <b>β(1→4)</b>; no tenemos celulasas, así que pasa sin digerir y actúa como <b>fibra</b>. Los rumiantes la digieren gracias a microorganismos de su estómago que sí fabrican celulasa.</p>'''),
        dict(t='Experimento', enun=r'''<p>Se calientan con reactivo de Fehling dos disoluciones: una de lactosa y otra de sacarosa. Solo una da color rojo. ¿Cuál y por qué?</p>''',
             sol=r'''<p>Da positivo (precipitado rojo) la <b>lactosa</b>, porque conserva libre el –OH de un carbono anomérico y puede reducir el Cu²⁺ del reactivo. La <b>sacarosa</b> une los carbonos anoméricos de la glucosa y de la fructosa, no le queda ninguno libre y no es reductora. Si se hidroliza antes con ácido o con la enzima sacarasa, sí da positivo.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>Explica por qué los fosfolípidos forman bicapas en el agua.</p>''',
             sol=r'''<p>Son <b>anfipáticos</b>: la cabeza (fosfato) es polar y se orienta hacia el agua, y las dos colas de ácidos grasos son apolares y la evitan. La forma más estable es una doble capa con las colas hacia dentro y las cabezas hacia los dos lados acuosos. Así se forman las membranas celulares.</p>'''),
    ],
    test=[
        dict(q='La sacarosa está formada por…', o=[
            ('Glucosa y fructosa', True, 'Enlace α1→β2.'),
            ('Glucosa y galactosa', False, 'Eso es la lactosa.'),
            ('Dos glucosas', False, 'Eso es la maltosa.'),
            ('Glucosa y ribosa', False, 'No.')]),
        dict(q='¿Qué polisacárido es la reserva de los animales?', o=[
            ('Glucógeno', True, 'En hígado y músculo.'),
            ('Almidón', False, 'Reserva vegetal.'),
            ('Celulosa', False, 'Estructural vegetal.'),
            ('Quitina', False, 'Estructural en artrópodos y hongos.')]),
        dict(q='La saponificación es…', o=[
            ('La hidrólisis de un triglicérido con una base fuerte', True, 'Da glicerina y jabón.'),
            ('La unión de dos monosacáridos', False, 'Eso es el enlace glucosídico.'),
            ('La oxidación de la glucosa', False, 'No.'),
            ('La formación de la bicapa', False, 'No.')]),
        dict(q='Un ácido graso insaturado…', o=[
            ('Tiene dobles enlaces y suele ser líquido a temperatura ambiente', True, 'Como el ácido oleico.'),
            ('No tiene dobles enlaces', False, 'Ese es saturado.'),
            ('Es soluble en agua', False, 'Es un lípido.'),
            ('Forma enlaces glucosídicos', False, 'No.')]),
    ],
    trucos=['α = reserva que digerimos; β = estructura.', 'Reductor = tiene un carbono anomérico libre.', 'Anfipático = cabeza que ama el agua + colas que la odian.'],
    errores=['Decir que la sacarosa es reductora.', 'Confundir enlace éster (lípidos) con glucosídico (glúcidos).', 'Afirmar que todos los lípidos son saponificables: el colesterol no lo es.'],
    videos=[('0TUhTL8RKw4', 'Carbohidratos: características y clasificación', 'AcademiaVasquez'), ('lMngXU7RnC4', 'Lípidos: estructura, clasificación e importancia biológica', 'Date un Repaso')],
    mas=r'''<p>La <a href="https://www.aesan.gob.es/" rel="noopener" target="_blank">Agencia Española de Seguridad Alimentaria y Nutrición (AESAN)</a> explica cómo leer en las etiquetas los azúcares, las grasas y las grasas saturadas de los alimentos.</p>''',
)
