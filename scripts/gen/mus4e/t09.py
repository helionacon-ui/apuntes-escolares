from svgs import *
from ._fig import tabla
import math


def figs():
    b = ''
    cx, cy, r = 150, 120, 85
    acentos = {3, 6, 8, 10, 12}
    for k in range(1, 13):
        a = math.radians(k * 30 - 90)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        on = k in acentos
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{16 if on else 11}" fill="{AC if on else C2}" fill-opacity="{.75 if on else .3}"/>' + txt(x, y + 4.5, str(k), '#fff' if on else FG, 12.5, 'middle', True)
    b += txt(cx, cy - 4, 'Soleá', FG, 15, 'middle', True) + txt(cx, cy + 16, '12 tiempos', MU, 11.5, 'middle')
    b += txt(330, 90, 'Acentos en', FG, 12, 'middle') + txt(330, 108, '3 · 6 · 8 · 10 · 12', AC, 13, 'middle', True) + txt(330, 136, 'Mezcla de 3 + 3', MU, 11, 'middle') + txt(330, 152, 'y 2 + 2 + 2', MU, 11, 'middle')
    f1 = svg(420, 240, b, 'El compás de la soleá')
    rows = [('Cante', 'la voz; el «cantaor» o «cantaora»', AC), ('Toque', 'la guitarra flamenca', C2), ('Baile', 'zapateado, braceo, marcajes', C3),
            ('Jaleo y palmas', 'palmas sordas y claras, pitos, jaleos', C4), ('Palo', 'cada estilo: soleá, bulería, tangos…', C5), ('Patrimonio', 'Patrimonio Cultural Inmaterial de la Humanidad (UNESCO, 2010)', C6)]
    f2 = tabla(rows, x2=120, size=12, label='Elementos del flamenco')
    return [('Compás de 12', f1, 'Soleá, bulería y alegrías comparten este ciclo con acentos irregulares.'),
            ('Elementos', f2, 'El flamenco une cante, toque y baile.')]


