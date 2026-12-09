from svgs import *


def figs():
    b = arrow_defs()
    b += f'<rect x="150" y="10" width="120" height="34" rx="8" fill="{AC}" opacity=".2" stroke="{AC}"/>' + txt(210, 32, 'LA LENGUA', AC, 14, bold=True)
    ramas = [('Diacrónica', 'el tiempo', 'vos → usted', C3), ('Diatópica', 'el lugar', 'seseo, -ico', C6), ('Diastrática', 'el nivel social', 'culta / vulgar', C4), ('Diafásica', 'la situación', 'formal / coloquial', C5)]
    for k, (n, q, e, c) in enumerate(ramas):
        x = 10 + k * 102
        b += line(210, 44, x + 48, 90, MU, 1.5, arrow=True)
        b += f'<rect x="{x}" y="92" width="96" height="96" rx="8" fill="{c}" opacity=".13" stroke="{c}"/>'
        b += txt(x + 48, 114, n, c, 13, bold=True) + txt(x + 48, 136, 'según', MU, 11) + txt(x + 48, 152, q, FG, 12, bold=True) + txt(x + 48, 176, e, MU, 11)
    f1 = svg(420, 200, b, 'Cuatro tipos de variedades de la lengua con un ejemplo de cada uno')
    rows = [('Fonética', 'pérdida de -s final y vocal abierta: «lo[h] niño[h]»|caída de la -d- intervocálica: «cansao»', C6),
            ('Morfología', 'diminutivo en -ico: «un poquico», «chiquica»', C3),
            ('Léxico', 'murcianismos: «acho», «pijo», «esclafar»,|«zarangollo», «bajoca»', C4),
            ('Actitud', 'son rasgos del habla, no errores;|en un examen o una carta formal, norma culta', AC)]
    b = ''
    for k, (a, t, c) in enumerate(rows):
        y = 12 + k * 52
        ls = t.split('|')
        b += f'<rect x="8" y="{y}" width="404" height="44" rx="8" fill="{c}" opacity=".1" stroke="{c}"/>' + txt(18, y + 27, a, c, 13, 'start', True)
        b += ''.join(txt(110, y + (27 if len(ls) == 1 else 19 + 15 * j), l, FG, 11.5, 'start') for j, l in enumerate(ls))
    f2 = svg(420, 220, b, 'Rasgos del español hablado en la Región de Murcia')
    return [('Tipos de variedades', f1, 'Una misma lengua cambia con el tiempo, el lugar, el grupo social y la situación de comunicación.'),
            ('El español de Murcia', f2, 'El habla murciana es una variedad meridional del español, con rasgos propios que conviven con la norma culta.')]


