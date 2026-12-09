from svgs import *


def figs():
    arg = [('Autoridad', 'según la OMS…', C4), ('Datos', 'el 70 % de…', C3), ('Ejemplo', 'como pasó en Lorca…', C6), ('Causa–efecto', 'si…, entonces…', AC), ('Analogía', 'igual que…', C5), ('Experiencia', 'todos hemos…', C2), ('Ético', 'es injusto que…', C4), ('Refutación', 'se dice que…, pero…', C3)]
    b = ''
    for k, (n, e, c) in enumerate(arg):
        x, y = 10 + (k % 2) * 205, 10 + (k // 2) * 50
        b += f'<rect x="{x}" y="{y}" width="198" height="42" rx="8" fill="{c}" opacity=".12" stroke="{c}"/>' + txt(x + 10, y + 18, n, c, 13, 'start', True) + txt(x + 10, y + 35, e, FG, 11.5, 'start')
    f1 = svg(420, 215, b, 'Ocho tipos de argumentos con un ejemplo de cada uno')
    b = arrow_defs()
    partes = [('Introducción', 'presenta el tema y la tesis (2–3 líneas)', C6), ('Argumento 1', 'idea + dato o ejemplo', AC), ('Argumento 2', 'idea + autoridad o causa', AC), ('Contraargumento', 'reconoce la otra postura y la rebate', C3), ('Conclusión', 'reafirma la tesis y propone', C4)]
    for k, (n, t, c) in enumerate(partes):
        y = 8 + k * 44
        b += f'<rect x="10" y="{y}" width="130" height="36" rx="8" fill="{c}" opacity=".8"/>' + txt(75, y + 23, n, '#fff', 12.5, bold=True) + txt(150, y + 23, t, FG, 12, 'start')
    f2 = svg(420, 230, b, 'Esquema de un texto argumentativo de opinión de unas 200 palabras')
    return [('Tipos de argumentos', f1, 'Variar los argumentos hace más convincente un texto: combina un dato, una autoridad y un ejemplo cercano.'),
            ('Plantilla de opinión', f2, 'Cinco bloques bastan para una opinión de 150–200 palabras con buena estructura.')]


T = dict(
    n=3, id='argumentacion', titulo='La argumentación: analizar y escribir textos de opinión', bloque='Comunicación', saberes=['B4', 'B5', 'B1'],
    objetivo='Identificar la tesis, los tipos de argumentos y la intención de un texto argumentativo, reconocer falacias y redactar un texto de opinión de unas 200 palabras bien estructurado.',
    flash=[
        'Tesis: la opinión que se defiende. Argumentos: las razones que la apoyan.',
        'Tipos: autoridad, datos, ejemplo, causa-efecto, analogía, experiencia, ético, refutación.',
        'Falacias: ataque personal (ad hominem), generalización, falso dilema, «todo el mundo lo hace».',
        'Géneros periodísticos de opinión: editorial, artículo, columna, carta al director.',
        'Tu opinión: introducción con tesis, 2–3 argumentos, contraargumento y conclusión. Registro formal.',
    ],
    cero=[
        'Argumentar es intentar convencer con razones. Lo hacemos cuando pedimos que nos dejen salir o cuando un periodista defiende una idea en su columna.',
        'En el examen tendrás que hacer dos cosas: descubrir cómo argumenta el autor del texto y escribir tú un texto de opinión sobre el mismo tema.',
        'Una buena opinión no es la más contundente, sino la mejor razonada: con datos, ejemplos y reconociendo lo que piensa quien no está de acuerdo.',
    ],
    fondo=[
        ('Analizar la argumentación', r'''<p>Localiza la tesis y clasifica los argumentos. Observa también la <b>intención</b> (convencer, criticar, alertar) y los recursos de la <b>modalización</b>: adjetivos valorativos, preguntas retóricas, ironía, verbos de opinión, primera persona del plural inclusiva («si queremos…»).</p>'''),
        ('Falacias', r'''<ul><li><b>Ad hominem</b>: atacar a la persona en vez de a la idea.</li><li><b>Generalización apresurada</b>: sacar una regla de un caso.</li><li><b>Falso dilema</b>: solo dos opciones cuando hay más.</li><li><b>Ad populum</b>: es verdad porque mucha gente lo piensa.</li></ul>'''),
        ('Escribir tu opinión', r'''<p>Planifica dos minutos: tesis en una frase, tres razones, un contraargumento. Escribe en párrafos, con conectores variados (además, por otra parte, sin embargo, en definitiva) y cierra con una propuesta.</p>
<div class="box trap"><b>Cuidado</b> No repitas el texto: aporta argumentos propios. Y nada de «yo pienso que» repetido en cada línea.</div>'''),
    ],
    reel='l-t3-argumentos', sim=('argumentos', 'Detector de argumentos', 'Lee cada fragmento y elige qué tipo de argumento o falacia es: el simulador te explica la respuesta y cuenta tus aciertos.'),
    ejemplos=[
        dict(t='Clasificar argumentos', enun=r'En el texto del Mar Menor (tema 2): a) «la ciencia lleva tiempo señalando qué hay que hacer»; b) «miles de peces muertos en la orilla de Lo Pagán»; c) «se suele decir que el problema es demasiado complejo. Sin embargo…».',
             sol=r'''<p>a) Argumento de autoridad (la comunidad científica). b) Ejemplo o hecho concreto. c) Refutación: presenta una idea contraria para rebatirla.</p>'''),
        dict(t='Detectar una falacia', enun=r'«No hagas caso a esa propuesta de carril bici: la ha hecho un concejal que ni siquiera tiene bicicleta».',
             sol=r'''<p class="sol-ok">Falacia ad hominem: descalifica a la persona y no discute la propuesta.</p>'''),
        dict(t='Texto de opinión', enun=r'Escribe unas 150 palabras sobre si debería prohibirse el móvil en los institutos.',
             sol=r'''<p class="sol-ok">El móvil se ha convertido en una prolongación de nuestra mano, pero eso no significa que deba entrar en el aula. En mi opinión, su uso en clase debería limitarse a actividades guiadas por el profesorado.</p><p>En primer lugar, numerosos estudios relacionan las notificaciones constantes con la pérdida de atención. Además, los recreos sin pantallas favorecen la conversación y reducen el ciberacoso, como se ha observado en los centros que ya aplican esta norma.</p><p>Es cierto que el móvil puede ser una herramienta de aprendizaje; sin embargo, para eso bastan los ordenadores del centro o un uso puntual y controlado.</p><p>En definitiva, no se trata de demonizar la tecnología, sino de recuperar el aula como un espacio de concentración. Aprender a desconectar también es aprender.</p>'''),
    ],
    test=[
        dict(q='«Según la Academia Estadounidense de Medicina del Sueño, los adolescentes deberían dormir entre 8 y 10 horas» es un argumento de…', o=[
            ('Autoridad y datos', True, 'Cita a una institución y aporta una cifra.'),
            ('Experiencia', False, 'No es vivencia personal.'),
            ('Analogía', False, 'No compara.'),
            ('Ad hominem', False, 'Eso es una falacia.')]),
        dict(q='«O estás con nosotros o contra nosotros» es…', o=[
            ('Un falso dilema', True, 'Reduce todo a dos opciones.'),
            ('Un argumento de autoridad', False, 'No cita a nadie.'),
            ('Una analogía', False, 'No compara.'),
            ('Una refutación', False, 'No rebate.')]),
        dict(q='El género periodístico que expresa la opinión del propio periódico es…', o=[
            ('El editorial', True, 'No va firmado.'),
            ('La columna', False, 'Es de un autor.'),
            ('La crónica', False, 'Mezcla información e interpretación.'),
            ('La noticia', False, 'Es informativa.')]),
        dict(q='En tu texto de opinión, el contraargumento sirve para…', o=[
            ('Mostrar que conoces la otra postura y rebatirla', True, 'Refuerza tu tesis.'),
            ('Cambiar de opinión', False, 'No.'),
            ('Rellenar espacio', False, 'No.'),
            ('Cerrar el texto', False, 'Eso es la conclusión.')]),
    ],
    trucos=['Tesis en la primera frase y repetida con otras palabras al final.', 'Un dato, una autoridad y un ejemplo cercano: tres argumentos distintos.', 'Deja una línea en blanco entre párrafos para que se vea la estructura.'],
    errores=['Contar el texto en lugar de opinar.', 'Usar registro coloquial.', 'Conclusión que solo repite «por eso pienso lo que he dicho».'],
    videos=[('dmyHstt3Fsw', 'La argumentación: tipos de texto', 'LenGuay'),
            ('4FHMidxnQyg', 'Cómo hacer un texto argumentativo o de opinión', 'LenGuay')],
    mas=r'''<p>La Fundación del Español Urgente (<a href="https://www.fundeu.es/" rel="noopener" target="_blank">FundéuRAE</a>) resuelve cada día dudas sobre el uso de palabras en los medios: es un buen recurso para revisar tus textos.</p>''',
)
