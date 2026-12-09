from svgs import *
from ._fig import tabla


def figs():
    b = ''
    pistas = [('Bombo', '1000000010000000', AC), ('Caja', '0000100000001000', C4), ('Charles', '1010101010101010', C2)]
    for j, (n, p, c) in enumerate(pistas):
        y = 18 + j * 34
        b += txt(12, y + 18, n, FG, 12, 'start', True)
        for k, ch in enumerate(p):
            b += f'<rect x="{80 + k * 20}" y="{y}" width="17" height="26" rx="3" fill="{c if ch == "1" else "none"}" fill-opacity=".75" stroke="{c if k % 4 == 0 else MU}" stroke-width="{1.6 if k % 4 == 0 else .8}"/>'
    for k in range(4):
        b += txt(88 + k * 80, 130, f'tiempo {k + 1}', MU, 10.5, 'start')
    f1 = svg(410, 140, b, 'Ritmo básico de rock en 16 pasos')
    rows = [('Músicas del mundo', 'gamelán, tambores africanos, sitar…', AC), ('Improvisar', 'crear en el momento con reglas: escala, pulso, turnos', C2),
            ('Derechos de autor', 'protegen al compositor y al intérprete', C3), ('Licencias abiertas', 'Creative Commons: usar citando según condiciones', C4),
            ('Profesiones', 'intérprete, compositor, técnico, docente', C5), ('Festivales', 'La Mar de Músicas, Jazz San Javier', C6)]
    f2 = tabla(rows, x2=150, size=12, label='Crear y compartir música')
    return [('Secuencia rítmica', f1, 'Bombo en los tiempos 1 y 3, caja en 2 y 4, charles en corcheas.'),
            ('Crear y compartir', f2, 'La creatividad musical se alimenta de músicas de todo el mundo.')]


T = dict(
    n=12, id='crear', titulo='Crear música: improvisación, músicas del mundo y derechos', bloque='Interpretación y creación', saberes=['B2', 'A5', 'C2'],
    objetivo='Crear e improvisar piezas sencillas en grupo, conocer músicas de distintas culturas y entender cómo funcionan los derechos de autor, las licencias y las profesiones de la música.',
    flash=[
        'Crear: partir de un ritmo, una escala y una forma.',
        'Improvisar con reglas: pulso común, escala pentatónica, turnos.',
        'Músicas del mundo: cada cultura organiza ritmo, escala y timbre a su manera.',
        'Derechos de autor: usar música ajena requiere permiso o licencia.',
        'Profesiones: interpretación, composición, sonido, producción, docencia.',
    ],
    cero=[
        'Todo el mundo puede inventar música, aunque no sepa leer partituras.',
        'Escuchar músicas de otros lugares abre ideas nuevas.',
        'Quien crea música tiene derechos sobre ella.',
    ],
    fondo=[
        ('Crear e improvisar', r'''<p>Para componer una pieza sencilla: elige un <b>ritmo base</b> (por ejemplo, el del simulador), una <b>escala</b> (la pentatónica evita choques), una <b>forma</b> (ABA o estrofa-estribillo) y reparte papeles en el grupo. Para <b>improvisar</b>, acordad el pulso, la escala y los turnos; quien no improvisa acompaña con un <b>ostinato</b>. Escuchar a los demás es tan importante como tocar.</p>'''),
        ('Músicas del mundo', r'''<p>Cada cultura organiza la música de un modo propio: el <b>gamelán</b> de Indonesia, con metalófonos y gongs; los <b>tambores</b> de África occidental, con polirritmias; la música de la <b>India</b>, con ragas y talas; los ritmos <b>afrocubanos</b>, base de la salsa. El festival <b>La Mar de Músicas</b> de Cartagena trae cada verano artistas de todo el mundo.</p>'''),
        ('Derechos y profesiones', r'''<p>Las obras musicales están protegidas por la <b>propiedad intelectual</b>: usar una canción en un vídeo público requiere permiso o una licencia. Hay música con licencias <b>Creative Commons</b> o de dominio público que se puede usar respetando sus condiciones. La música ofrece muchas <b>profesiones</b>: intérprete, compositor, técnico de sonido, productor, profesor, musicoterapeuta o gestor cultural.</p>
<div class="box trap"><b>Cuidado</b> Que una canción esté en internet no significa que puedas usarla libremente en tus vídeos.</div>'''),
    ],
    reel='mu4-t12-crear', sim=('secuenciador', 'Secuenciador de ritmos', 'Activa o desactiva casillas para crear tu ritmo de 16 pasos con bombo, caja, charles y palmas, y escúchalo en bucle.'),
    ejemplos=[
        dict(t='Ritmo', enun='Escribe un ritmo de 16 pasos con bombo en los tiempos 1 y 3 y palmas en 2 y 4.',
             sol='<p>Bombo: pasos 1 y 9. Palmas: pasos 5 y 13 (cada tiempo son 4 pasos).</p><p class="sol-ok">1-9 y 5-13.</p>'),
        dict(t='Improvisar', enun='Organiza una improvisación de clase de 2 minutos.',
             sol='<p>Pulso común a 90 ppm; escala pentatónica de Do (Do, Re, Mi, Sol, La); unos hacen un ostinato y cada persona improvisa 4 compases por turnos; final todos juntos.</p><p class="sol-ok">Reglas claras, turnos.</p>'),
        dict(t='Derechos', enun='Quieres poner música a un vídeo del instituto que se subirá a internet. ¿Qué opciones tienes?',
             sol='<p>Componerla vosotros, usar música con licencia Creative Commons que lo permita (citando autor y licencia) o música de dominio público.</p><p class="sol-ok">Propia o con licencia.</p>'),
    ],
    test=[
        dict(q='Para improvisar en grupo sin choques es útil la escala…', o=[
            ('pentatónica', True, 'Sin semitonos.'),
            ('cromática', False, 'Tiene todos los semitonos.'),
            ('de 12 tonos', False, 'No.'),
            ('ninguna', False, 'Conviene acordar una.')]),
        dict(q='El gamelán es música tradicional de…', o=[
            ('Indonesia', True, 'Metalófonos y gongs.'),
            ('Argentina', False, 'No.'),
            ('Irlanda', False, 'No.'),
            ('Murcia', False, 'No.')]),
        dict(q='Una licencia Creative Commons permite…', o=[
            ('usar la obra según las condiciones que indica', True, 'Por ejemplo, citando al autor.'),
            ('cualquier uso sin citar', False, 'Depende de la licencia.'),
            ('nada', False, 'Sí permite usos.'),
            ('cobrar por la obra de otro', False, 'No.')]),
        dict(q='La Mar de Músicas se celebra en…', o=[
            ('Cartagena', True, 'Músicas del mundo.'),
            ('La Unión', False, 'Cante de las Minas.'),
            ('Barranda', False, 'Cuadrillas.'),
            ('Lorca', False, 'No.')]),
    ],
    trucos=['Pulso, escala y turnos.', '4 pasos = 1 tiempo.', 'Música ajena: pide permiso o busca licencia.'],
    errores=['Improvisar sin escuchar al grupo.', 'Usar canciones en vídeos sin permiso.', 'Pensar que componer exige saber solfeo.'],
    videos=[],
    mas=r'''<p>Crea en el secuenciador una base, grábala y escribe encima una melodía pentatónica: tendrás tu primera canción.</p>''',
)
