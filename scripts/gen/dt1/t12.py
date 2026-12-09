from svgs import *
from ._fig import tabla


def figs():
    b = ''
    pasos = [('Necesidad', MU, ''), ('Ideas', C2, 'y bocetos'), ('Croquis', AC, ''), ('Planos', C4, 'y CAD'), ('Prototipo', C3, ''), ('Evaluación', C6, '')]
    for i, (t, c, t2) in enumerate(pasos):
        x = 8 + i * 82
        b += f'<rect x="{x}" y="20" width="76" height="38" rx="8" fill="{c}" opacity=".15" stroke="{c}"/>' + txt(x + 38, 37 if t2 else 44, t, c, 10.5, 'middle', True) + (txt(x + 38, 51, t2, c, 9.5, 'middle') if t2 else '')
        if i < 5:
            b += line(x + 76, 39, x + 82, 39, FG, 1.5)
    b += txt(250, 86, 'Si la evaluación falla, se vuelve a las ideas (proceso iterativo)', FG, 11, 'middle')
    f1 = svg(505, 100, b, 'Fases del proceso de diseño')
    rows = [('Línea, círculo, arco', 'dibujar entidades', AC), ('Desplazar, girar, simetría', 'transformar', C4), ('Empalme', 'enlace con radio dado', C3),
            ('Capas', 'organizar por tipo de línea', C2), ('Extrusión, revolución', 'pasar de 2D a 3D', C5), ('Cotas automáticas', 'acotación normalizada', C6)]
    f2 = tabla(rows, x2=190, size=13, label='Órdenes básicas de CAD')
    return [('Proyecto', f1, 'Diseñar es resolver un problema con criterios técnicos y estéticos.'),
            ('CAD', f2, 'Muchas órdenes de CAD son los trazados de la guía automatizados.')]


T = dict(
    n=12, id='diseno-cad', titulo='Proceso de diseño y CAD', bloque='Normalización y CAD', saberes=['D1'],
    objetivo='Seguir las fases de un proyecto de diseño y utilizar programas de CAD 2D y 3D para dibujar, acotar y modelar piezas sencillas.',
    flash=[
        'Proceso de diseño: necesidad → ideas → croquis → planos → prototipo → evaluación.',
        'CAD: diseño asistido por ordenador; 2D (planos) y 3D (modelos).',
        'Órdenes básicas: línea, círculo, desplazar, girar, simetría, empalme, capas.',
        'Modelado 3D por extrusión, revolución y operaciones booleanas.',
        'Programas libres y gratuitos: LibreCAD (2D) y FreeCAD (3D).',
    ],
    cero=[
        'Hoy casi todos los planos se hacen con ordenador.',
        'Pero la geometría es la misma que con regla y compás.',
        'Un buen croquis ahorra mucho tiempo en el ordenador.',
    ],
    fondo=[
        ('El proceso de diseño', r'''<p>Todo proyecto parte de una <b>necesidad</b> (un soporte para el móvil, un banco para una plaza). Se buscan <b>ideas</b> con bocetos rápidos, se elige una y se define con <b>croquis acotados</b>. Después se hacen los <b>planos normalizados</b> o el modelo CAD, se construye un <b>prototipo</b> (por ejemplo, con impresión 3D) y se <b>evalúa</b>. El proceso es iterativo: se vuelve atrás cuando algo no funciona.</p>'''),
        ('CAD 2D', r'''<p>Los programas de CAD trabajan con coordenadas precisas (absolutas, relativas, polares) y con <b>referencias a objetos</b> (punto final, medio, centro, tangente), que sustituyen a los trazados auxiliares. Las órdenes de <b>empalme</b> y <b>tangente</b> resuelven enlaces; las <b>capas</b> separan tipos de línea; las <b>cotas</b> se generan siguiendo la norma.</p>'''),
        ('CAD 3D', r'''<p>Se modela a partir de bocetos 2D: <b>extrusión</b> (dar espesor), <b>revolución</b> (girar un perfil alrededor de un eje), <b>barrido</b> y operaciones <b>booleanas</b> (unión, resta, intersección). Los programas paramétricos (FreeCAD) guardan las cotas y permiten modificarlas. Del modelo se obtienen automáticamente vistas, secciones y perspectivas.</p>'''),
        ('Presentación', r'''<p>Un proyecto se presenta con memoria (qué y por qué), planos, perspectivas o renderizados y, si se fabrica, presupuesto. Hay que citar las licencias de los recursos usados y respetar la propiedad intelectual.</p>
<div class="box trap"><b>Cuidado</b> En CAD también hay que normalizar: capas, grosores y cotas deben seguir las normas.</div>'''),
    ],
    reel='dt1-t12-cad', sim=('cad', 'Orden de CAD', 'Lee la tarea y elige la orden de CAD o el trazado clásico equivalente que la resuelve.'),
    ejemplos=[
        dict(t='Revolución', enun='¿Cómo modelarías en 3D un vaso?',
             sol=r'''<p class="sol-ok">Dibujando la mitad de su perfil y aplicando una revolución de 360° alrededor del eje.</p>'''),
        dict(t='Equivalencias', enun='¿Qué trazado clásico sustituye la orden «empalme»?',
             sol=r'''<p class="sol-ok">El enlace de dos líneas con un arco de radio dado (tangencias).</p>'''),
        dict(t='Proyecto', enun='Propón las fases para diseñar un soporte de móvil para tu mesa.',
             sol=r'''<p class="sol-ok">Necesidad y requisitos (ángulo, tamaño) → bocetos → croquis acotado → modelo CAD → prototipo impreso en 3D → prueba y mejora.</p>'''),
    ],
    test=[
        dict(q='La orden que da espesor a un perfil 2D es…', o=[('extrusión', True, 'Sólido prismático.'), ('revolución', False, 'Giro.'), ('empalme', False, 'Enlace.'), ('simetría', False, 'No.')]),
        dict(q='Las capas sirven para…', o=[('organizar entidades por tipo', True, 'Líneas, cotas…'), ('imprimir en color', False, 'No solo.'), ('hacer 3D', False, 'No.'), ('borrar', False, 'No.')]),
        dict(q='Un programa de CAD libre es…', o=[('FreeCAD', True, 'Paramétrico 3D.'), ('Photoshop', False, 'Imagen.'), ('Word', False, 'Texto.'), ('Excel', False, 'Hoja de cálculo.')]),
        dict(q='La primera fase de un proyecto es…', o=[('identificar la necesidad', True, 'Qué problema resolver.'), ('el prototipo', False, 'Más tarde.'), ('los planos', False, 'Más tarde.'), ('vender', False, 'No.')]),
    ],
    trucos=['Croquis antes de encender el ordenador.', 'Extruir prismas; revolucionar piezas de torno.', 'Usa referencias a objetos, no «a ojo».'],
    errores=['Dibujar en CAD sin precisión (a ojo).', 'Saltarse el croquis.', 'No organizar capas.'],
    videos=[],
    mas=r'''<p>Crea en FreeCAD una pieza con un agujero y una revolución, y saca sus vistas.</p>''',
)
