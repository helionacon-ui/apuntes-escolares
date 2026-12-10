from svgs import *
from ._fig import rejilla


def arco(x, y, w, h, apuntado, c):
    if apuntado:
        return f'<path d="M{x} {y} L{x} {y-h*0.45} Q{x} {y-h} {x+w/2} {y-h} Q{x+w} {y-h} {x+w} {y-h*0.45} L{x+w} {y}" fill="none" stroke="{c}" stroke-width="3"/>'
    r = w / 2
    return f'<path d="M{x} {y} L{x} {y-h+r} A{r} {r} 0 0 1 {x+w} {y-h+r} L{x+w} {y}" fill="none" stroke="{c}" stroke-width="3"/>'


def figs():
    w, b = 440, ''
    b += arco(60, 190, 100, 150, False, AC) + txt(110, 212, 'Arco de medio punto', FG, 12, bold=True) + txt(110, 228, 'románico', MU, 11)
    b += f'<path d="M290 190 L290 95 Q290 40 330 40 Q370 40 370 95 L370 190" fill="none" stroke="{C4}" stroke-width="3"/>'
    b += txt(330, 212, 'Arco apuntado', FG, 12, bold=True) + txt(330, 228, 'gótico', MU, 11)
    b += f'<rect x="54" y="190" width="12" height="6" fill="{FG}"/><rect x="154" y="190" width="12" height="6" fill="{FG}"/><rect x="284" y="190" width="12" height="6" fill="{FG}"/><rect x="364" y="190" width="12" height="6" fill="{FG}"/>'
    f1 = svg(w, 240, b, 'Dos arcos, dos estilos')
    f2 = rejilla(['Románico', 'Gótico'],
                 [('Época', ['siglos XI-XII', 'siglos XII-XV']), ('Arco', ['medio punto', 'apuntado']), ('Bóveda', ['de cañón y arista', 'de crucería']), ('Muros', ['gruesos, pocas ventanas', 'finos, grandes vidrieras']),
                  ('Apoyos', ['contrafuertes', 'arbotantes y pináculos']), ('Ambiente', ['oscuro, recogido', 'luminoso, elevado']), ('Ejemplo', ['San Martín de Frómista', 'catedral de León'])],
                 w0=86, cw=165, rh=28, size=12, label='Románico y gótico')
    return [('El arco lo dice todo', f1, 'El arco apuntado reparte mejor el peso y permite subir más alto.'),
            ('Comparación', f2, 'El gótico consigue muros más finos al llevar el peso hacia fuera con los arbotantes.')]


