from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(-624, 'Tales', AC, 0), (-570, 'Pitágoras', MU, 1), (-540, 'Heráclito', C4, 2), (-515, 'Parménides', C6, 0),
              (-490, 'Empédocles', C3, 3), (-485, 'Protágoras', MU, 1), (-470, 'Sócrates', C4, 2), (-460, 'Demócrito', C5, 0)], -640, -440, w=540,
             label='Línea de tiempo aproximada de los primeros filósofos griegos (fechas de nacimiento aproximadas)')
    rows = [('Tales de Mileto', 'el arjé es el agua', AC),
            ('Anaximandro', 'el ápeiron, lo indeterminado', AC),
            ('Heráclito', 'todo fluye; el fuego y el logos', C4),
            ('Parménides', 'el ser es, el no ser no es; el cambio es apariencia', C6),
            ('Empédocles', 'cuatro elementos unidos por amor y odio', C3),
            ('Demócrito', 'átomos y vacío', C5),
            ('Pitágoras', 'el número como principio', MU)]
    f2 = tabla(rows, x2=150, size=11.5, label='Los presocráticos y su principio de la realidad')
    return [('Los primeros filósofos', f1, 'Fechas aproximadas de nacimiento: la filosofía nace en las colonias griegas de Asia Menor y del sur de Italia en el siglo VI a. C.'),
            ('¿De qué está hecho todo?', f2, 'Cada presocrático propone un arjé, un principio racional que explica la naturaleza sin recurrir a los dioses.')]


