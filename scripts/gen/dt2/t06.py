from svgs import *
from ._fig import pt, lt, tabla, math


def figs():
    y0 = 110
    A = dict(x=70, c=30, a=30)
    B = dict(x=200, c=65, a=70)
    A1, A2 = (A['x'], y0 + A['a']), (A['x'], y0 - A['c'])
    B1, B2 = (B['x'], y0 + B['a']), (B['x'], y0 - B['c'])
    b = lt(20, 260, y0)
    b += line(A1[0], A1[1], A2[0], A2[1], MU, .9, '2 3') + line(B1[0], B1[1], B2[0], B2[1], MU, .9, '2 3')
    b += line(*A1, *B1, AC, 2) + line(*A2, *B2, C4, 2)
    # nueva LT paralela a A'B' a 25 px por debajo
    dx, dy = B1[0] - A1[0], B1[1] - A1[1]
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    nx, ny = uy, -ux  # normal hacia arriba-derecha
    if ny > 0:
        nx, ny = -nx, -ny
    off = -28  # hacia abajo-izquierda
    P0 = (A1[0] + off * nx, A1[1] + off * ny)
    l1 = (P0[0] - 40 * ux, P0[1] - 40 * uy); l2 = (P0[0] + (L + 60) * ux, P0[1] + (L + 60) * uy)
    b += line(*l1, *l2, C6, 1.6) + txt(l2[0] + 4, l2[1] + 4, 'LT₁', C6, 11, 'start', True)
    def nuevo(P1, cota):
        # pie sobre la nueva LT y punto a distancia 'cota' al otro lado
        t = (P1[0] - P0[0]) * ux + (P1[1] - P0[1]) * uy
        F = (P0[0] + t * ux, P0[1] + t * uy)
        return F, (F[0] - (cota) * nx, F[1] - (cota) * ny)
    FA, A3 = nuevo(A1, A['c'])
    FB, B3 = nuevo(B1, B['c'])
    b += line(*A1, *A3, MU, .9, '2 3') + line(*B1, *B3, MU, .9, '2 3') + line(*A3, *B3, C5, 2.6)
    b += pt(*A1, "A′", AC, -16, 12) + pt(*A2, "A″", C4, -16, -4) + pt(*B1, "B′", AC, 6, 12) + pt(*B2, "B″", C4, 6, -6)
    b += pt(*A3, "A‴", C5, -18, 12) + pt(*B3, "B‴", C5, 4, 14)
    vm = math.hypot(A3[0] - B3[0], A3[1] - B3[1])
    b += txt(250, 300, 'A‴B‴ = verdadera magnitud', C5, 12, 'middle', True)
    f1 = svg(380, 312, b, 'Verdadera magnitud de un segmento mediante un cambio de plano vertical en sistema diédrico')
    rows = [('Abatimiento', 'girar un plano sobre su traza hasta el PH', AC), ('Giro', 'girar la figura alrededor de un eje perpendicular', C4),
            ('Cambio de plano', 'nuevo plano de proyección, nueva LT', C6), ('Para qué', 'verdaderas magnitudes y posiciones favorables', C3)]
    f2 = tabla(rows, x2=140, size=12, label='Métodos para obtener verdaderas magnitudes en sistema diédrico')
    return [('Cambio de plano', f1, 'Con la nueva LT paralela a A′B′, el segmento queda frontal respecto al nuevo plano: su proyección A‴B‴ está en verdadera magnitud.'),
            ('Tres métodos', f2, 'Abatimiento, giro y cambio de plano llevan la figura a una posición en la que se ve sin deformar.')]