T = dict(
    n=9, id='flamenco', titulo='El flamenco y la música en España', bloque='Música española', saberes=['A4'],
    objetivo='Describir los elementos del flamenco, reconocer sus palos principales y el compás de doce tiempos, y situar los grandes momentos de la música popular española del siglo XX.',
    flash=[
        'Flamenco: cante, toque y baile; Patrimonio Inmaterial de la Humanidad (2010).',
        'Palos: soleá, bulería, alegrías, seguiriya, tangos, fandangos…',
        'Compás de 12: acentos en 3, 6, 8, 10 y 12.',
        'Cantes de las minas: taranta, cartagenera, minera (La Unión).',
        'España en el siglo XX: copla, canción de autor, pop de los ochenta, fusión.',
    ],
    cero=[
        'El flamenco es una de las músicas más conocidas de España en el mundo.',
        'Tiene ritmos complejos que se marcan con palmas.',
        'En la Región de Murcia hay cantes propios, nacidos en las minas.',
    ],
    fondo=[
        ('Orígenes y elementos', r'''<p>El flamenco se forma en <b>Andalucía</b> en el siglo XVIII y XIX, con aportaciones de la cultura gitana, la música popular andaluza y otras tradiciones. Tiene tres elementos: <b>cante</b>, <b>toque</b> (guitarra) y <b>baile</b>, acompañados de palmas y jaleos. Cada estilo se llama <b>palo</b>. En 2010 la UNESCO lo declaró <b>Patrimonio Cultural Inmaterial de la Humanidad</b>.</p>'''),
        ('Palos y compás', r'''<p>Muchos palos (soleá, bulería, alegrías) usan un <b>compás de 12 tiempos</b> con acentos en 3, 6, 8, 10 y 12: mezcla de grupos de tres y de dos. Los <b>tangos</b> son binarios; los <b>fandangos</b> de Huelva, ternarios. Los <b>cantes de las minas</b> (taranta, cartagenera, minera) nacieron entre los mineros de La Unión, Cartagena y Linares; son de ritmo libre y su festival en La Unión, con el premio de la Lámpara Minera, es uno de los más prestigiosos.</p>'''),
        ('Música popular española', r'''<p>A mediados del siglo XX triunfa la <b>copla</b>, canción narrativa con orquesta. En los sesenta y setenta, la <b>canción de autor</b> da voz a inquietudes sociales y políticas. En los ochenta, la «movida» madrileña impulsa el <b>pop y el rock</b> en castellano. Desde entonces el <b>flamenco fusión</b> mezcla flamenco con jazz, rock o electrónica.</p>
<div class="box trap"><b>Cuidado</b> Las sevillanas son música popular andaluza, pero no se consideran un palo flamenco «jondo».</div>'''),
    ],
    reel='mu4-t9-flamenco', sim=('palos', 'Explorador de palos', 'Elige un palo flamenco: verás su compás, su carácter, su origen y un dato curioso, incluidos los cantes de las minas.'),
    ejemplos=[
        dict(t='Compás', enun='Marca con palmas el compás de soleá contando del 1 al 12.',
             sol='<p>Palma fuerte en 3, 6, 8, 10 y 12; suaves en los demás: 1 2 <b>3</b> 4 5 <b>6</b> 7 <b>8</b> 9 <b>10</b> 11 <b>12</b>.</p><p class="sol-ok">Cinco acentos.</p>'),
        dict(t='Región', enun='¿Qué cantes flamencos son propios de la Región de Murcia y dónde se celebra su festival?',
             sol='<p>Los cantes de las minas: taranta, cartagenera, minera y levantica. Festival Internacional del Cante de las Minas, en La Unión, desde 1961.</p><p class="sol-ok">La Unión.</p>'),
        dict(t='Elementos', enun='En un espectáculo flamenco, ¿quién hace el toque y quién el jaleo?',
             sol='<p>El toque lo hace el guitarrista; el jaleo, quienes animan con palmas y expresiones como «¡olé!».</p><p class="sol-ok">Guitarra y palmeros.</p>'),
    ],
    test=[
        dict(q='El flamenco fue declarado Patrimonio Inmaterial de la Humanidad en…', o=[
            ('2010', True, 'UNESCO.'),
            ('1961', False, 'Primer festival de La Unión.'),
            ('1492', False, 'No.'),
            ('2020', False, 'No.')]),
        dict(q='La cartagenera es un cante…', o=[
            ('de las minas', True, 'Como la taranta y la minera.'),
            ('de Cádiz', False, 'No.'),
            ('de Jerez', False, 'No.'),
            ('de Huelva', False, 'No.')]),
        dict(q='En el compás de soleá, ¿qué tiempo NO lleva acento?', o=[
            ('el 4', True, 'Acentos: 3, 6, 8, 10, 12.'),
            ('el 3', False, 'Sí lleva.'),
            ('el 12', False, 'Sí lleva.'),
            ('el 8', False, 'Sí lleva.')]),
        dict(q='El «toque» en el flamenco es…', o=[
            ('la guitarra', True, 'El tocaor.'),
            ('el baile', False, 'No.'),
            ('la voz', False, 'Eso es el cante.'),
            ('el vestuario', False, 'No.')]),
    ],
    trucos=['Cante, toque y baile.', 'Soleá: 3, 6, 8, 10, 12.', 'Minas: La Unión y Lámpara Minera.'],
    errores=['Contar el compás de 12 como 4 + 4 + 4.', 'Pensar que todo palo es en 12.', 'Olvidar los cantes de la Región.'],
    videos=[('OlsjySXhapE', 'El reloj flamenco: la soleá', 'Flamencopolis (Faustino Núñez)')],
    mas=r'''<p>Busca información sobre la historia de la Lámpara Minera y sobre el antiguo Mercado Público de La Unión, sede del festival.</p>''',
)
