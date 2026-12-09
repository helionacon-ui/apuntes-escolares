from svgs import *
from ._fig import tabla


def figs():
    W, H = 440, 220
    b = arrow_defs()
    b += f'<circle cx="{W/2}" cy="110" r="40" fill="{AC}" opacity=".15"/>' + txt(W / 2, 106, 'YO', AC, 15, 'middle', True) + txt(W / 2, 124, 'perspectiva', FG, 10, 'middle')
    b += f'<circle cx="{W/2}" cy="110" r="92" fill="none" stroke="{C4}" stroke-width="2" stroke-dasharray="5 4"/>'
    b += txt(14, 22, 'CIRCUNSTANCIA', C4, 13, 'start', True)
    for t, x, y in (('cuerpo', 92, 70), ('sociedad', 350, 70), ('paisaje', 92, 170), ('historia', 350, 170)):
        b += txt(x, y, t, MU, 11, 'middle')
    b += txt(W / 2, 214, '«Yo soy yo y mi circunstancia, y si no la salvo a ella no me salvo yo»', C6, 10.5, 'middle', True)
    f1 = svg(W, H, b, 'El yo y su circunstancia en el raciovitalismo de Ortega y Gasset')
    rows = [('Labor', 'mantener la vida: comer, repetir', MU),
            ('Trabajo', 'fabricar un mundo duradero de cosas', C4),
            ('Acción', 'actuar y hablar entre iguales: política', AC),
            ('Totalitarismo', 'terror e ideología destruyen la pluralidad', C5),
            ('Banalidad del mal', 'el mal hecho por no pensar', C6)]
    f2 = tabla(rows, x2=150, size=11.5, label='Conceptos clave de Hannah Arendt')
    return [('Yo y circunstancia', f1, 'La razón vital: pensar desde la vida concreta de cada persona en su tiempo y lugar.'),
            ('Arendt: la condición humana', f2, 'Para Arendt la acción política, entre personas distintas, es lo más propiamente humano.')]


