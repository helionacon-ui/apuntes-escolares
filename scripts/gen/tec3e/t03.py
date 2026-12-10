from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['Propiedad clave', 'Uso típico'], [('Madera', ['ligera, fácil de trabajar', 'muebles, maquetas']), ('Metales', ['resistentes, conductores', 'estructuras, cables']),
                                                   ('Plásticos', ['ligeros, aislantes', 'envases, carcasas']), ('Cerámicos', ['duros, frágiles', 'azulejos, vajilla']), ('Textiles', ['flexibles', 'ropa, toldos'])],
                 w0=90, cw=160, rh=26, size=12, label='Familias de materiales')
    rows = [('Impresión 3D', 'añade capas de plástico fundido (PLA)', AC), ('Corte láser', 'corta o graba madera fina y metacrilato', C4), ('Fresadora CNC', 'quita material siguiendo un programa', C2),
            ('Archivo', 'modelo 3D → STL → laminador → G-code', C5), ('Seguridad', 'gafas, ventilación, nunca dejarla sola', C6)]
    f2 = tabla(rows, x2=120, size=12, label='Fabricación digital')
    return [('Materiales', f1, 'Se elige el material según las propiedades que necesita el objeto.'),
            ('Fabricación digital', f2, 'Del diseño en el ordenador a la pieza física.')]


T = dict(
    n=3, id='fabricacion', titulo='Materiales y fabricación digital', bloque='Proceso de resolución de problemas', saberes=['A2'],
    objetivo='Elegir materiales según sus propiedades, usar herramientas con seguridad y conocer el funcionamiento de la fabricación digital: impresión 3D, corte láser y CNC.',
    flash=[
        'Propiedades: mecánicas (dureza, tenacidad), térmicas, eléctricas y ecológicas.',
        'Fabricación sustractiva (quita material) y aditiva (añade capas).',
        'Impresión 3D: modelo → STL → laminador → G-code → impresora.',
        'Relleno y grosor de pared deciden el plástico usado y el tiempo.',
        'Seguridad: gafas, guantes cuando toque, pelo recogido, ventilación.',
    ],
    cero=[
        'Cada objeto está hecho del material que mejor cumple su función.',
        'Antes se fabricaba solo a mano o con máquinas manuales.',
        'Hoy un diseño digital puede convertirse en una pieza real en horas.',
    ],
    fondo=[
        ('Propiedades de los materiales', r'''<p><b>Dureza</b>: resistencia a ser rayado. <b>Tenacidad</b>: resistencia a romperse por golpes (lo contrario de fragilidad). <b>Elasticidad</b>: recuperar la forma. <b>Conductividad</b> eléctrica y térmica. Además importan el precio, el peso y si es <b>reciclable</b>. Un vaso de vidrio es duro pero frágil; un cable de cobre conduce bien y es dúctil.</p>'''),
        ('Fabricación digital', r'''<p>La <b>impresión 3D</b> por deposición de hilo funde un filamento de plástico (PLA, de origen vegetal) y lo deposita capa a capa. El modelo 3D se exporta en STL; un programa <b>laminador</b> lo corta en capas y genera el <b>G-code</b>, las órdenes de movimiento. El <b>corte láser</b> corta o graba planchas finas; la <b>fresadora CNC</b> quita material con una herramienta giratoria controlada por ordenador.</p>'''),
        ('Herramientas y seguridad', r'''<p>Para medir: regla, calibre. Para cortar: sierra de marquetería, segueta. Para unir: cola, tornillos, soldadura blanda (con supervisión). Normas básicas: gafas de protección, pelo recogido, sujetar la pieza con un tornillo de banco, no tocar la boquilla caliente de la impresora 3D y ventilar el taller.</p>
<div class="box trap"><b>Cuidado</b> Más relleno no siempre es mejor: un 15-25 % basta para la mayoría de piezas y ahorra plástico y tiempo.</div>'''),
    ],
    reel='te3-t3-fabricacion', sim=('impresion3d', 'Calculadora de impresión 3D', 'Ajusta tamaño, relleno y grosor de pared de una pieza y estima el plástico, el coste y el tiempo de impresión.'),
    ejemplos=[
        dict(t='Elegir', enun='¿Qué material usarías para la carcasa de un mando de garaje? ¿Por qué?',
             sol='<p>Un plástico (ABS o PLA): ligero, aislante eléctrico, barato y fácil de moldear.</p><p class="sol-ok">Plástico.</p>'),
        dict(t='Aditiva o sustractiva', enun='Clasifica: impresión 3D, fresadora, torno, moldeo.',
             sol='<p>Aditiva: impresión 3D. Sustractiva: fresadora y torno. Conformado: moldeo.</p><p class="sol-ok">Tres tipos.</p>'),
        dict(t='Coste', enun='Una pieza usa 30 g de PLA y la bobina de 1 kg cuesta 20 €. ¿Cuánto cuesta el plástico?',
             sol='<p>30 / 1000 × 20 = 0,60 €.</p><p class="sol-ok">0,60 €.</p>'),
    ],
    test=[
        dict(q='Un material frágil…', o=[
            ('se rompe con facilidad por un golpe', True, 'Poca tenacidad.'),
            ('se raya con facilidad', False, 'Eso es poca dureza.'),
            ('conduce la electricidad', False, 'No.'),
            ('se dobla sin romperse', False, 'Eso es flexible.')]),
        dict(q='La impresión 3D es fabricación…', o=[
            ('aditiva', True, 'Añade capas.'),
            ('sustractiva', False, 'Quita material.'),
            ('por moldeo', False, 'No.'),
            ('manual', False, 'No.')]),
        dict(q='El archivo que entiende la impresora 3D es…', o=[
            ('G-code', True, 'Órdenes de movimiento.'),
            ('JPG', False, 'Imagen.'),
            ('MP3', False, 'Audio.'),
            ('DOCX', False, 'Texto.')]),
        dict(q='El PLA es…', o=[
            ('un plástico de origen vegetal', True, 'Maíz, caña.'),
            ('un metal', False, 'No.'),
            ('una madera', False, 'No.'),
            ('una cerámica', False, 'No.')]),
    ],
    trucos=['Material = función + precio + reciclaje.', 'Aditiva añade, sustractiva quita.', 'Relleno 20 % casi siempre basta.'],
    errores=['Confundir duro con tenaz.', 'Imprimir al 100 % de relleno sin necesidad.', 'Trabajar sin gafas.'],
    videos=[('sE8tKwdxWiE', '¿Qué es una impresora 3D y cómo funciona?', 'RogerMind')],
    mas=r'''<p>Diseña y, si tu centro tiene impresora, imprime un llavero con la silueta del faro de Cabo de Palos o de la catedral de Murcia.</p>''',
)
