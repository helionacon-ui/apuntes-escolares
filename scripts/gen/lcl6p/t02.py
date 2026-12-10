from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Preparar', ['tema, guion', 'y apoyo visual'], AC), ('Ensayar', ['en voz alta', 'y con reloj'], C2), ('Exponer', ['mirar al público', 'voz clara'], C4), ('Preguntas', ['escuchar', 'y responder'], C6)],
               label='Pasos de una exposición oral', bw=110, gap=24, h=80, size=14)
    rows = [('Escuchar', 'mirar a quien habla, no interrumpir', AC), ('Pedir turno', 'levantar la mano o esperar', C2), ('Opinar', '«Yo pienso que… porque…»', C3), ('Respetar', 'criticar ideas, no personas', C4), ('Moderador', 'da los turnos y controla el tiempo', C5)]
    f2 = tabla(rows, x2=120, size=14, label='Normas del debate')
    return [('De la idea al público', f1, 'Un buen guion tiene introducción, desarrollo y conclusión.'),
            ('Debatir con respeto', f2, 'En un debate no se trata de ganar, sino de dar buenas razones y escuchar las de los demás.')]


T = dict(
    n=2, id='hablar-escuchar', titulo='Hablar y escuchar', bloque='Comunicación', saberes=['B2'],
    objetivo='Preparar y hacer una exposición oral breve con un guion, participar en conversaciones y debates respetando los turnos y practicar la escucha activa.',
    flash=[
        'Exposición: introducción, desarrollo, conclusión.',
        'Escucha activa: mirar, atender, preguntar.',
        'Debate: opinión + razón + ejemplo.',
        'Voz clara, ritmo tranquilo y mirada al público.',
        'Lenguaje respetuoso: sin insultos ni burlas.',
    ],
    cero=[
        'Contar a tu clase cómo fue una excursión a Calblanque es una exposición oral.',
        'Decidir entre todos adónde ir de excursión puede ser un debate.',
        'Escuchar también se aprende.',
    ],
    fondo=[
        ('La exposición oral', r'''<p>Para hablar en público sobre un tema:</p>
<ol><li><b>Elige y busca</b> información sobre el tema.</li><li>Haz un <b>guion</b> con las ideas en orden: introducción (de qué vas a hablar), desarrollo (las ideas) y conclusión (resumen final).</li><li>Prepara un <b>apoyo visual</b>: un mural, fotos o diapositivas con pocas palabras.</li><li><b>Ensaya</b> en voz alta y controla el tiempo.</li></ol>
<div class="box key"><b>Idea clave</b> El guion son palabras clave, no un texto para leer.</div>'''),
        ('Cómo hablar', r'''<ul><li>Voz alta y clara, sin correr.</li><li>Mira al público, no al suelo.</li><li>Usa gestos naturales.</li><li>Evita muletillas como «o sea», «pues» o «y eso».</li></ul>
<p>Si te pones nervioso, respira despacio: a todo el mundo le pasa.</p>'''),
        ('La escucha activa', r'''<p>Escuchar no es solo oír. Escucha activamente quien mira a quien habla, no interrumpe, hace preguntas para entender mejor y puede resumir lo que ha oído.</p>'''),
        ('El debate', r'''<p>En un <b>debate</b>, varias personas dan su opinión sobre un tema. Un <b>moderador</b> da los turnos de palabra. Para opinar bien: di tu idea, explica <b>por qué</b> y pon un <b>ejemplo</b>.</p>
<p>Ejemplo: «Creo que el patio debería tener más árboles <b>porque</b> en junio hace mucho calor. <b>Por ejemplo</b>, ayer no había ni una sombra».</p>
<div class="box trap"><b>Cuidado</b> Se critican las ideas, nunca a las personas.</div>'''),
    ],
    reel='l6p-t2-hablar', sim=('exposicion', 'Planifica tu exposición', 'Elige un tema y cuántos minutos tienes. Verás un guion con el tiempo de cada parte y cuántas palabras puedes decir.'),
    ejemplos=[
        dict(t='Guion', enun='Haz un guion para hablar dos minutos sobre el Mar Menor.',
             sol='<p>Introducción: qué es y dónde está. Desarrollo: su fauna, sus problemas, cómo cuidarlo. Conclusión: por qué es importante.</p><p class="sol-ok">Tres partes con palabras clave.</p>'),
        dict(t='Opinar', enun='Completa la opinión con una razón: «Creo que deberíamos leer más en clase…».',
             sol='<p>Añade «porque» y una razón.</p><p class="sol-ok">«…porque leer nos ayuda a escribir mejor y a aprender palabras nuevas».</p>'),
        dict(t='Respeto', enun='Cambia por una frase respetuosa: «Eso que dices es una tontería».',
             sol='<p>Critica la idea, no a la persona.</p><p class="sol-ok">«No estoy de acuerdo, porque…».</p>'),
    ],
    test=[
        dict(q='La conclusión de una exposición sirve para…', o=[
            ('resumir lo más importante', True, 'Cierra la exposición.'),
            ('presentar el tema', False, 'Eso es la introducción.'),
            ('contar un chiste', False, 'No es su función.'),
            ('leer el guion entero', False, 'No.')]),
        dict(q='En un debate, el moderador…', o=[
            ('reparte los turnos de palabra', True, 'Organiza la conversación.'),
            ('gana siempre', False, 'No compite.'),
            ('decide quién tiene razón', False, 'No.'),
            ('no habla nunca', False, 'Sí habla para organizar.')]),
        dict(q='¿Qué es una muletilla?', o=[
            ('una palabra que se repite sin necesidad', True, 'Como «o sea» o «pues».'),
            ('una idea importante', False, 'No.'),
            ('un apoyo visual', False, 'No.'),
            ('un tipo de debate', False, 'No.')]),
        dict(q='Escuchar activamente es…', o=[
            ('atender, mirar y preguntar para entender', True, 'Así se escucha bien.'),
            ('esperar tu turno pensando en otra cosa', False, 'Eso es no escuchar.'),
            ('interrumpir para corregir', False, 'No.'),
            ('oír música mientras otros hablan', False, 'No.')]),
    ],
    trucos=['Ensaya delante de alguien de tu familia.', 'Cuenta: se habla a unas 120 palabras por minuto.'],
    errores=['Leer el guion sin mirar al público.', 'Hablar muy deprisa por los nervios.', 'Interrumpir en un debate.'],
    videos=[('y8gc0I75J3U', 'Técnicas para hablar en público', 'Teacher Kerly Pabón')],
    mas=r'''<p>Graba con permiso tu exposición y escúchala: descubrirás tus muletillas. En ESO harás exposiciones más largas y debates con argumentos y contraargumentos.</p>''',
)
