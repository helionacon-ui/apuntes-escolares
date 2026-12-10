from svgs import *
from ._fig import tabla


def figs():
    rows = [('Castellano', 'oficial en todo el Estado', AC), ('Catalán / valenciano', 'cooficial en Cataluña, C. Valenciana, Baleares', C2),
            ('Gallego', 'cooficial en Galicia', C3), ('Euskera', 'cooficial en el País Vasco y zona de Navarra', C4),
            ('Aranés', 'cooficial en Cataluña (Val d\'Aran)', C5), ('Otras', 'asturleonés, aragonés: protegidas, no oficiales en todo su territorio', C6)]
    f1 = tabla(rows, x2=160, size=12, label='Las lenguas de España')
    rows2 = [('Geográficas', 'dialectos: andaluz, canario, murciano…', AC), ('Sociales', 'según nivel de estudios, edad, profesión', C2),
             ('Situacionales', 'registro formal o coloquial según la situación', C3), ('Murciano', 'seseo en zonas, «-ico», pérdida de -s final, léxico propio', C4)]
    f2 = tabla(rows2, x2=130, size=12, label='Variedades de la lengua')
    return [('Lenguas de España', f1, 'España es un Estado plurilingüe: varias lenguas conviven y algunas son cooficiales en sus comunidades.'),
            ('Variedades', f2, 'Nadie habla «sin acento»: todos usamos una variedad geográfica, social y situacional.')]