T = dict(
    n=1, id='variedades', titulo='El español, sus variedades y la adecuación', bloque='Las lenguas y sus hablantes', saberes=['A1', 'A2', 'B1'],
    objetivo='Explicar la situación del español en el mundo y en España, reconocer las variedades geográficas, sociales y de registro, y adecuar un texto a su situación comunicativa sin prejuicios lingüísticos.',
    flash=[
        'El español lo hablan unos 600 millones de personas; casi 500 millones como lengua materna.',
        'Lenguas de España: castellano (oficial en todo el Estado), catalán/valenciano, gallego y euskera (cooficiales en sus comunidades).',
        'Variedades: diacrónicas (tiempo), diatópicas (lugar), diastráticas (nivel social) y diafásicas (situación).',
        'Registro: formal o coloquial según la relación entre hablantes, el canal y el tema.',
        'Adecuación: que el texto se ajuste a la situación. No hay variedades «mejores»: hay usos adecuados o no.',
    ],
    cero=[
        'No hablas igual con tus amigos por WhatsApp que en una entrevista de trabajo, ni un señor de Cieza igual que una chica de Buenos Aires. Todos hablan español, pero cada uno usa una variedad.',
        'Las variedades geográficas se llaman dialectos; las sociales dependen del nivel de estudios o del grupo; las de registro, de la situación. Ninguna es incorrecta en sí misma: lo que puede fallar es usarla donde no toca.',
        'Escribir bien en el examen es, sobre todo, ser adecuado: registro formal, vocabulario preciso y estructura clara.',
    ],
    fondo=[
        ('El español en el mundo', r'''<p>El castellano nació en la Edad Media en la zona de Cantabria y Burgos, se extendió hacia el sur con la Reconquista y llegó a América a partir de 1492. Hoy es lengua oficial en 21 países y la segunda lengua materna del mundo. La RAE y la Asociación de Academias (ASALE) trabajan con una norma <b>panhispánica</b>: no hay un único modelo correcto, sino varias normas cultas.</p>
<p>En España conviven el castellano con el catalán (y su variedad valenciana), el gallego y el euskera, cooficiales en sus territorios. El bilingüismo produce interferencias en los dos sentidos.</p>'''),
        ('Variedades de la lengua', r'''<ul><li><b>Diatópicas</b> (dialectos): septentrionales y meridionales (andaluz, murciano, extremeño, canario), y el español de América (seseo, yeísmo, voseo en el Cono Sur, «ustedes» por «vosotros»).</li><li><b>Diastráticas</b>: nivel culto, medio y vulgar (vulgarismos como «haiga», «pa», «dijistes»); jergas profesionales y argot juvenil.</li><li><b>Diafásicas</b>: registro formal (léxico preciso, oraciones completas) y coloquial (expresividad, elipsis, muletillas).</li></ul>
<div class="box key"><b>Idea clave</b> Prejuicio lingüístico es pensar que un acento o un dialecto es «peor». Lo que se evalúa en un examen es la adecuación al registro formal escrito.</div>'''),
        ('Adecuación y situación comunicativa', r'''<p>Antes de escribir, piensa en emisor, receptor, canal, intención y tema. Un texto adecuado elige bien el registro, el tratamiento (tú/usted), el formato (carta, artículo, correo) y el grado de especialización.</p>
<div class="box trap"><b>Cuidado</b> En la PAU, escribir de forma coloquial («o sea», «flipar», «súper») resta puntos de adecuación aunque las ideas sean buenas.</div>'''),
    ],
    reel='l-t1-variedades', sim=('registro', 'Cambia el registro', 'Elige una situación y mueve el control de formalidad: verás el mismo mensaje reescrito y los rasgos que cambian.'),
    ejemplos=[
        dict(t='Identificar la variedad', enun=r'Clasifica: a) «Acho, ¿ande vas?»; b) «Vosotros habéis llegado» frente a «Ustedes llegaron»; c) «Haiga paciencia»; d) «Le ruego que me disculpe».',
             sol=r'''<p>a) Diatópica (habla murciana) y coloquial. b) Diatópica: España frente a América (y Canarias, parte de Andalucía). c) Diastrática: vulgarismo. d) Diafásica: registro formal.</p><p class="sol-ok">Fíjate en qué cambia: lugar, nivel o situación.</p>'''),
        dict(t='Hacer adecuado un mensaje', enun=r'Reescribe para enviarlo a la secretaría del instituto: «Hola!! q me tenéis q dar el certificado ya xfa q lo necesito pa la beca».',
             sol=r'''<p>Saludo y tratamiento formal, petición cortés, motivo y cierre:</p><p class="sol-ok">«Buenos días: les escribo para solicitar el certificado de notas, que necesito presentar con la solicitud de la beca. Muchas gracias por su atención. Un saludo».</p>'''),
        dict(t='Razonar sin prejuicios', enun=r'Un compañero dice: «Los murcianos hablan mal porque se comen las eses». Responde en tres líneas.',
             sol=r'''<p>La aspiración o pérdida de la -s final es un rasgo de las hablas meridionales, compartido con Andalucía, Canarias y buena parte de América. No es un error, sino una variedad con sus propias reglas; lo que sí hay que cuidar es el registro en contextos formales.</p><p class="sol-ok">Distingue variedad dialectal de incorrección.</p>'''),
    ],
    test=[
        dict(q='«Ustedes» en lugar de «vosotros» en Canarias es una variedad…', o=[
            ('Diatópica', True, 'Depende del lugar.'),
            ('Diastrática', False, 'No depende del nivel social.'),
            ('Diafásica', False, 'No depende de la situación.'),
            ('Vulgar', False, 'Es la norma culta de allí.')]),
        dict(q='«Le escribo para comunicarle que…» pertenece al registro…', o=[
            ('Formal', True, 'Tratamiento de usted y fórmula fija.'),
            ('Coloquial', False, 'Sería «te escribo para decirte».'),
            ('Vulgar', False, 'No hay errores.'),
            ('Dialectal', False, 'Es general.')]),
        dict(q='Las lenguas cooficiales de España son…', o=[
            ('Catalán/valenciano, gallego y euskera', True, 'Junto al castellano, oficial en todo el Estado.'),
            ('Solo el catalán', False, 'Hay más.'),
            ('Andaluz y murciano', False, 'Son dialectos del castellano.'),
            ('Bable y aragonés', False, 'Están protegidos, pero no son cooficiales.')]),
        dict(q='Un texto adecuado es el que…', o=[
            ('Se ajusta a la situación comunicativa', True, 'Registro, receptor e intención.'),
            ('Usa palabras difíciles', False, 'No siempre es lo adecuado.'),
            ('No tiene faltas', False, 'Eso es corrección.'),
            ('Es largo', False, 'La extensión no lo garantiza.')]),
    ],
    trucos=['Antes de escribir, responde: ¿quién lo lee?, ¿para qué?, ¿en qué formato?', 'En el examen: registro formal, tercera persona o primera del plural en los análisis.', 'Para clasificar una variedad pregúntate qué la hace cambiar.'],
    errores=['Confundir dialecto con vulgarismo.', 'Llamar «lenguas» a los dialectos del castellano o al revés.', 'Escribir en el examen como en un mensaje de móvil.'],
    videos=[('pdBbOoDegc8', 'Variedades diacrónicas, diastráticas, diatópicas y diafásicas', 'El don de la palabra'),
            ('JqXsLWhBSF0', 'Variedades diatópicas, diafásicas y diastráticas', 'Mamen, la profe de Lengua')],
    mas=r'''<p>El Instituto Cervantes publica cada año el informe <a href="https://cvc.cervantes.es/lengua/anuario/" rel="noopener" target="_blank">«El español en el mundo»</a> con datos de hablantes y estudiantes. El diccionario de la RAE recoge murcianismos como «bajoca» o «zarangollo»: búscalos en el <a href="https://dle.rae.es/" rel="noopener" target="_blank">DLE</a>.</p>''',
)
