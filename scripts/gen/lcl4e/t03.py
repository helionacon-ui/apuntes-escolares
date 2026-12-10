from svgs import *
from ._fig import tabla


def figs():
    rows = [('Autoridad', 'lo dice un experto o un organismo', AC), ('Datos', 'cifras y estadísticas', C2), ('Ejemplo', 'un caso concreto', C3),
            ('Causa-efecto', 'si pasa A, ocurre B', C4), ('Analogía', 'compara con una situación parecida', C5), ('Experiencia', 'vivencia personal', C6)]
    f1 = tabla(rows, x2=130, size=12.5, label='Tipos de argumentos')
    rows2 = [('Ad hominem', 'atacar a la persona y no la idea', C4), ('Generalización', 'de un caso sacar una regla', C5),
             ('Falso dilema', 'solo dos opciones posibles', AC), ('Popularidad', 'si lo hace todo el mundo, será bueno', C2)]
    f2 = tabla(rows2, x2=135, size=12.5, label='Falacias frecuentes')
    return [('Argumentos', f1, 'Un buen texto combina varios tipos de argumentos.'),
            ('Falacias', f2, 'Parecen argumentos, pero no prueban nada: aprender a detectarlas protege de la manipulación.')]


T = dict(
    n=3, id='argumentacion', titulo='La argumentación y los medios de comunicación', bloque='Comunicación', saberes=['B4', 'B5'],
    objetivo='Reconocer la tesis y los argumentos de textos de opinión, detectar falacias, distinguir información y opinión en los medios y en las redes, y escribir un texto argumentativo propio.',
    flash=[
        'Tesis: la idea que defiende el autor. Argumentos: las razones que la apoyan.',
        'Estructura: introducción, tesis, argumentos (y contraargumentos), conclusión.',
        'Géneros informativos (noticia, reportaje) y de opinión (editorial, columna, artículo).',
        'Falacias: ad hominem, generalización, falso dilema, popularidad.',
        'Conectores de argumentación: además, sin embargo, por tanto, en primer lugar, en conclusión.',
    ],
    cero=[
        'Argumentar es dar razones para convencer.',
        'Una opinión sin razones no convence a nadie.',
        'En los medios hay textos que informan y textos que opinan: hay que saber distinguirlos.',
    ],
    fondo=[
        ('La estructura argumentativa', r'''<p>Un texto argumentativo presenta una <b>tesis</b> y la defiende con <b>argumentos</b>. Puede incluir <b>contraargumentos</b> (las razones del otro lado) para refutarlos. La conclusión resume o refuerza la tesis. Los conectores ordenan (en primer lugar), añaden (además), oponen (sin embargo), concluyen (en definitiva).</p>'''),
        ('Medios y redes', r'''<p>Los <b>géneros informativos</b> cuentan hechos de forma objetiva: la <b>noticia</b> responde a qué, quién, cuándo, dónde, cómo y por qué, con estructura de pirámide invertida. Los <b>de opinión</b> valoran: el <b>editorial</b> (opinión del periódico, sin firma), la <b>columna</b> y el <b>artículo</b> (firmados). En redes sociales, la frontera se difumina: un vídeo puede presentarse como información y ser publicidad u opinión.</p>'''),
        ('Escribir una opinión', r'''<p>1) Elige una postura clara. 2) Busca tres argumentos de tipos distintos. 3) Prevé una objeción y respóndela. 4) Ordena con conectores. 5) Revisa la ortografía y el registro. Evita insultos y generalizaciones: debilitan tu texto.</p>
<div class="box trap"><b>Cuidado</b> «Todo el mundo lo hace» no es un argumento: es la falacia de popularidad.</div>'''),
    ],
    reel='l4-t3-argumentacion', sim=('argumentos', 'Detector de argumentos', 'Lee cada fragmento y elige qué tipo de argumento o falacia es. Verás la explicación.'),
    ejemplos=[
        dict(t='Tesis y argumento', enun='«Hay que ampliar el carril bici de Cartagena: reduce la contaminación y, según el ayuntamiento, los desplazamientos en bici crecieron el último año.» Señala la tesis y los argumentos.',
             sol='<p>Tesis: ampliar el carril bici. Argumentos: causa-efecto (reduce la contaminación) y autoridad/datos (cifras del ayuntamiento).</p><p class="sol-ok">Tesis al principio; dos argumentos.</p>'),
        dict(t='Falacia', enun='«No hagas caso a lo que dice sobre el reciclaje: ni siquiera tiene carné de conducir.» ¿Qué falacia es?',
             sol='<p>Se ataca a la persona con algo que no tiene relación con el tema.</p><p class="sol-ok">Ad hominem.</p>'),
        dict(t='Géneros', enun='Un texto sin firma en la sección de opinión critica la gestión del agua. ¿Qué género es?',
             sol='<p>Opinión del propio medio, sin firma.</p><p class="sol-ok">Editorial.</p>'),
    ],
    test=[
        dict(q='La idea que defiende un texto argumentativo es…', o=[
            ('la tesis', True, 'Lo demás la apoya.'),
            ('el tema', False, 'El tema es de qué trata, no la postura.'),
            ('el argumento', False, 'Los argumentos apoyan la tesis.'),
            ('la conclusión', False, 'La conclusión la remata.')]),
        dict(q='«Mi primo suspendió con ese profesor, así que es un mal profesor» es…', o=[
            ('una generalización', True, 'De un caso saca una regla.'),
            ('un argumento de autoridad', False, 'No cita a un experto.'),
            ('un dato', False, 'No.'),
            ('una analogía', False, 'No compara.')]),
        dict(q='La noticia sigue una estructura de…', o=[
            ('pirámide invertida', True, 'Lo más importante, primero.'),
            ('introducción-nudo-desenlace', False, 'Eso es la narración.'),
            ('tesis al final', False, 'No.'),
            ('diálogo', False, 'No.')]),
        dict(q='«Sin embargo» es un conector de…', o=[
            ('oposición', True, 'Introduce un contraste.'),
            ('adición', False, 'Sería «además».'),
            ('consecuencia', False, 'Sería «por tanto».'),
            ('orden', False, 'Sería «en primer lugar».')]),
    ],
    trucos=['Busca la tesis en la primera o la última frase.', 'Pregúntate siempre: ¿esto es un hecho o una opinión?', 'Usa al menos un argumento de datos y uno de ejemplo.'],
    errores=['Confundir tema y tesis.', 'Argumentar con insultos o descalificaciones.', 'Abusar de «y» en vez de conectores precisos.'],
    videos=[('4FHMidxnQyg', 'Cómo hacer un texto argumentativo o de opinión', 'LenGuay')],
    mas=r'''<p>Organizad en clase un debate con reglas (turnos, tiempo, réplica) sobre si los móviles deben estar en el instituto. Después, cada uno escribe su artículo de opinión.</p>''',
)