T = dict(
    n=1, id='variedades', titulo='Lenguas de España y variedades del español', bloque='Las lenguas y sus hablantes', saberes=['A1', 'A2', 'B1'],
    objetivo='Conocer la realidad plurilingüe de España y del español en el mundo, reconocer las variedades geográficas, sociales y situacionales y adecuar el registro a cada situación sin prejuicios.',
    flash=[
        'Lenguas cooficiales: catalán (valenciano), gallego, euskera y aranés, junto al castellano.',
        'El español lo hablan unos 600 millones de personas; es oficial en una veintena de países.',
        'Variedades: geográficas (dialectos), sociales (nivel) y situacionales (registros).',
        'El habla murciana: diminutivo -ico, aspiración o pérdida de -s final, léxico del panocho.',
        'Ningún dialecto es mejor que otro: los prejuicios lingüísticos discriminan a las personas.',
    ],
    cero=[
        'En España se hablan varias lenguas, no solo el castellano.',
        'Y el castellano se habla de muchas formas según el lugar, la persona y la situación.',
        'Hablar bien es adaptarse a cada situación, no imitar un único acento.',
    ],
    fondo=[
        ('Un país plurilingüe', r'''<p>La Constitución de 1978 establece el castellano como lengua oficial del Estado y permite que otras lenguas sean cooficiales en sus comunidades: catalán (llamado valenciano en la Comunidad Valenciana), gallego, euskera y aranés. Otras, como el asturleonés y el aragonés, tienen protección pero no la misma oficialidad. Cuando dos lenguas conviven hay <b>bilingüismo</b>; si una tiene más prestigio y se usa en ámbitos formales mientras la otra queda para lo familiar, se habla de <b>diglosia</b>.</p>'''),
        ('El español en el mundo', r'''<p>El español es la segunda lengua materna más hablada del mundo, con hablantes en América, España, Guinea Ecuatorial y Estados Unidos, donde viven decenas de millones de hispanohablantes. Las variedades americanas comparten rasgos con las del sur de España: seseo, aspiración de la -s, uso de «ustedes» por «vosotros»; muchas usan el voseo («vos tenés»).</p>'''),
        ('Variedades y registros', r'''<p>Las <b>variedades geográficas</b> son los dialectos: en el norte se distingue s y z; en Andalucía, Canarias y parte de Murcia se sesea o cecea. El <b>habla murciana</b> es una variedad meridional con rasgos como el diminutivo <i>-ico</i> («chiquico»), la aspiración o pérdida de la -s final que abre la vocal, y un léxico propio (el <b>panocho</b> de la huerta: «acho», «bajoca» por judía verde, «zagal» por muchacho). Las <b>variedades sociales</b> dependen del nivel cultural; las <b>situacionales</b> o <b>registros</b>, de la situación: no escribes igual a un amigo por mensaje que a la dirección del instituto.</p>
<div class="box trap"><b>Cuidado</b> Un rasgo dialectal no es un error: «adecuado» depende de la situación, no del lugar de origen.</div>'''),
    ],
    reel='l4-t1-variedades', sim=('registro', 'Cambia el registro', 'Elige una situación y compara cuatro formas de decir lo mismo, del registro más coloquial al más formal.'),
    ejemplos=[
        dict(t='Adecuación', enun='Reescribe en registro formal: «Acho, que mañana no puedo ir al examen, que tengo médico».',
             sol='<p>Se cambian el vocativo coloquial, la repetición de «que» y se añade una fórmula de cortesía.</p><p class="sol-ok">«Le informo de que mañana no podré asistir al examen porque tengo una cita médica. Le ruego que me indique cómo recuperarlo».</p>'),
        dict(t='Rasgos', enun='Identifica el rasgo del habla murciana en «Mira qué zagalico más majo».',
             sol='<p>«Zagal» (muchacho) es léxico propio de la zona y <i>-ico</i> es el diminutivo característico.</p><p class="sol-ok">Léxico dialectal y diminutivo -ico.</p>'),
        dict(t='Prejuicio', enun='Explica por qué es un prejuicio decir «los andaluces hablan mal».',
             sol='<p>El andaluz es una variedad con normas propias, tan válida como cualquier otra; lo que importa es la adecuación a la situación.</p><p class="sol-ok">Confunde variedad con incorrección y discrimina a los hablantes.</p>'),
    ],
    test=[
        dict(q='¿Qué lengua es cooficial en Galicia?', o=[
            ('El gallego', True, 'Junto al castellano.'),
            ('El euskera', False, 'Es del País Vasco y Navarra.'),
            ('El asturleonés', False, 'No es cooficial.'),
            ('El aranés', False, 'Es del Val d\'Aran.')]),
        dict(q='Cambiar de registro según la situación es una variedad…', o=[
            ('situacional', True, 'Registro formal o coloquial.'),
            ('geográfica', False, 'Esa depende del lugar.'),
            ('social', False, 'Esa depende del nivel sociocultural.'),
            ('histórica', False, 'No.')]),
        dict(q='El diminutivo típico del habla murciana es…', o=[
            ('-ico', True, '«Chiquico», «ratico».'),
            ('-ín', False, 'Es asturiano.'),
            ('-iño', False, 'Es gallego.'),
            ('-uco', False, 'Es cántabro.')]),
        dict(q='Si una lengua se reserva para lo familiar y otra para lo formal, hay…', o=[
            ('diglosia', True, 'Desequilibrio de prestigio.'),
            ('bilingüismo equilibrado', False, 'Sería un uso igualado.'),
            ('seseo', False, 'Es un rasgo fonético.'),
            ('voseo', False, 'Es un uso del pronombre vos.')]),
    ],
    trucos=['Antes de escribir, pregúntate: ¿a quién?, ¿para qué?, ¿en qué canal?', 'Lee en voz alta tu texto formal: si suena a WhatsApp, revísalo.', 'Distingue rasgo dialectal de vulgarismo.'],
    errores=['Confundir dialecto con lengua «mal hablada».', 'Usar el registro coloquial en un examen.', 'Pensar que el castellano de un lugar es «el correcto».'],
    videos=[('pdBbOoDegc8', 'Variedades diacrónicas, diastráticas, diatópicas y diafásicas', 'El don de la palabra')],
    mas=r'''<p>Graba a tus abuelos o vecinos contando cómo se dicen ciertas cosas en la huerta o en el campo (aperos, comidas, juegos) y haz un pequeño glosario del habla de tu pueblo o barrio.</p>''',
)
