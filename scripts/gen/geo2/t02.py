from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 470, 250
    b = arrow_defs()
    # perfil esquemático N-S: Cantábrica - Submeseta N - S. Central - Submeseta S - S. Morena - Guadalquivir - Béticas
    pts = [(10, 200), (40, 90), (70, 120), (100, 140), (160, 135), (185, 70), (210, 135), (280, 150), (310, 120), (330, 160), (390, 205), (420, 120), (440, 80), (460, 200)]
    d = 'M' + ' L'.join(f'{x},{y}' for x, y in pts) + ' L460,210 L10,210 Z'
    b += f'<path d="{d}" fill="{C4}" opacity=".18" stroke="{C4}" stroke-width="2"/>'
    labs = [(40, 82, 'Cantábrica'), (130, 128, 'Submeseta norte'), (185, 62, 'S. Central'), (245, 140, 'Submeseta sur'), (310, 112, 'S. Morena'), (385, 198, 'Guadalquivir'), (432, 72, 'Béticas')]
    for x, y, t in labs:
        b += txt(x, y, t, FG, 10, 'middle', True)
    b += line(10, 210, 460, 210, FG, 1.2) + txt(12, 228, 'N', MU, 11, 'start', True) + txt(458, 228, 'S', MU, 11, 'end', True)
    b += txt(235, 240, 'Perfil esquemático norte-sur de la Península (sin escala)', MU, 10.5, 'middle')
    f1 = svg(W, H, b, 'Perfil esquemático del relieve peninsular')
    rows = [('Silíceo', 'granito y pizarra · oeste peninsular', AC), ('Calizo', '«Z» invertida · relieve kárstico', C4), ('Arcilloso', 'depresiones · cárcavas, badlands', C5),
            ('Volcánico', 'Canarias, Campo de Cartagena', C3)]
    f2 = tabla(rows, x2=110, size=12, label='Tipos de roquedo')
    return [('Del Cantábrico a las Béticas', f1, 'La Meseta, en el centro, está rodeada y dividida por montañas; las depresiones del Ebro y del Guadalquivir separan los sistemas exteriores.'),
            ('Las tres Españas del roquedo', f2, 'El tipo de roca condiciona las formas: berrocales en el granito, cañones y torcas en la caliza, cárcavas en la arcilla.')]


