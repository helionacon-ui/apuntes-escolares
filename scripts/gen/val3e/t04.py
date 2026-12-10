from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('¿Quién?', ['autor', 'y fuente'], AC), ('¿Cuándo?', ['fecha', 'real'], C2), ('¿Dónde más?', ['otros', 'medios'], C3), ('¿Por qué?', ['busca', 'emocionar'], C5)],
               label='Antes de compartir, comprueba', bw=104)
    rows = [('Privacidad', 'no publiques datos, ubicación ni fotos de otros sin permiso', AC), ('Contraseñas', 'largas, distintas y sin compartir', C2),
            ('Ciberacoso', 'no reenviar, guardar pruebas, contarlo', C4), ('Huella digital', 'lo que subes queda; piensa antes', C3),
            ('Desinformación', 'contrastar con fuentes fiables', C5), ('Ayuda', 'línea 017 de INCIBE, gratuita y confidencial', C6)]
    f2 = tabla(rows, x2=130, size=12.5, label='Ciudadanía digital')
    return [('Detectar un bulo', f1, 'Los bulos suelen apelar a emociones fuertes y piden compartir rápido.'),
            ('Vivir en la red', f2, 'Lo que no harías cara a cara, tampoco en una pantalla.')]


T = dict(
    n=4, id='etica-digital', titulo='Ética digital', bloque='Autoconocimiento y autonomía moral', saberes=['A4'],
    objetivo='Usar internet de forma ética y segura: proteger la privacidad propia y ajena, reconocer y frenar el ciberacoso, detectar la desinformación y reflexionar sobre los retos de la inteligencia artificial.',
    flash=[
        'Huella digital: todo lo que publicamos deja rastro.',
        'Publicar una foto de otra persona requiere su permiso.',
        'Ciberacoso: humillar o amenazar de forma repetida por medios digitales.',
        'Bulo: información falsa difundida a propósito.',
        'IA: herramienta útil que exige transparencia y pensamiento crítico.',
    ],
    cero=[
        'El móvil es una herramienta poderosa: para lo bueno y para lo malo.',
        'Detrás de cada perfil hay una persona.',
        'Que algo sea viral no lo hace verdadero.',
    ],
    fondo=[
        ('Privacidad y huella', r'''<p>Cada publicación, «me gusta» o búsqueda forma nuestra <b>huella digital</b>, que puede ver mucha gente durante años. Conviene configurar la privacidad de las cuentas, no compartir la ubicación ni datos personales, y <b>pedir permiso</b> antes de subir fotos de otros: la imagen de una persona está protegida por la ley. En España, la edad mínima para dar el consentimiento al tratamiento de datos en redes es de 14 años.</p>'''),
        ('Ciberacoso', r'''<p>El <b>ciberacoso</b> es acoso repetido a través del móvil o internet: insultos en grupos, difundir fotos, crear perfiles falsos, excluir. Hace mucho daño porque no se acaba al salir del instituto. Si lo sufres o lo ves: no respondas con más agresión, <b>guarda pruebas</b> (capturas), bloquea y <b>cuéntalo</b> a un adulto. El testigo que no reenvía y apoya a la víctima ayuda a pararlo. La <b>línea 017</b> de INCIBE ofrece ayuda gratuita y confidencial.</p>'''),
        ('Desinformación e IA', r'''<p>Un <b>bulo</b> busca engañar: titulares alarmistas, imágenes fuera de contexto, fuentes inventadas. Antes de compartir, comprueba el autor, la fecha y si otros medios fiables lo cuentan. La <b>inteligencia artificial</b> puede generar textos, imágenes y voces muy realistas (<i>deepfakes</i>): crear un montaje sexual o humillante de otra persona es muy grave y puede ser delito. Usar la IA para aprender está bien; presentar como propio un trabajo hecho por ella, no.</p>
<div class="box trap"><b>Cuidado</b> Reenviar un contenido humillante te convierte en parte del acoso.</div>'''),
    ],
    reel='val3-t4-digital', sim=('bulo', '¿Bulo o noticia?', 'Lee cada caso y decide si es fiable, dudoso o un bulo; después lee por qué.'),
    ejemplos=[
        dict(t='Privacidad', enun='Quieres subir una foto del cumpleaños donde salen cinco amigos. ¿Qué debes hacer?',
             sol='<p>Su imagen es suya.</p><p class="sol-ok">Pedirles permiso antes; si alguno no quiere, no publicarla o recortarla.</p>'),
        dict(t='Bulo', enun='Te llega un audio: «mañana cierran todos los institutos de la Región por un virus; ¡reenvíalo!». ¿Qué haces?',
             sol='<p>Fuente, fecha, otros medios.</p><p class="sol-ok">No reenviarlo, buscar la información en la web oficial de la Consejería o en medios fiables y avisar de que puede ser falso.</p>'),
        dict(t='Ciberacoso', enun='En un grupo de clase se burlan de un compañero con memes. ¿Cómo actúas?',
             sol='<p>No ser cómplice.</p><p class="sol-ok">No reenviar ni reír, apoyar al compañero en privado, guardar capturas y contarlo al tutor.</p>'),
    ],
    test=[
        dict(q='La huella digital es…', o=[
            ('el rastro que dejamos en internet', True, 'Publicaciones, búsquedas…'),
            ('una contraseña', False, 'No.'),
            ('el lector de huellas del móvil', False, 'No.'),
            ('un virus', False, 'No.')]),
        dict(q='Ante un caso de ciberacoso, lo primero es…', o=[
            ('guardar pruebas y contarlo a un adulto', True, 'Para poder pararlo.'),
            ('responder con insultos', False, 'Empeora.'),
            ('reenviarlo para que se sepa', False, 'Aumenta el daño.'),
            ('ignorarlo siempre', False, 'No basta.')]),
        dict(q='Una señal típica de bulo es…', o=[
            ('pedir que lo compartas con urgencia', True, 'Busca difusión rápida.'),
            ('citar fuentes verificables', False, 'Es buena señal.'),
            ('tener fecha y autor', False, 'Es buena señal.'),
            ('aparecer en varios medios fiables', False, 'Es buena señal.')]),
        dict(q='Para publicar la foto de un amigo necesitas…', o=[
            ('su permiso', True, 'Su imagen está protegida.'),
            ('nada', False, 'No.'),
            ('tener más de 18 años', False, 'No es eso.'),
            ('que sea bonita', False, 'No.')]),
    ],
    trucos=['Antes de publicar: ¿lo diría en voz alta delante de todos?', 'Quién, cuándo, dónde más, por qué.', 'Testigo activo: no reenvío, apoyo, aviso.'],
    errores=['Pensar que lo privado en internet es privado para siempre.', 'Creer que reenviar no es participar.', 'Fiarse de una captura sin fuente.'],
    videos=[('gXvG53ccyJY', 'Decálogo por la ciberconvivencia positiva y contra la violencia digital', 'PantallasAmigas')],
    mas=r'''<p>Revisa la configuración de privacidad de una aplicación que uses con ayuda de tu familia: quién puede ver tus publicaciones, si comparte tu ubicación y qué datos guarda.</p>''',
)
