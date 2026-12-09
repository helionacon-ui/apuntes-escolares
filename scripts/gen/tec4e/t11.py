from svgs import *
from ._fig import tabla


def figs():
    rows = [('Contraseñas', 'largas, distintas en cada sitio, gestor de contraseñas', AC), ('Doble factor', 'contraseña + código o llave', C2), ('Actualizar', 'sistema y apps al día', C3),
            ('Copias', 'regla 3-2-1: 3 copias, 2 soportes, 1 fuera', C4), ('Desconfiar', 'mensajes urgentes, premios, enlaces raros', C5), ('Wifi pública', 'nada sensible sin protección', C6)]
    f1 = tabla(rows, x2=120, size=12, label='Medidas de seguridad')
    rows2 = [('Phishing', 'mensaje falso que imita a un banco o una tienda', C4), ('Malware', 'programa malicioso: virus, ransomware', C3), ('Ciberacoso', 'acoso repetido a través de la red', C5),
             ('Huella digital', 'rastro que dejan publicaciones y búsquedas', AC), ('Privacidad', 'configurar quién ve tus datos', C2), ('Bienestar', 'tiempo de pantalla y desconexión', C6)]
    f2 = tabla(rows2, x2=120, size=12, label='Riesgos e identidad digital')
    return [('Protegerse', f1, 'La mayoría de ataques aprovechan descuidos humanos, no fallos técnicos.'),
            ('Identidad digital', f2, 'Lo que publicas puede quedarse en la red años.')]


T = dict(
    n=11, id='seguridad', titulo='Seguridad, identidad y bienestar digital', bloque='Digitalización del entorno personal', saberes=['E2'],
    objetivo='Reconocer amenazas digitales frecuentes, aplicar medidas de protección de dispositivos y datos, gestionar la identidad y la huella digital, y usar la tecnología de forma saludable y respetuosa.',
    flash=[
        'Contraseña segura: larga, única por servicio, sin datos personales.',
        'Doble factor de autenticación: algo que sabes + algo que tienes.',
        'Phishing: mensajes falsos que piden datos o clics urgentes.',
        'Huella digital: todo lo que publicas deja rastro.',
        'Ante el ciberacoso: no responder, guardar pruebas y contarlo a un adulto.',
    ],
    cero=[
        'Igual que cierras la puerta de casa, hay que proteger tus cuentas.',
        'No todo lo que llega al móvil es de quien dice ser.',
        'Tu identidad en la red también eres tú.',
    ],
    fondo=[
        ('Amenazas', r'''<p>El <b>phishing</b> imita a un banco, una tienda o una red social para que pulses un enlace o des tu contraseña («tu cuenta será bloqueada hoy»). El <b>malware</b> son programas maliciosos: el <b>ransomware</b> cifra tus archivos y pide un rescate. La <b>suplantación</b> de identidad consiste en hacerse pasar por otra persona.</p>'''),
        ('Medidas de protección', r'''<p>Contraseñas <b>largas</b> (mejor una frase de varias palabras al azar), distintas en cada servicio y guardadas en un gestor. Activar el <b>doble factor</b>. Mantener el sistema y las apps <b>actualizados</b>. Hacer <b>copias de seguridad</b>. Descargar apps solo de tiendas oficiales y revisar los permisos que piden.</p>'''),
        ('Identidad, privacidad y bienestar', r'''<p>Tu <b>huella digital</b> la forman tus publicaciones, comentarios y fotos: piensa antes de publicar y configura la <b>privacidad</b>. No compartas imágenes de otras personas sin su permiso. Ante el <b>ciberacoso</b>: no contestes, guarda capturas, bloquea y cuéntaselo a un adulto de confianza o al instituto. Para el <b>bienestar digital</b>, controla el tiempo de pantalla y desconecta antes de dormir.</p>
<div class="box trap"><b>Cuidado</b> Ninguna entidad seria te pedirá la contraseña por mensaje o correo.</div>'''),
    ],
    reel='te4-t11-seguridad', sim=('clave', 'Fuerza de una contraseña', 'Elige longitud y tipos de caracteres (o una frase de palabras al azar) y calcula cuánto tardaría un ataque de fuerza bruta. No escribas contraseñas reales.'),
    ejemplos=[
        dict(t='Phishing', enun='Recibes un SMS: «Tu paquete está retenido, paga 1,99 € aquí». ¿Qué haces?',
             sol='<p>Sospechar: urgencia, pago pequeño y enlace. No pulsar; si esperas un envío, consulta en la web oficial escribiendo tú la dirección. Borrar el mensaje.</p><p class="sol-ok">Es un intento de phishing (smishing).</p>'),
        dict(t='Contraseña', enun='¿Qué es más segura, «Cartagena2010» o «nube-tortuga-faro-limón»?',
             sol='<p>La segunda: es más larga, aleatoria y no contiene datos personales ni palabras con fecha.</p><p class="sol-ok">Frase de palabras al azar.</p>'),
        dict(t='Huella', enun='Un compañero sube una foto tuya sin permiso. ¿Qué puedes hacer?',
             sol='<p>Pedirle que la retire; si no lo hace, denunciarla en la red social y contarlo a un adulto. Publicar imágenes de otros sin permiso vulnera su derecho a la propia imagen.</p><p class="sol-ok">Pedir, denunciar, avisar.</p>'),
    ],
    test=[
        dict(q='El doble factor de autenticación…', o=[
            ('añade un segundo paso, como un código en el móvil', True, 'Algo que sabes + algo que tienes.'),
            ('duplica la contraseña', False, 'No.'),
            ('es un antivirus', False, 'No.'),
            ('borra los datos', False, 'No.')]),
        dict(q='El phishing busca…', o=[
            ('engañarte para obtener tus datos', True, 'Suplanta a una entidad.'),
            ('acelerar internet', False, 'No.'),
            ('hacer copias de seguridad', False, 'No.'),
            ('actualizar el móvil', False, 'No.')]),
        dict(q='Ante el ciberacoso lo adecuado es…', o=[
            ('guardar pruebas y contárselo a un adulto', True, 'Y bloquear.'),
            ('responder con insultos', False, 'Empeora todo.'),
            ('borrar todas las pruebas', False, 'Las necesitas.'),
            ('callarlo', False, 'Pide ayuda.')]),
        dict(q='Una buena contraseña es…', o=[
            ('larga, única y sin datos personales', True, 'Mejor una frase al azar.'),
            ('tu fecha de nacimiento', False, 'Fácil de adivinar.'),
            ('la misma en todas las cuentas', False, 'Si cae una, caen todas.'),
            ('123456', False, 'De las más usadas.')]),
    ],
    trucos=['Urgencia + enlace = sospecha.', 'Una contraseña por cuenta.', 'Piensa antes de publicar.'],
    errores=['Usar la misma contraseña en todo.', 'Pulsar enlaces de mensajes inesperados.', 'Compartir fotos de otros sin permiso.'],
    videos=[('uhzV5-iFb5E', '¿Qué es el phishing?', 'INCIBE')],
    mas=r'''<p>Revisa con tu familia la configuración de privacidad de una red social o app que uséis y anotad tres cambios para mejorarla.</p>''',
)
