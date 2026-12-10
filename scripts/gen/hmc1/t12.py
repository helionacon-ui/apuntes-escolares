from svgs import *
from ._fig import tabla


def figs():
    rows = [('Desigualdad', 'Norte-Sur y dentro de cada país', C5), ('Migraciones', 'refugiados, pateras, integración', AC), ('Clima', 'Acuerdo de París (2015)', C6),
            ('Conflictos', 'Ucrania, Oriente Próximo, Sahel', C4), ('Desinformación', 'bulos, redes, inteligencia artificial', C3), ('Igualdad', 'brecha de género, violencia machista', C2)]
    f1 = tabla(rows, x2=140, size=13, label='Grandes retos del mundo actual')
    rows = [('Fuente primaria', 'documento de la época', AC), ('Fuente secundaria', 'estudio posterior', C2), ('Causalidad', 'causas largas, cortas y detonante', C3),
            ('Memoria democrática', 'reconocer a las víctimas', C4), ('Agenda 2030', '17 Objetivos de Desarrollo Sostenible', C6)]
    f2 = tabla(rows, x2=160, size=13, label='Herramientas para pensar históricamente')
    return [('Retos', f1, 'Problemas globales que exigen soluciones globales.'),
            ('Pensar la historia', f2, 'La historia ayuda a entender el presente y a actuar en él.')]


T = dict(
    n=12, id='retos', titulo='Retos del mundo actual y compromiso cívico', bloque='Retos del mundo actual', saberes=['B1', 'B2', 'C1'],
    objetivo='Analizar los grandes retos del presente (desigualdad, migraciones, cambio climático, conflictos, desinformación e igualdad) con perspectiva histórica y compromiso democrático.',
    flash=[
        'Agenda 2030 (ONU, 2015): 17 Objetivos de Desarrollo Sostenible.',
        'Acuerdo de París (2015): limitar el calentamiento global.',
        'Migraciones: económicas, por conflictos o climáticas; derecho de asilo.',
        'Desinformación: contrastar fuentes es una habilidad del historiador.',
        'Memoria democrática: reconocer a las víctimas y defender los derechos humanos.',
    ],
    cero=[
        'Los problemas de hoy tienen raíces históricas.',
        'El Mar Menor, las pateras en la costa murciana o la sequía son retos cercanos.',
        'Como ciudadanos podemos informarnos y participar.',
    ],
    fondo=[
        ('Desigualdad y desarrollo', r'''<p>Persisten grandes diferencias entre países ricos y pobres, herederas en parte del colonialismo y de un comercio desigual, y también dentro de cada país. La ONU aprobó en 2015 la <b>Agenda 2030</b> con 17 Objetivos de Desarrollo Sostenible: fin de la pobreza, educación de calidad, igualdad de género, acción por el clima…</p>'''),
        ('Migraciones', r'''<p>Las personas migran por motivos económicos, por guerras y persecuciones (refugiados, protegidos por el derecho de asilo) o por el clima. España pasó de país de emigrantes (a Argelia, América o Europa en los años sesenta) a país de inmigración. La Región de Murcia, con una agricultura intensiva, recibe mucha población extranjera. La llegada de embarcaciones a la costa es un reto humanitario.</p>'''),
        ('Sostenibilidad y conflictos', r'''<p>El <b>cambio climático</b> causado por las emisiones de gases de efecto invernadero exige transformar la energía y el consumo (Acuerdo de París, 2015). En la Región, la degradación del <b>Mar Menor</b> muestra los riesgos de un modelo intensivo. Continúan guerras como la de Ucrania (2022) y conflictos en Oriente Próximo y África, con millones de desplazados.</p>'''),
        ('Ciudadanía y memoria', r'''<p>La <b>desinformación</b> en redes se combate con el método del historiador: ¿quién lo dice, cuándo, con qué pruebas, qué dicen otras fuentes? La <b>igualdad de género</b> avanza pero persisten brechas salariales y violencia machista. La <b>memoria democrática</b> consiste en conocer y reconocer a las víctimas de guerras y dictaduras para que no se repitan.</p>
<div class="box trap"><b>Cuidado</b> En un ensayo sobre un reto actual, apoya tus opiniones en datos de fuentes fiables (ONU, INE, Eurostat) y cita su origen.</div>'''),
    ],
    reel='hm1-t12-retos', sim=('retos', 'Detective de fuentes', 'Analiza titulares y documentos: decide si son fuente primaria o secundaria, si son fiables y qué objetivo de la Agenda 2030 afectan.'),
    ejemplos=[
        dict(t='Fuentes', enun='Una noticia viral dice que «la ONU prohibirá comer carne en 2030». ¿Cómo lo comprobarías?',
             sol=r'''<p class="sol-ok">Buscar la fuente original (web de la ONU), contrastar con medios fiables y verificadores; desconfiar si no hay documento.</p>'''),
        dict(t='Raíces históricas', enun='Relaciona las fronteras de África con un conflicto actual.',
             sol=r'''<p class="sol-ok">Las fronteras coloniales trazadas en Berlín (1884-1885) dividieron pueblos y agruparon otros rivales, fuente de tensiones actuales.</p>'''),
        dict(t='ODS', enun='¿Con qué Objetivo de Desarrollo Sostenible se relaciona la recuperación del Mar Menor?',
             sol=r'''<p class="sol-ok">Con el ODS 14 (vida submarina) y el 6 (agua limpia), además del 13 (acción por el clima).</p>'''),
    ],
    test=[
        dict(q='La Agenda 2030 tiene…', o=[('17 objetivos', True, 'ODS.'), ('10 objetivos', False, 'No.'), ('5 objetivos', False, 'No.'), ('30 objetivos', False, 'No.')]),
        dict(q='El Acuerdo de París trata sobre…', o=[('el cambio climático', True, '2015.'), ('la paz en Europa', False, 'No.'), ('el comercio', False, 'No.'), ('la OTAN', False, 'No.')]),
        dict(q='Una persona que huye de una guerra y pide protección es…', o=[('refugiada (solicitante de asilo)', True, 'Derecho de asilo.'), ('turista', False, 'No.'), ('emigrante económica', False, 'Otro motivo.'), ('expatriada', False, 'No.')]),
        dict(q='La memoria democrática busca…', o=[('reconocer a las víctimas y evitar que se repita la violencia', True, 'Derechos humanos.'), ('olvidar el pasado', False, 'No.'), ('glorificar guerras', False, 'No.'), ('cambiar fechas', False, 'No.')]),
    ],
    trucos=['Busca la raíz histórica de cada problema.', 'Cita fuentes fiables.', 'Une lo global con un ejemplo de la Región.'],
    errores=['Opinar sin datos.', 'Confundir migrante económico y refugiado.', 'Compartir noticias sin verificar.'],
    videos=[('MCKH5xk8X-g', 'Los Objetivos de Desarrollo Sostenible: qué son y cómo alcanzarlos', 'UNESCO en español')],
    mas=r'''<p>Elige un ODS y busca qué hace tu ayuntamiento o tu instituto para cumplirlo.</p>''',
)