T = dict(
    n=6, id='diedrico-metodos', titulo='Sistema diédrico I: abatimientos, giros y cambios de plano', bloque='Sistemas de representación', saberes=['B1'],
    objetivo='Representar punto, recta y plano en diédrico y aplicar abatimientos, giros y cambios de plano para obtener verdaderas magnitudes de segmentos, ángulos y figuras planas.',
    flash=[
        'Punto: proyección horizontal A′ (alejamiento) y vertical A″ (cota), en la misma perpendicular a la LT.',
        'Recta: proyecciones r′ y r″; trazas H (cota 0) y V (alejamiento 0). Plano: trazas α₁ y α₂ que se cortan en la LT.',
        'Abatimiento: girar el plano alrededor de su traza hasta el horizontal; la figura se ve en verdadera magnitud.',
        'Giro: alrededor de un eje vertical, la proyección horizontal gira y la cota se mantiene.',
        'Cambio de plano vertical: nueva LT; se conservan las cotas. Cambio horizontal: se conservan los alejamientos.',
    ],
    cero=[
        'El sistema diédrico representa un objeto de 3D con dos dibujos: lo que se ve desde arriba (planta) y lo que se ve de frente (alzado).',
        'Pero un segmento inclinado se ve más corto de lo que es. Para conocer su longitud real hay que «moverlo» o cambiar el punto de vista.',
        'Eso hacen el abatimiento, el giro y el cambio de plano: tres trucos para ver las cosas de verdad.',
    ],
    fondo=[
        ('Elementos del sistema', r'''<p>Dos planos de proyección perpendiculares, el <b>horizontal</b> (PH) y el <b>vertical</b> (PV), se cortan en la <b>línea de tierra</b> (LT). Un punto A se proyecta ortogonalmente en ambos: A′ y A″; al abatir el PV sobre el PH, ambas proyecciones quedan en una perpendicular a la LT (<b>línea de referencia</b>). La distancia de A″ a la LT es la <b>cota</b>; la de A′, el <b>alejamiento</b>. Una <b>recta</b> se da por sus proyecciones; sus <b>trazas</b> son los puntos donde corta a los planos de proyección. Un <b>plano</b> se da por sus trazas α₁ (horizontal) y α₂ (vertical). Posiciones particulares: horizontal, frontal, de perfil, proyectante horizontal o vertical, paralelo a la LT, que pasa por la LT.</p>'''),
        ('Abatimiento y giro', r'''<p>Para <b>abatir</b> un plano α sobre el PH se gira alrededor de su traza horizontal α₁ (charnela). Un punto A del plano se mueve en un plano perpendicular a la charnela: su proyección A′ recorre una perpendicular a α₁. Se construye el triángulo rectángulo con cateto la distancia de A′ a α₁ y el otro cateto la cota de A: la hipotenusa es el radio de abatimiento. La traza vertical abatida se obtiene llevando la distancia del punto de la LT con el compás. Entre la proyección horizontal y el abatimiento existe una <b>afinidad</b> (eje α₁, dirección perpendicular), útil para abatir polígonos. El <b>desabatimiento</b> es el proceso inverso. En un <b>giro</b> alrededor de un eje vertical, la proyección horizontal de cada punto describe un arco con centro en la del eje y la cota se mantiene: así se lleva una recta a posición frontal para ver su verdadera magnitud y el ángulo con el PH.</p>'''),
        ('Cambio de plano', r'''<p>Se sustituye uno de los planos de proyección por otro perpendicular al que queda. En un <b>cambio de plano vertical</b>, la nueva LT se traza en la planta; los puntos conservan su proyección horizontal y su <b>cota</b>, que se lleva desde la nueva LT. En un cambio horizontal se conservan los alejamientos. Aplicaciones: convertir una recta en frontal (nueva LT paralela a r′) para ver su verdadera magnitud; después, otro cambio con LT perpendicular a la nueva proyección la convierte en recta de punta; convertir un plano en proyectante para ver su ángulo con el PH o la verdadera magnitud de una figura contenida.</p>
<div class="box trap"><b>Cuidado</b> En un cambio de plano vertical las cotas se miden en el alzado original y se llevan, iguales, desde la nueva LT.</div>'''),
    ],
    reel='d-t6-diedrico', sim=('diedrico', 'Visor diédrico', 'Mueve cota, alejamiento y abscisa de dos puntos: el simulador dibuja sus proyecciones, las del segmento AB y calcula su verdadera magnitud y sus ángulos con los planos.'),
    ejemplos=[
        dict(t='Calcula', enun=r'''<p>A(0, 20, 30) y B(50, 60, 60) (abscisa, alejamiento, cota en mm). Halla la verdadera magnitud de AB.</p>''',
             sol=r'''<p>Proyección horizontal: √(50² + 40²) = √4100 ≈ 64,0 mm. Diferencia de cotas: 30 mm. Verdadera magnitud = √(4100 + 900) = √5000 ≈ <b>70,7 mm</b>. Gráficamente: triángulo rectángulo con cateto A′B′ y el otro igual a la diferencia de cotas, o cambio de plano con LT paralela a A′B′.</p>'''),
        dict(t='Construye', enun=r'''<p>Explica cómo obtener la verdadera magnitud de un triángulo ABC contenido en un plano α.</p>''',
             sol=r'''<p>1) Abate el plano α sobre el PH tomando α₁ como charnela. 2) Abate un vértice A con el triángulo rectángulo (distancia de A′ a α₁ y cota de A). 3) Los demás vértices se obtienen por <b>afinidad</b>: eje α₁, dirección perpendicular, par A′–(A). 4) El triángulo (A)(B)(C) está en verdadera magnitud. Alternativa: dos cambios de plano, el segundo con el plano en posición horizontal.</p>'''),
        dict(t='Razona', enun=r'''<p>¿Qué se conserva en un giro alrededor de un eje vertical?</p>''',
             sol=r'''<p>Las <b>cotas</b> de los puntos (giran en planos horizontales) y la forma de la proyección horizontal, que solo gira. La proyección vertical cambia. Por eso la recta girada a posición frontal muestra en el alzado su verdadera magnitud y su ángulo con el PH.</p>'''),
    ],
    test=[
        dict(q='La cota de un punto es su distancia…', o=[('Al plano horizontal', True, 'Se ve en el alzado.'), ('Al plano vertical', False, 'Eso es el alejamiento.'), ('A la LT', False, 'No exactamente.'), ('Al plano de perfil', False, 'Abscisa.')]),
        dict(q='En un cambio de plano vertical se conserva…', o=[('La cota', True, 'Se lleva desde la nueva LT.'), ('El alejamiento', False, 'Cambio horizontal.'), ('La proyección vertical', False, 'No.'), ('La abscisa', False, 'No.')]),
        dict(q='Para ver la verdadera magnitud de una recta con un cambio de plano vertical, la nueva LT debe ser…', o=[('Paralela a r′', True, 'La recta queda frontal.'), ('Perpendicular a r′', False, 'Eso la deja de punta en un segundo paso.'), ('Paralela a r″', False, 'No.'), ('Cualquiera', False, 'No.')]),
        dict(q='Entre la proyección horizontal de una figura y su abatimiento hay…', o=[('Una afinidad', True, 'Eje: charnela.'), ('Una inversión', False, 'No.'), ('Una homología de centro el vértice', False, 'No.'), ('Una simetría central', False, 'No.')]),
    ],
    trucos=['Rotula siempre con primas: A′ planta, A″ alzado, (A) abatido, A‴ tras un cambio.', 'Triángulo de verdadera magnitud: un cateto en planta y otro la diferencia de cotas; rápido y fiable.', 'Abate un punto con compás y los demás por afinidad para ahorrar tiempo.'],
    errores=['Medir la cota desde la nueva LT en el lado equivocado.', 'Olvidar dibujar las líneas de referencia perpendiculares a la LT.', 'Confundir la charnela (α₁) con la LT.'],
    videos=[('yCu4s3BfvzM', 'Los métodos: cambios de plano en sistema diédrico', 'Marcos Márquez Alonso - Dibujo Técnico')],
    mas=r'''<p>Los planos de un edificio, como los que se dibujaron para recuperar el Teatro Romano de Cartagena, son plantas, alzados y secciones: sistema diédrico aplicado. Para practicar en 3D, usa <a href="https://www.geogebra.org/3d" rel="noopener" target="_blank">GeoGebra 3D</a>.</p>''',
)
