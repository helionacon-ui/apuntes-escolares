from svgs import *
from ._fig import eje, tabla


def figs():
    ev = [(1900, 'blues rural', C2, 0), (1917, 'primeras grabaciones de jazz', AC, 1), (1935, 'era del swing', C3, 2), (1945, 'bebop', C4, 3),
          (1950, 'blues eléctrico (Chicago)', C5, 0), (1959, 'jazz modal', C6, 1), (1970, 'jazz fusión', MU, 2)]
    f1 = eje(ev, 1890, 1980, w=560, label='Blues y jazz')
    rows = [('Llamada y respuesta', 'una voz canta y otra (o un instrumento) contesta', AC), ('Blue notes', 'notas «rebajadas» que dan el color del blues', C2), ('12 compases', 'I-I-I-I · IV-IV-I-I · V-IV-I-I', C3),
            ('Swing', 'corcheas desiguales: largo-corto', C4), ('Improvisación', 'crear en el momento sobre los acordes', C5), ('Sección rítmica', 'piano, contrabajo y batería', C6)]
    f2 = tabla(rows, x2=165, size=12, label='Rasgos del blues y del jazz')
    return [('Cronología', f1, 'Fechas aproximadas: los estilos conviven y se mezclan.'),
            ('Rasgos', f2, 'Blues y jazz nacen en las comunidades afroamericanas del sur de Estados Unidos.')]


T = dict(
    n=7, id='jazz', titulo='Raíces afroamericanas: blues y jazz', bloque='Músicas populares urbanas', saberes=['A3'],
    objetivo='Situar el origen del blues y del jazz, reconocer sus rasgos musicales (blues de 12 compases, blue notes, swing, improvisación) y su influencia en la música actual.',
    flash=[
        'Origen: comunidades afroamericanas del sur de EE. UU., finales del siglo XIX.',
        'Raíces: cantos de trabajo, espirituales, llamada y respuesta.',
        'Blues de 12 compases con los acordes I, IV y V.',
        'Jazz: Nueva Orleans → swing → bebop → modal → fusión.',
        'La improvisación es el corazón del jazz.',
    ],
    cero=[
        'Casi toda la música popular actual tiene raíces en el blues.',
        'El blues expresa tristeza, pero también humor y resistencia.',
        'En el jazz los músicos inventan sobre la marcha.',
    ],
    fondo=[
        ('El blues', r'''<p>Nace a finales del siglo XIX en el sur de Estados Unidos, en las comunidades afroamericanas, a partir de los <b>cantos de trabajo</b> y los <b>espirituales</b>. Usa la <b>llamada y respuesta</b>, las <b>blue notes</b> y una estructura de <b>12 compases</b> con tres acordes. Al principio era un cantante con guitarra (blues rural); hacia 1950, en Chicago, se electrifica y da paso directo al rock and roll.</p>'''),
        ('El jazz', r'''<p>Surge en <b>Nueva Orleans</b> a principios del siglo XX, mezclando blues, ragtime y bandas de metal. En los años treinta llega la <b>era del swing</b> con las big bands, música de baile. En los cuarenta, el <b>bebop</b> acelera el tempo y complica la armonía. Después vendrán el jazz modal, el free jazz y la <b>fusión</b> con el rock y el flamenco.</p>'''),
        ('Rasgos musicales', r'''<p><b>Swing</b>: las corcheas se tocan desiguales, largo-corto. <b>Improvisación</b>: sobre una secuencia de acordes, cada solista inventa su melodía. <b>Sección rítmica</b>: piano, contrabajo y batería. En la Región, el Festival Internacional de Jazz de San Javier reúne cada verano a músicos de todo el mundo.</p>
<div class="box trap"><b>Cuidado</b> Blues no significa solo «música triste»: también hay blues alegres y bailables.</div>'''),
    ],
    reel='mu4-t7-jazz', sim=('blues', 'Blues de 12 compases', 'Elige la tonalidad y el tempo: verás los acordes de cada compás y podrás escuchar la progresión completa.'),
    ejemplos=[
        dict(t='Progresión', enun='Escribe los acordes de un blues de 12 compases en La.',
             sol='<p>La-La-La-La · Re-Re-La-La · Mi-Re-La-Mi (I = La, IV = Re, V = Mi).</p><p class="sol-ok">I, IV y V.</p>'),
        dict(t='Escucha', enun='Oyes un saxofón que toca una frase y la trompeta le contesta. ¿Qué recurso es?',
             sol='<p>Llamada y respuesta, heredada de los cantos de trabajo africanos y afroamericanos.</p><p class="sol-ok">Llamada y respuesta.</p>'),
        dict(t='Estilos', enun='Ordena: bebop, swing, jazz de Nueva Orleans, fusión.',
             sol='<p>Nueva Orleans (h. 1910) → swing (años treinta) → bebop (años cuarenta) → fusión (años setenta).</p><p class="sol-ok">Orden cronológico.</p>'),
    ],
    test=[
        dict(q='El blues tiene sus raíces en…', o=[
            ('los cantos de trabajo y espirituales afroamericanos', True, 'Sur de EE. UU.'),
            ('la ópera italiana', False, 'No.'),
            ('el flamenco', False, 'No.'),
            ('la música electrónica', False, 'Es muy posterior.')]),
        dict(q='La ciudad considerada cuna del jazz es…', o=[
            ('Nueva Orleans', True, 'Principios del siglo XX.'),
            ('Londres', False, 'No.'),
            ('Chicago', False, 'Importante después.'),
            ('París', False, 'No.')]),
        dict(q='Las big bands son típicas de…', o=[
            ('la era del swing', True, 'Años treinta.'),
            ('el blues rural', False, 'Voz y guitarra.'),
            ('el bebop', False, 'Grupos pequeños.'),
            ('el punk', False, 'No.')]),
        dict(q='Tocar las corcheas largo-corto es…', o=[
            ('swing', True, 'Corcheas desiguales.'),
            ('ostinato', False, 'No.'),
            ('legato', False, 'No.'),
            ('canon', False, 'No.')]),
    ],
    trucos=['Blues: 12 compases, 3 acordes.', 'Jazz = improvisar.', 'Swing: corcheas largo-corto.'],
    errores=['Pensar que el jazz es solo música antigua.', 'Confundir blues con «triste».', 'Olvidar el origen afroamericano.'],
    videos=[('UIgqB5IwjtQ', 'Cómo el jazz revolucionó la música', 'Actual')],
    mas=r'''<p>Improvisa con una flauta, un teclado o la voz sobre la progresión del simulador usando solo las notas de la escala de blues.</p>''',
)