T = dict(
    n=2, id='relieve', titulo='El relieve: unidades, roquedo y formación', bloque='La sostenibilidad del medio físico', saberes=['B1'],
    objetivo='Explicar los rasgos del relieve español, su formación geológica, las unidades morfoestructurales y los tipos de roquedo, e identificarlos en mapas y perfiles, con atención especial al relieve murciano.',
    flash=[
        'Rasgos: altitud media elevada, disposición periférica de las montañas en torno a la Meseta, costas poco recortadas.',
        'Formación: zócalo de la orogenia herciniana (Paleozoico); en el Terciario la orogenia alpina levanta Pirineos y Béticas y rejuvenece el zócalo; el Cuaternario modela con glaciares y ríos.',
        'Unidades: Meseta (submesetas norte y sur, Sistema Central, Montes de Toledo); rebordes (Galaico-Leonés, Cantábrica, Ibérico, Sierra Morena); exteriores (Pirineos, Béticas, Costero-Catalana); depresiones (Ebro, Guadalquivir).',
        'Roquedo: silíceo (oeste), calizo (en forma de «Z» invertida), arcilloso (depresiones) y volcánico (Canarias).',
        'Murcia: dentro de las Cordilleras Béticas; sierras (Espuña, Carrascoy), valles y depresiones (Guadalentín, Vega del Segura) y llanura litoral (Campo de Cartagena).',
    ],
    cero=[
        'El relieve son las formas de la superficie: montañas, llanuras, valles y costas.',
        'Las montañas actuales se formaron cuando unas placas empujaron a otras hace millones de años.',
        'Después, el agua, el hielo y el viento las fueron desgastando.',
    ],
    fondo=[
        ('Rasgos generales', r'''<p>La Península es un territorio <b>macizo</b> (costas rectilíneas, poco recortadas), de <b>altitud media elevada</b> (en torno a 650 m, de las mayores de Europa) por la gran extensión de la <b>Meseta</b>, y con una disposición <b>periférica</b> de las montañas, que dificulta la llegada de la influencia marítima al interior. El pico más alto de España es el <b>Teide</b> (3 715 m, en Tenerife) y el de la Península, el <b>Mulhacén</b> (3 479 m, Sierra Nevada).</p>'''),
        ('Historia geológica', r'''<p>En la era <b>Primaria</b> (Paleozoico), la <b>orogenia herciniana</b> formó cordilleras que la erosión arrasó hasta dejar un <b>zócalo</b> o macizo antiguo: el Macizo Hespérico, base de la Meseta. En la <b>Secundaria</b> (Mesozoico) hubo una etapa de calma: el mar cubrió parte del territorio y depositó sedimentos calizos. En la <b>Terciaria</b> (Cenozoico), la <b>orogenia alpina</b> plegó los sedimentos de las fosas y levantó los <b>Pirineos</b> y las <b>Béticas</b>; el zócalo, rígido, se fracturó: unos bloques se elevaron (Sistema Central) y otros se hundieron. Se formaron las depresiones del Ebro y del Guadalquivir, que se rellenaron de sedimentos. En la <b>Cuaternaria</b>, el <b>glaciarismo</b> de montaña (circos, valles en U) y los ríos (terrazas) dieron los últimos retoques. Canarias es de origen <b>volcánico</b>.</p>'''),
        ('Unidades morfoestructurales', r'''<p><b>La Meseta</b>: zócalo antiguo inclinado hacia el oeste y dividido por el <b>Sistema Central</b> en submeseta norte (más alta) y sur, donde se alzan los <b>Montes de Toledo</b>. <b>Rebordes de la Meseta</b>: <b>Macizo Galaico-Leonés</b>, <b>Cordillera Cantábrica</b>, <b>Sistema Ibérico</b> y <b>Sierra Morena</b>. <b>Depresiones exteriores</b>: <b>Ebro</b> (triangular, entre Pirineos, Ibérico y Costero-Catalana) y <b>Guadalquivir</b> (abierta al Atlántico). <b>Cordilleras exteriores</b>: <b>Pirineos</b>, <b>Cordillera Costero-Catalana</b> y <b>Cordilleras Béticas</b> (Subbética y Penibética, con Sierra Nevada; depresión intrabética entre ambas). <b>Baleares</b> continúa las Béticas; <b>Canarias</b> es volcánica (Teide, Timanfaya).</p>'''),
        ('Roquedo y relieve murciano', r'''<p>El <b>roquedo silíceo</b> (granito, pizarra, cuarcita) domina en el oeste: da berrocales, tors y lanchas. El <b>calizo</b> forma una «Z» invertida (Pirineos, Ibérico, Béticas): disolución por el agua, <b>relieve kárstico</b> (lapiaces, dolinas, cuevas, cañones). El <b>arcilloso</b> ocupa las depresiones y cuencas sedimentarias: <b>cárcavas</b> o badlands, como las de los Barrancos de Gebas (entre Alhama y Librilla), y relieves horizontales (páramos, campiñas, cerros testigo). La <b>Región de Murcia</b> pertenece a las <b>Béticas</b>: sierras calizas (Espuña, Moratalla), depresiones rellenas de sedimentos (Vega del Segura, valle del Guadalentín), y una llanura litoral, el <b>Campo de Cartagena</b>, con restos volcánicos como el Carmolí o las islas del Mar Menor.</p>
<div class="box trap"><b>Cuidado</b> La Meseta no es una llanura perfecta: es un zócalo elevado con páramos, campiñas y montañas interiores.</div>'''),
    ],
    reel='g-t2-relieve', sim=('relieve', 'Explorador de unidades del relieve', 'Elige una unidad del relieve y consulta su localización, su origen, su roquedo y un ejemplo de paisaje.'),
    ejemplos=[
        dict(t='Perfil', enun=r'''<p>Describe un perfil topográfico norte-sur de la Península desde el Cantábrico hasta el Mediterráneo andaluz.</p>''',
             sol=r'''<p>Desde la costa sube bruscamente la <b>Cordillera Cantábrica</b>; baja a la <b>submeseta norte</b> (unos 800 m), se eleva en el <b>Sistema Central</b>, desciende a la <b>submeseta sur</b> (algo más baja), sube en el borde de <b>Sierra Morena</b> y cae a la <b>depresión del Guadalquivir</b>, casi al nivel del mar. Finalmente se levantan las <b>Béticas</b> (Sierra Nevada) antes de bajar al Mediterráneo. Explica que es un relieve periférico: montañas rodeando y dividiendo la Meseta.</p>'''),
        dict(t='Origen', enun=r'''<p>Explica por qué el Sistema Central y las Béticas tienen orígenes diferentes aunque ambos se relacionan con la orogenia alpina.</p>''',
             sol=r'''<p>Las <b>Béticas</b> son una cordillera <b>de plegamiento alpino</b>: se formaron al plegarse los sedimentos acumulados en una fosa marina. El <b>Sistema Central</b> es un bloque del <b>zócalo herciniano</b> (rocas antiguas y rígidas) que, al recibir el empuje alpino, se <b>fracturó</b> y se elevó (horst), mientras otros bloques se hundían (fosas del Tajo y del Duero).</p>'''),
        dict(t='Roquedo', enun=r'''<p>Relaciona cada paisaje con su roquedo: cañón de Almadenes, que excava el Segura entre Calasparra y Cieza; berrocal de La Pedriza (Madrid); Barrancos de Gebas.</p>''',
             sol=r'''<p>Cañón de Almadenes: <b>calizo</b> (el río encaja en la roca caliza). La Pedriza: <b>silíceo</b> (granito, formas redondeadas por la meteorización). Barrancos de Gebas: <b>arcilloso</b> (margas) (rocas blandas que las lluvias torrenciales erosionan con facilidad).</p>'''),
    ],
    test=[
        dict(q='La Meseta tiene su origen en…', o=[
            ('Un zócalo de la orogenia herciniana', True, 'Macizo antiguo arrasado.'),
            ('La orogenia alpina', False, 'Esta la fracturó, pero no la creó.'),
            ('Volcanes', False, 'Eso es Canarias.'),
            ('Sedimentos cuaternarios', False, 'No.')]),
        dict(q='¿Qué unidad es una depresión exterior?', o=[
            ('Depresión del Guadalquivir', True, 'Entre Sierra Morena y las Béticas.'),
            ('Submeseta sur', False, 'Es parte de la Meseta.'),
            ('Sistema Ibérico', False, 'Es un reborde.'),
            ('Montes de Toledo', False, 'Son interiores.')]),
        dict(q='Las dolinas y las cuevas son típicas del roquedo…', o=[
            ('Calizo', True, 'Disolución kárstica.'),
            ('Silíceo', False, 'No.'),
            ('Arcilloso', False, 'Ahí, cárcavas.'),
            ('Volcánico', False, 'No.')]),
        dict(q='La Región de Murcia se sitúa en…', o=[
            ('Las Cordilleras Béticas', True, 'Sierras y depresiones béticas.'),
            ('La Meseta', False, 'No.'),
            ('El Sistema Ibérico', False, 'No.'),
            ('Sierra Morena', False, 'No.')]),
    ],
    trucos=['Orden del perfil N-S: Cantábrica, submeseta N, S. Central, submeseta S, S. Morena, Guadalquivir, Béticas.', 'Herciniano = antiguo y rígido (se rompe); alpino = joven y plegado.', 'Roquedo: silíceo al oeste, calizo en «Z», arcilla en las depresiones.'],
    errores=['Decir que el Teide es el pico más alto de la Península: está en Tenerife.', 'Poner los Pirineos como reborde de la Meseta: son cordillera exterior.', 'Confundir cárcava (arcilla) con lapiaz (caliza).'],
    videos=[('GmYMPpPyMLw', 'Curso Geografía de España. Unidades morfoestructurales', 'Carlos Mata')],
    mas=r'''<p>En el <a href="https://www.ign.es/" rel="noopener" target="_blank">Instituto Geográfico Nacional</a> hay mapas del relieve y un atlas nacional. Busca el mapa físico de la Región de Murcia e identifica Sierra Espuña, la Vega del Segura y el Campo de Cartagena.</p>''',
)
