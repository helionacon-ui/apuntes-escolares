from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['Más luz', 'Efecto creativo'], [('Diafragma (f/)', ['número pequeño (f/2)', 'fondo desenfocado']), ('Velocidad', ['más lenta (1/30)', 'movimiento borroso']),
                                                ('ISO', ['más alto (1600)', 'más ruido (grano)'])], w0=110, cw=170, rh=28, size=12.5, label='Triángulo de exposición')
    rows = [('Encuadre', 'qué entra y qué queda fuera de la foto', AC), ('Planos', 'general, medio, primer plano, detalle', C2), ('Ángulo', 'normal, picado, contrapicado, cenital', C3),
            ('Luz', 'dura (sol) o suave (nublado); hora dorada al atardecer', C4), ('Derecho a la imagen', 'pide permiso para fotografiar y publicar a personas', C5), ('Edición', 'recortar, enderezar, ajustar luz y color', C6)]
    f2 = tabla(rows, x2=170, size=12, label='Fotografía')
    return [('Exposición', f1, 'Diafragma, velocidad e ISO se compensan entre sí.'),
            ('Hacer buenas fotos', f2, 'La técnica ayuda, pero la mirada es lo más importante.')]


T = dict(
    n=8, id='fotografia', titulo='Fotografía', bloque='Imagen, fotografía y audiovisual', saberes=['D1'],
    objetivo='Componer fotografías usando encuadre, planos y ángulos, entender el triángulo de exposición (diafragma, velocidad, ISO) y respetar el derecho a la propia imagen.',
    flash=[
        'Exposición: cantidad de luz que llega al sensor.',
        'Diafragma: más abierto (f/2) = más luz y menos profundidad de campo.',
        'Velocidad: rápida congela; lenta muestra movimiento.',
        'ISO alto: más sensible pero con ruido.',
        'Pide permiso antes de fotografiar o publicar a una persona.',
    ],
    cero=[
        'Todos hacemos fotos con el móvil, pero pocas veces pensamos en ellas.',
        'Fotografiar es elegir: qué, desde dónde y con qué luz.',
        'Unas reglas sencillas mejoran mucho el resultado.',
    ],
    fondo=[
        ('La cámara y la luz', r'''<p>La cámara recoge luz en un <b>sensor</b>. Tres ajustes controlan cuánta: el <b>diafragma</b> (abertura del objetivo, en números f; cuanto menor el número, más abierto), la <b>velocidad de obturación</b> (cuánto tiempo entra la luz) y la <b>sensibilidad ISO</b>. Si entra demasiada luz, la foto queda <b>sobreexpuesta</b> (blanca); si entra poca, <b>subexpuesta</b> (oscura).</p>'''),
        ('Componer', r'''<p>Usa la regla de los tercios, busca líneas que guíen la mirada y cuida el fondo. Varía los <b>planos</b> (general, medio, primer plano, detalle) y los <b>ángulos</b> (picado, contrapicado). La <b>luz</b> lateral del atardecer, la «hora dorada», da colores cálidos y sombras largas, ideal para fotografiar el litoral de Cabo de Palos o las murallas de Lorca.</p>'''),
        ('Ética y edición', r'''<p>Las personas tienen <b>derecho a la propia imagen</b>: pide permiso para fotografiarlas y, sobre todo, para publicarlas; con menores, siempre con autorización. La <b>edición</b> (recortar, enderezar, ajustar luz y color) mejora la foto; manipular para engañar no es ético. Las fotos de otros tienen <b>autoría</b>: no las uses sin permiso.</p>
<div class="box trap"><b>Cuidado</b> Hacer zoom digital con el móvil solo recorta la imagen y pierde calidad: mejor acércate.</div>'''),
    ],
    reel='pl1-t8-fotografia', sim=('exposicion', 'Triángulo de exposición', 'Elige diafragma, velocidad, ISO y la escena: comprueba si la foto queda bien expuesta y cómo cambian el desenfoque, el movimiento y el ruido.'),
    ejemplos=[
        dict(t='Retrato', enun='Quieres un retrato con el fondo desenfocado. ¿Qué diafragma usas?',
             sol='<p>Un diafragma muy abierto (número f pequeño, por ejemplo f/2): poca profundidad de campo. En el móvil, el «modo retrato» lo simula.</p><p class="sol-ok">f pequeño.</p>'),
        dict(t='Deporte', enun='Fotografías una carrera en el polideportivo. ¿Qué velocidad eliges?',
             sol='<p>Rápida (1/500 o más) para congelar el movimiento; si falta luz, sube el ISO.</p><p class="sol-ok">Velocidad alta.</p>'),
        dict(t='Ética', enun='Haces una foto graciosa de un compañero. ¿Puedes subirla a una red social?',
             sol='<p>Solo si él da permiso (y, al ser menor, con la autorización correspondiente). Su imagen le pertenece.</p><p class="sol-ok">Pide permiso.</p>'),
    ],
    test=[
        dict(q='Un número f pequeño (f/2) significa…', o=[
            ('diafragma muy abierto', True, 'Más luz, fondo desenfocado.'),
            ('diafragma cerrado', False, 'Número grande.'),
            ('velocidad lenta', False, 'No.'),
            ('ISO bajo', False, 'No.')]),
        dict(q='Para congelar un movimiento rápido se usa…', o=[
            ('velocidad de obturación alta', True, '1/500, 1/1000.'),
            ('velocidad lenta', False, 'Movería la imagen.'),
            ('ISO 100 siempre', False, 'No necesariamente.'),
            ('flash apagado', False, 'No.')]),
        dict(q='Un ISO muy alto produce…', o=[
            ('ruido o grano', True, 'Pérdida de calidad.'),
            ('fondo desenfocado', False, 'Eso diafragma.'),
            ('imágenes movidas', False, 'Eso velocidad.'),
            ('colores más vivos', False, 'No.')]),
        dict(q='Antes de publicar la foto de una persona debes…', o=[
            ('pedirle permiso', True, 'Derecho a la propia imagen.'),
            ('ponerle un filtro', False, 'No basta.'),
            ('recortarla', False, 'No basta.'),
            ('nada', False, 'Necesitas permiso.')]),
    ],
    trucos=['f pequeño = fondo borroso.', 'Movimiento rápido = velocidad alta.', 'Acércate en vez de hacer zoom.'],
    errores=['Fotografiar siempre a contraluz sin querer.', 'Publicar fotos de otros sin permiso.', 'Abusar del zoom digital.'],
    videos=[('u9nTpf0N3As', 'Composición fotográfica: la regla de los tercios', 'Felipe Passolas Fotografía')],
    mas=r'''<p>Haz una serie de cinco fotos de tu barrio con el mismo tema (puertas, sombras, texturas) y elige la mejor justificando por qué.</p>''',
)