T = dict(
    n=1, id='origenes', titulo='El origen de la filosofía: presocráticos, sofistas y Sócrates', bloque='Filosofía antigua', saberes=['A1', 'D1'],
    objetivo='Explicar el paso del mito al logos, las respuestas de los presocráticos al problema del arjé y del cambio, y el giro antropológico de los sofistas y Sócrates.',
    flash=[
        'Del mito al logos: explicar la naturaleza (physis) con razones y no con relatos de dioses.',
        'Arjé: principio del que todo procede. Tales (agua), Anaximandro (ápeiron), Anaxímenes (aire), Pitágoras (número).',
        'Heráclito: todo cambia, pero con un orden (logos). Parménides: el ser es uno, inmutable; el cambio es apariencia.',
        'Pluralistas: Empédocles (4 elementos), Anaxágoras (nous), Demócrito (átomos y vacío).',
        'Sofistas (Protágoras, Gorgias): relativismo y convencionalismo. Sócrates: intelectualismo moral, ironía y mayéutica.',
    ],
    cero=[
        'Antes de la filosofía, el rayo se explicaba por la ira de Zeus. Los primeros filósofos buscaron una explicación natural y razonada.',
        'Se preguntaron de qué está hecho todo y por qué las cosas cambian. Sus respuestas parecen ingenuas, pero inventaron la forma de pensar de la ciencia.',
        'Después, en la Atenas democrática, la pregunta pasó de la naturaleza al ser humano: qué es la justicia, qué es vivir bien.',
    ],
    fondo=[
        ('Del mito al logos', r'''<p>El <b>mito</b> explica el mundo con relatos sobre dioses que actúan por voluntad propia; se transmite por tradición y no se discute. El <b>logos</b> busca causas naturales, universales y comprobables por la razón, y admite la crítica. Este paso se dio en el siglo VI a. C. en Mileto (Asia Menor) gracias a varios factores: el contacto comercial con otras culturas, la escritura alfabética, la existencia de tiempo libre y, más tarde, la organización de la <b>polis</b>, donde se discutía en público. No fue un corte brusco: los primeros filósofos aún mezclan elementos míticos.</p>'''),
        ('Los presocráticos', r'''<p>Su gran pregunta es por el <b>arjé</b> (principio) de la <b>physis</b> (naturaleza). Los <b>milesios</b> proponen un único principio material: el agua (Tales), el <b>ápeiron</b> o indeterminado (Anaximandro), el aire (Anaxímenes). Los <b>pitagóricos</b> ven en el <b>número</b> la estructura de la realidad. El problema del <b>cambio</b> enfrenta a dos autores: <b>Heráclito</b> afirma que todo fluye y que la realidad es lucha de contrarios regida por un <b>logos</b>; <b>Parménides</b> sostiene que el ser es, el no ser no es, y que por tanto el ser es único, eterno e inmóvil: el cambio que vemos es una ilusión de los sentidos y solo la razón conoce la verdad. Los <b>pluralistas</b> intentan reconciliar ambos: <b>Empédocles</b> (tierra, agua, aire y fuego unidos y separados por el amor y el odio), <b>Anaxágoras</b> (semillas ordenadas por una inteligencia, el nous) y los atomistas <b>Leucipo y Demócrito</b> (infinitos átomos indivisibles que se mueven en el vacío, un modelo mecanicista).</p>'''),
        ('Sofistas y Sócrates', r'''<p>En la Atenas del siglo V a. C., con la democracia, la palabra se vuelve poder. Los <b>sofistas</b> eran maestros de retórica que cobraban por enseñar. Defienden el <b>relativismo</b> («el hombre es la medida de todas las cosas», Protágoras), el <b>escepticismo</b> (Gorgias) y el <b>convencionalismo</b>: las leyes (nomos) son acuerdos humanos y no naturaleza (physis). <b>Sócrates</b> (470-399 a. C.) no escribió nada; lo conocemos sobre todo por Platón. Frente a los sofistas busca definiciones universales de las virtudes. Su método tiene dos partes: la <b>ironía</b> (hacer ver al otro que no sabe lo que creía saber: «solo sé que no sé nada») y la <b>mayéutica</b> (ayudarle a «dar a luz» la verdad con preguntas). Defiende el <b>intelectualismo moral</b>: quien conoce el bien, lo hace; el mal es fruto de la ignorancia. Fue condenado a muerte en 399 a. C. y aceptó la sentencia por respeto a las leyes.</p>
<div class="box trap"><b>Cuidado</b> Sócrates no es un sofista: los combate. Comparten el interés por el ser humano y la ciudad, pero Sócrates cree en verdades morales universales.</div>'''),
    ],
    reel='f-t1-origenes', sim=('presocraticos', 'Taller del arjé', 'Elige un filósofo de los orígenes y el simulador te dice su respuesta al problema del principio y del cambio, su argumento clave y con quién lo puedes relacionar en un examen.'),
    ejemplos=[
        dict(t='Compara', enun=r'''<p>Compara las posturas de Heráclito y Parménides sobre el cambio.</p>''',
             sol=r'''<p>Para <b>Heráclito</b> la realidad es cambio continuo («nadie se baña dos veces en el mismo río»), pero ese cambio sigue una ley racional, el <b>logos</b>, basada en la tensión de contrarios. Para <b>Parménides</b> el cambio es imposible: cambiar sería pasar del ser al no ser, y el no ser no puede pensarse ni existir. Por eso el ser es uno, eterno e inmóvil, y los sentidos nos engañan. Heráclito confía en lo que muestra la experiencia interpretada por la razón; Parménides opone razón y sentidos. Platón intentará unir ambas ideas con sus dos mundos.</p>'''),
        dict(t='Analiza', enun=r'''<p>Explica la frase de Protágoras «el hombre es la medida de todas las cosas» y su consecuencia moral.</p>''',
             sol=r'''<p>Significa que no hay una verdad absoluta: las cosas son como le parecen a cada persona o a cada comunidad (<b>relativismo</b>). En moral y política lleva al <b>convencionalismo</b>: lo justo es lo que cada polis acuerda en sus leyes, que pueden cambiar. Sócrates y Platón criticaron esta postura porque, si todo es relativo, no se puede decir que una ley injusta sea injusta.</p>'''),
        dict(t='Disertación', enun=r'''<p>¿Tenía razón Sócrates al decir que quien sabe lo que es el bien, lo hace? Responde con argumentos.</p>''',
             sol=r'''<p>Esquema posible. <b>Tesis</b>: el conocimiento es necesario pero no suficiente para obrar bien. <b>A favor de Sócrates</b>: muchos errores morales vienen de la ignorancia (no conocer las consecuencias de un acto) y la educación mejora la conducta. <b>En contra</b>: Aristóteles ya señaló la <b>acrasia</b> o debilidad de la voluntad: sabemos que fumar o mentir está mal y aun así lo hacemos; las emociones y los hábitos también cuentan. <b>Conclusión</b>: hay que formar a la vez el conocimiento y el carácter. Usa un ejemplo actual (el uso del móvil al volante).</p>'''),
    ],
    test=[
        dict(q='Para Parménides, el cambio…', o=[
            ('Es una apariencia de los sentidos', True, 'Solo la razón conoce el ser verdadero.'),
            ('Es la esencia de la realidad', False, 'Eso dice Heráclito.'),
            ('Se debe a los átomos', False, 'Eso es Demócrito.'),
            ('Lo causan el amor y el odio', False, 'Eso es Empédocles.')]),
        dict(q='El método socrático consta de…', o=[
            ('Ironía y mayéutica', True, 'Reconocer la ignorancia y buscar la definición.'),
            ('Duda y cogito', False, 'Eso es Descartes.'),
            ('Retórica y persuasión', False, 'Eso es lo que enseñaban los sofistas.'),
            ('Observación y experimento', False, 'No.')]),
        dict(q='El intelectualismo moral sostiene que…', o=[
            ('El que conoce el bien obra bien', True, 'El mal nace de la ignorancia.'),
            ('La moral es una convención', False, 'Eso es de los sofistas.'),
            ('La moral depende del sentimiento', False, 'Eso es Hume.'),
            ('No hay bien ni mal', False, 'No.')]),
        dict(q='¿Quién propuso como arjé el ápeiron?', o=[
            ('Anaximandro', True, 'Lo indeterminado.'),
            ('Tales', False, 'El agua.'),
            ('Anaxímenes', False, 'El aire.'),
            ('Demócrito', False, 'Átomos.')]),
    ],
    trucos=['Presocráticos: pregunta por la naturaleza. Sofistas y Sócrates: pregunta por el ser humano.', 'Parménides = razón contra sentidos: te servirá para relacionar con Platón y Descartes.', 'Relativismo (sofistas) frente a universalismo (Sócrates): clásico para disertaciones sobre la verdad.'],
    errores=['Llamar sofista a Sócrates.', 'Decir que los presocráticos son «antes de Cristo» en vez de «antes de Sócrates».', 'Confundir el logos de Heráclito con la lógica moderna.'],
    videos=[('UAPZ-wShjhs', 'Los presocráticos (más fácil de lo que piensas)', 'Titi CLB'), ('4TZI9E5rQbw', 'Sócrates (más fácil de lo que piensas)', 'Titi CLB')],
    mas=r'''<p>El teatro romano de Cartagena se construyó para representar las mismas tragedias y comedias griegas que veían los atenienses de la época de Sócrates. El <a href="https://teatroromano.cartagena.es/" rel="noopener" target="_blank">Museo del Teatro Romano de Cartagena</a> explica cómo era el teatro en el mundo antiguo.</p>''',
)
