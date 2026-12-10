from svgs import *
from ._fig import eje, tabla


def figs():
    ev = [(1954, 'rock and roll', AC, 0), (1963, 'pop británico', C2, 1), (1969, 'rock progresivo y hard rock', C3, 2), (1973, 'hip hop (Nueva York)', C4, 3),
          (1977, 'punk y disco', C5, 0), (1985, 'house y techno', C6, 1), (1991, 'grunge, rap', MU, 2), (2004, 'reguetón global', C4, 3), (2015, 'música en streaming', AC, 0)]
    f1 = eje(ev, 1950, 2025, w=560, label='Músicas populares urbanas')
    rows = [('Rock', 'guitarra eléctrica, bajo, batería; 4/4 con acento en 2 y 4', AC), ('Pop', 'canciones breves y pegadizas, estrofa-estribillo', C2), ('Hip hop', 'rap (rimas habladas) sobre bases y samples', C3),
            ('Electrónica', 'sintetizadores, cajas de ritmos, DJ', C4), ('Reguetón', 'ritmo dembow, origen en Puerto Rico y Panamá', C5), ('Indie', 'producción independiente de las grandes discográficas', C6)]
    f2 = tabla(rows, x2=110, size=12, label='Estilos y rasgos')
    return [('Cronología', f1, 'Fechas orientativas del momento de auge de cada estilo.'),
            ('Estilos', f2, 'Cada estilo nace en un contexto social y tecnológico concreto.')]


T = dict(
    n=8, id='pop', titulo='Rock, pop, electrónica y hip hop', bloque='Músicas populares urbanas', saberes=['A3'],
    objetivo='Situar en el tiempo los grandes estilos de la música popular desde los años cincuenta, reconocer sus rasgos y relacionarlos con los cambios sociales y tecnológicos.',
    flash=[
        'Años cincuenta: rock and roll, del blues y el country.',
        'Años sesenta: pop británico y rock; los grupos componen sus canciones.',
        'Años setenta: hard rock, punk, disco y nacimiento del hip hop.',
        'Años ochenta: videoclip, sintetizadores, house y techno.',
        'Siglo XXI: reguetón, trap, streaming y producción en casa.',
    ],
    cero=[
        'La música que escuchas hoy viene de una larga cadena de estilos.',
        'Cada generación inventa su sonido con la tecnología de su época.',
        'Las letras reflejan preocupaciones de los jóvenes de cada momento.',
    ],
    fondo=[
        ('Del rock and roll al rock', r'''<p>A mediados de los <b>cincuenta</b>, el <b>rock and roll</b> mezcla blues eléctrico y country, con la guitarra eléctrica como protagonista y una juventud que busca su propia música. En los <b>sesenta</b>, los grupos británicos y estadounidenses convierten el pop y el rock en fenómenos mundiales y experimentan en el estudio. En los <b>setenta</b> aparecen el hard rock, el rock progresivo y, como reacción a ellos, el <b>punk</b>: canciones cortas, rápidas y hechas por uno mismo.</p>'''),
        ('Música de baile y electrónica', r'''<p>La <b>música disco</b> llena las pistas en los setenta. En los <b>ochenta</b>, los sintetizadores y las cajas de ritmos dan lugar al <b>house</b> (Chicago) y al <b>techno</b> (Detroit). El <b>videoclip</b> cambia la forma de promocionar canciones. La figura del <b>DJ</b> pasa a ser creadora.</p>'''),
        ('Hip hop y música actual', r'''<p>El <b>hip hop</b> nace hacia 1973 en el Bronx (Nueva York) como cultura con cuatro elementos: DJ, rap, breakdance y grafiti. El rap usa <b>rimas</b> habladas sobre <b>bases</b> hechas con fragmentos de otras grabaciones (<b>samples</b>). En el siglo XXI se extienden el <b>reguetón</b> y el <b>trap</b>, y el <b>streaming</b> cambia cómo se escucha y se gana dinero con la música.</p>
<div class="box trap"><b>Cuidado</b> Usar un sample de otra canción sin permiso vulnera los derechos de autor.</div>'''),
    ],
    reel='mu4-t8-pop', sim=('bpm', 'Tempo y estilos', 'Toca siguiendo el pulso de una canción (o elige un tempo) y descubre qué estilos suelen moverse a esa velocidad.'),
    ejemplos=[
        dict(t='Contexto', enun='¿Por qué el punk surge a finales de los setenta?',
             sol='<p>Como reacción contra un rock cada vez más largo y técnico, y como expresión de jóvenes con paro y descontento: canciones cortas, sencillas y con mensaje directo.</p><p class="sol-ok">Reacción musical y social.</p>'),
        dict(t='Tecnología', enun='Relaciona: caja de ritmos, guitarra eléctrica, sampler, streaming.',
             sol='<p>Guitarra eléctrica → rock and roll. Caja de ritmos → house y techno. Sampler → hip hop. Streaming → música del siglo XXI.</p><p class="sol-ok">Cada tecnología, un estilo.</p>'),
        dict(t='Tempo', enun='Una canción va a 125 ppm con bombo en cada pulso. ¿Qué estilo electrónico puede ser?',
             sol='<p>House o techno: suelen estar entre 120 y 135 ppm con el bombo en cada tiempo («four on the floor»).</p><p class="sol-ok">House/techno.</p>'),
    ],
    test=[
        dict(q='El rock and roll surge a mediados de los…', o=[
            ('años cincuenta', True, 'Blues + country.'),
            ('años treinta', False, 'Era del swing.'),
            ('años ochenta', False, 'No.'),
            ('años noventa', False, 'No.')]),
        dict(q='El hip hop nació en…', o=[
            ('el Bronx, Nueva York', True, 'Hacia 1973.'),
            ('Liverpool', False, 'No.'),
            ('Detroit', False, 'Techno.'),
            ('Kingston', False, 'Reggae.')]),
        dict(q='Un sample es…', o=[
            ('un fragmento de grabación reutilizado', True, 'Base del hip hop.'),
            ('un tipo de guitarra', False, 'No.'),
            ('una letra rimada', False, 'Eso el rap.'),
            ('un baile', False, 'No.')]),
        dict(q='El house y el techno se asocian a…', o=[
            ('sintetizadores y cajas de ritmos', True, 'Años ochenta.'),
            ('orquestas sinfónicas', False, 'No.'),
            ('guitarras acústicas', False, 'No.'),
            ('el canto gregoriano', False, 'No.')]),
    ],
    trucos=['Una década, un sonido.', 'Tecnología nueva → estilo nuevo.', 'Hip hop: DJ, rap, baile y grafiti.'],
    errores=['Pensar que el rock nació en el Reino Unido.', 'Confundir rap (técnica) con hip hop (cultura).', 'Usar samples sin permiso.'],
    videos=[('4Xm_jzEVMPc', 'Rock & roll: historia y evolución en 3 minutos', 'Fraduba')],
    mas=r'''<p>Haz una lista de reproducción con una canción por década desde los cincuenta y explica qué cambia en el sonido.</p>''',
)