T = dict(
    n=11, id='ortega-arendt', titulo='Ortega y Gasset y Hannah Arendt: razón vital y política', bloque='Filosofía contemporánea', saberes=['C3', 'D1'],
    objetivo='Explicar el raciovitalismo y el perspectivismo de Ortega y Gasset y su análisis de la sociedad de masas, y las ideas de Hannah Arendt sobre la acción, el totalitarismo y la banalidad del mal.',
    flash=[
        'Ortega: la vida es la realidad radical. «Yo soy yo y mi circunstancia».',
        'Perspectivismo: cada sujeto ve la realidad desde un punto de vista; la verdad es la suma de perspectivas.',
        'Raciovitalismo: superar el racionalismo (razón sin vida) y el vitalismo (vida sin razón) con la razón vital e histórica.',
        'La rebelión de las masas: el hombre-masa frente a la minoría selecta (exigente consigo misma).',
        'Arendt: labor, trabajo y acción; pluralidad; los orígenes del totalitarismo; la banalidad del mal (Eichmann).',
    ],
    cero=[
        'Ortega fue el filósofo español más influyente del siglo XX. Quiso que la filosofía partiera de algo que todos tenemos: nuestra propia vida.',
        'La vida no se elige en abstracto: estamos en un cuerpo, un país, una época, y tenemos que decidir qué hacer con ello.',
        'Hannah Arendt, judía alemana exiliada, se preguntó cómo personas normales pudieron colaborar con el horror nazi.',
    ],
    fondo=[
        ('Ortega y Gasset', r'''<p>José Ortega y Gasset (1883-1955), madrileño, catedrático de Metafísica, fundó la <i>Revista de Occidente</i> y participó en la vida política de la Segunda República; vivió exiliado durante la guerra civil. Obras: <i>Meditaciones del Quijote</i> (1914), <i>El tema de nuestro tiempo</i> (1923), <i>La rebelión de las masas</i> (1930), <i>Historia como sistema</i> (1935). Su <b>perspectivismo</b> sostiene que la realidad solo se ofrece desde puntos de vista; cada perspectiva es verdadera pero parcial, y no hay un punto de vista «desde ninguna parte». Critica el <b>racionalismo</b>, que ignora la vida, y el <b>vitalismo</b> irracional; propone la <b>razón vital</b>. La <b>vida</b> es la realidad radical, en la que aparecen todas las demás: es un quehacer, un <b>proyecto</b>; estamos obligados a decidir lo que vamos a ser. La vida transcurre en una <b>circunstancia</b> (cuerpo, sociedad, época) que hay que «salvar», es decir, comprender y asumir. Como el ser humano «no tiene naturaleza, sino historia», la razón vital es también <b>razón histórica</b>; cada generación tiene su tarea. En <i>La rebelión de las masas</i> describe al <b>hombre-masa</b>, que no se exige nada y quiere imponer su vulgaridad, frente a la <b>minoría selecta</b>, que se exige más a sí misma.</p>'''),
        ('Hannah Arendt', r'''<p>Hannah Arendt (1906-1975), alemana de origen judío, alumna de Heidegger y Jaspers, huyó del nazismo y vivió en Estados Unidos. Obras: <i>Los orígenes del totalitarismo</i> (1951), <i>La condición humana</i> (1958), <i>Eichmann en Jerusalén</i> (1963). Distingue tres actividades: la <b>labor</b> (mantener la vida biológica), el <b>trabajo</b> (fabricar objetos duraderos) y la <b>acción</b> (actuar y hablar con otros en el espacio público). La acción se basa en la <b>pluralidad</b>: somos iguales y a la vez únicos, y con cada nacimiento puede empezar algo nuevo (natalidad). El <b>totalitarismo</b> (nazismo, estalinismo) es una forma nueva de dominación que, mediante la ideología y el terror, aísla a las personas, destruye el espacio público y convierte a los seres humanos en superfluos. Al cubrir el juicio a Adolf Eichmann, organizador de las deportaciones, habló de la <b>banalidad del mal</b>: Eichmann no era un monstruo, sino un funcionario que no pensaba en lo que hacía. Pensar, juzgar por uno mismo, es una responsabilidad política.</p>'''),
        ('Cómo usarlos en el examen', r'''<p>Ortega es muy útil para relacionar con Nietzsche (vitalismo, perspectivismo), con Descartes (crítica al racionalismo que olvida la vida) y con Kant (la razón no es pura, sino histórica). Arendt se relaciona con Aristóteles (el ser humano como animal político con lenguaje), con Platón (crítica a reducir la política a técnica de expertos) y con Marx (ella separa trabajo y acción). Sus obras siguen protegidas por derechos de autor: en esta guía las explicamos con nuestras palabras; usa los fragmentos de la antología oficial.</p>
<div class="box trap"><b>Cuidado</b> Banalidad del mal no significa que el mal sea poco grave, sino que lo pueden cometer personas corrientes que renuncian a pensar.</div>'''),
    ],
    reel='f-t11-ortega', sim=('perspectivas', 'Juego de perspectivas', 'Mira un mismo lugar (el puerto de Cartagena) desde varios puntos de vista: cada uno ve algo distinto y ninguno ve todo. El simulador suma las perspectivas como propone Ortega.'),
    ejemplos=[
        dict(t='Analiza', enun=r'''<p>Explica «yo soy yo y mi circunstancia».</p>''',
             sol=r'''<p>El primer «yo» es la persona completa; el segundo, el sujeto que decide. La <b>circunstancia</b> es todo lo que rodea al yo: su cuerpo, su familia, su época, su país. No elegimos la circunstancia, pero sí qué hacemos con ella. «Salvarla» significa comprenderla y darle sentido, porque solo así el yo se realiza. Es una crítica al idealismo (que separa el yo del mundo) y al realismo (que olvida al sujeto).</p>'''),
        dict(t='Relaciona', enun=r'''<p>Relaciona el perspectivismo de Ortega con Nietzsche.</p>''',
             sol=r'''<p>Ambos niegan una verdad absoluta vista desde fuera. Para <b>Nietzsche</b> el perspectivismo lleva a desconfiar de la verdad: «no hay hechos, solo interpretaciones». Para <b>Ortega</b> cada perspectiva capta una parte real, y la verdad completa se construye sumándolas: no es relativismo, sino una verdad plural. Ortega pone la razón al servicio de la vida; Nietzsche desconfía más de la razón.</p>'''),
        dict(t='Disertación', enun=r'''<p>¿Somos responsables de lo que hacemos cuando obedecemos órdenes?</p>''',
             sol=r'''<p>Esquema: <b>Arendt</b>: sí; Eichmann obedecía, pero su incapacidad de pensar no le exime. La obediencia no es una excusa en política adulta. <b>Kant</b>: la autonomía exige actuar por una ley que yo me doy. <b>Contraargumento</b>: las presiones y el miedo reducen la libertad. <b>Ejemplos</b>: acoso en grupo en el instituto, difundir un vídeo humillante porque «todos lo hacen». <b>Conclusión</b>: la responsabilidad puede graduarse, pero no desaparece.</p>'''),
    ],
    test=[
        dict(q='Para Ortega, la realidad radical es…', o=[
            ('La vida', True, 'En ella aparecen todas las demás realidades.'),
            ('La materia', False, 'No.'),
            ('Dios', False, 'No.'),
            ('El pensamiento', False, 'Eso sería racionalismo.')]),
        dict(q='El perspectivismo sostiene que…', o=[
            ('La verdad se alcanza sumando perspectivas', True, 'Cada una es parcial.'),
            ('Toda opinión vale igual', False, 'No es relativismo.'),
            ('Solo una perspectiva es correcta', False, 'No.'),
            ('No hay realidad', False, 'No.')]),
        dict(q='Para Arendt, la acción es…', o=[
            ('Actuar y hablar con otros en el espacio público', True, 'Basada en la pluralidad.'),
            ('Producir objetos', False, 'Eso es trabajo.'),
            ('Mantener la vida biológica', False, 'Eso es labor.'),
            ('Obedecer al Estado', False, 'No.')]),
        dict(q='La «banalidad del mal» se refiere a…', o=[
            ('El mal cometido por personas corrientes que no piensan', True, 'Caso Eichmann.'),
            ('Que el mal no es grave', False, 'No.'),
            ('El mal físico', False, 'No.'),
            ('El pecado original', False, 'Agustín.')]),
    ],
    trucos=['Ortega: vida, circunstancia, perspectiva, proyecto, razón vital e histórica.', 'Arendt: pluralidad, acción, totalitarismo, banalidad del mal.', 'Para disertaciones sobre redes sociales: hombre-masa (Ortega) y pensar por uno mismo (Arendt).'],
    errores=['Confundir el perspectivismo de Ortega con relativismo.', 'Decir que Arendt justificó a Eichmann.', 'Citar textos largos de autores con derechos sin estar en la antología.'],
    videos=[('4IWAqJ0cNPM', 'Ortega y Gasset (más fácil de lo que piensas)', 'Titi CLB'), ('1ijaGYA8n-M', 'Hannah Arendt y la banalidad del mal', 'El Picalibro')],
    mas=r'''<p>La <a href="https://www.ortegaygasset.edu/" rel="noopener" target="_blank">Fundación Ortega-Marañón</a> conserva su legado. Para Arendt, puedes ver la película <i>Hannah Arendt</i> (2012), sobre el juicio a Eichmann.</p>''',
)