T = dict(
    n=10, id='romanico', titulo='El arte románico', bloque='Sociedades y territorios: la Edad Media', saberes=['B7', 'B6'],
    objetivo='Reconocer las características de la arquitectura, la escultura y la pintura románicas, relacionarlas con la sociedad feudal y el Camino de Santiago, y analizar obras representativas.',
    flash=[
        'Siglos XI-XII; se difunde con monasterios y el Camino de Santiago.',
        'Arco de medio punto, bóveda de cañón, muros gruesos y contrafuertes.',
        'Planta de cruz latina, ábside, girola.',
        'Escultura en portadas y capiteles: Pantocrátor, figuras rígidas.',
        'Pintura mural al fresco con colores planos y contornos marcados.',
    ],
    cero=[
        'Las iglesias románicas parecen fortalezas de piedra.',
        'Por dentro son oscuras y recogidas.',
        'Las portadas eran «libros de piedra» para quien no sabía leer.',
    ],
    fondo=[
        ('Arquitectura', r'''<p>El románico es el primer estilo común a toda la Europa cristiana. Sus iglesias tienen planta de <b>cruz latina</b>, con <b>ábsides</b> semicirculares en la cabecera y, en las de peregrinación, una <b>girola</b> para que los peregrinos rodearan el altar. Usan el <b>arco de medio punto</b> y la <b>bóveda de cañón</b>, que pesa mucho: por eso los <b>muros son gruesos</b>, con pocas ventanas, y se refuerzan con <b>contrafuertes</b>. Ejemplos: <b>San Martín de Frómista</b> (Palencia), <b>San Isidoro de León</b> y la <b>catedral de Santiago de Compostela</b>.</p>'''),
        ('Escultura y pintura', r'''<p>La escultura decora <b>portadas</b> (el tímpano) y <b>capiteles</b>, con figuras rígidas, frontales y simbólicas que enseñaban la religión a una población mayoritariamente analfabeta. Un tema frecuente es el <b>Pantocrátor</b>, Cristo en majestad rodeado de los símbolos de los evangelistas. El <b>Pórtico de la Gloria</b> de Santiago (Maestro Mateo, 1188) anuncia ya un estilo más naturalista. La pintura se hacía al <b>fresco</b> en los ábsides, con colores planos y contornos negros, como en <b>San Clemente de Taüll</b> (Lleida).</p>'''),
        ('¿Y en Murcia?', r'''<p>Cuando el románico estaba en su apogeo, Murcia era andalusí, por eso apenas tiene arte románico. Sí abundan en esa época los <b>castillos</b> y el arte islámico. Para ver románico cerca habría que viajar a otras regiones; en cambio, el gótico sí está presente en la catedral de Murcia, como verás en el tema siguiente.</p>
<div class="box trap"><b>Cuidado</b> No todo lo de piedra antigua es románico: fíjate en el arco y en la bóveda.</div>'''),
    ],
    reel='gh2-t10-romanico', sim=('romanico', '¿Románico o gótico?', 'Lee cada rasgo u obra y decide a qué estilo pertenece.'),
    ejemplos=[
        dict(t='Relación', enun='¿Por qué las iglesias románicas tienen muros tan gruesos y pocas ventanas?',
             sol='<p>Piensa en el peso.</p><p class="sol-ok">Porque la bóveda de cañón de piedra empuja hacia fuera y los muros gruesos y los contrafuertes la sostienen; abrir muchas ventanas los debilitaría.</p>'),
        dict(t='Función', enun='¿Para qué servía la escultura de las portadas románicas?',
             sol='<p>Enseñar.</p><p class="sol-ok">Para transmitir el mensaje religioso con imágenes a fieles que en su mayoría no sabían leer.</p>'),
        dict(t='Planta', enun='¿Qué es la girola y por qué aparece en iglesias de peregrinación?',
             sol='<p>Pasillo alrededor.</p><p class="sol-ok">Un pasillo que rodea el altar mayor por detrás; permitía a los peregrinos visitar las reliquias sin interrumpir el culto.</p>'),
    ],
    test=[
        dict(q='El arco típico del románico es…', o=[
            ('de medio punto', True, 'Semicircular.'),
            ('apuntado', False, 'Gótico.'),
            ('de herradura', False, 'Visigodo e islámico.'),
            ('lobulado', False, 'Islámico.')]),
        dict(q='El Pantocrátor representa a…', o=[
            ('Cristo en majestad', True, 'Rodeado del tetramorfos.'),
            ('un rey', False, 'No.'),
            ('un monje', False, 'No.'),
            ('la Virgen', False, 'No.')]),
        dict(q='El Pórtico de la Gloria está en…', o=[
            ('Santiago de Compostela', True, 'Maestro Mateo.'),
            ('León', False, 'No.'),
            ('Murcia', False, 'No.'),
            ('Toledo', False, 'No.')]),
        dict(q='En el románico los muros se refuerzan con…', o=[
            ('contrafuertes', True, 'Adosados al muro.'),
            ('arbotantes', False, 'Son góticos.'),
            ('columnas de hierro', False, 'No.'),
            ('vidrieras', False, 'No sostienen.')]),
    ],
    trucos=['Románico: redondo, grueso, oscuro.', 'Portada = libro de piedra.', 'Camino de Santiago = autopista del románico.'],
    errores=['Confundir contrafuerte con arbotante.', 'Pensar que hay mucho románico en Murcia.', 'Confundir el arco de medio punto con el de herradura.'],
    videos=[('jY0FEfPlzl4', 'Repasa el románico en 7 minutos', 'Menudo Historión')],
    mas=r'''<p>Elige una iglesia románica del Camino de Santiago y busca su planta. Señala la nave, el transepto, el ábside y la girola si la tiene.</p>''',
)
