from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Conformación', 'moldeo, forja, laminación, extrusión, estampación', AC), ('Mecanizado', 'torneado, fresado, taladrado, corte por láser o agua', C4),
            ('Unión fija', 'soldadura, remaches, adhesivos', C3), ('Unión desmontable', 'tornillos, chavetas, pasadores', C2),
            ('Aditiva', 'impresión 3D capa a capa (FDM, resina, polvo)', C6), ('Acabados', 'pintura, galvanizado, anodizado, pulido', C5)]
    f1 = tabla(rows, x2=150, size=12, label='Técnicas de fabricación')
    f2 = flujo([('Materia', ['prima'], C4), ('Fabricación', ['energía,', 'residuos'], AC), ('Transporte', ['y venta'], C3),
                ('Uso', ['consumo,', 'mantenimiento'], C2), ('Fin de vida', ['reutilizar,', 'reciclar'], C6)], 'Ciclo de vida', bw=96, gap=20, h=62, size=11)
    return [('Técnicas de fabricación', f1, 'Se clasifican según qué le hacen al material: darle forma sin quitar material, quitarlo, unir piezas o añadirlo capa a capa.'),
            ('Ciclo de vida de un producto', f2, 'El análisis de ciclo de vida suma los impactos de todas las etapas. Diseñar pensando en el desmontaje y el reciclado cierra el círculo.')]


T = dict(
    n=4, id='fabricacion', titulo='Técnicas de fabricación y sostenibilidad', bloque='Materiales y fabricación', saberes=['B2', 'G1'],
    objetivo='Describir las principales técnicas de fabricación (conformación, mecanizado, unión y fabricación aditiva), elegir la más adecuada para una pieza, calcular material y coste de una impresión 3D y aplicar las normas de seguridad del taller y criterios de ciclo de vida.',
    flash=[
        'Conformar: dar forma sin quitar material (moldear, forjar, laminar, extruir).',
        'Mecanizar: quitar material con herramientas (tornear, fresar, taladrar).',
        'Uniones fijas (soldadura, remache, adhesivo) y desmontables (tornillo, chaveta).',
        'Fabricación aditiva: capa a capa a partir de un modelo 3D; ideal para prototipos y piezas únicas.',
        'Ciclo de vida: materia prima → fabricación → uso → fin de vida. Regla de las 3 R: reducir, reutilizar, reciclar.',
    ],
    cero=[
        'Una pieza puede fabricarse de muchas formas: fundiendo metal en un molde, cortando un bloque o imprimiéndola.',
        'Cada técnica tiene ventajas: unas son baratas para miles de piezas, otras perfectas para una sola.',
        'Fabricar consume energía y genera residuos: hay que pensarlo desde el diseño.',
    ],
    fondo=[
        ('Conformación', r'''<p>En la <b>conformación</b> el material cambia de forma sin perder masa. Por <b>moldeo</b>, el material fundido o líquido se vierte o se inyecta en un molde: fundición en arena (piezas grandes de metal), moldeo por inyección (la mayoría de los objetos de plástico; el molde es caro, pero cada pieza cuesta muy poco). Por <b>deformación</b>: <b>forja</b> (golpes o prensa, en caliente), <b>laminación</b> (pasar entre rodillos para hacer chapas y perfiles), <b>extrusión</b> (empujar a través de una boquilla: perfiles de aluminio de ventana, tubos) y <b>estampación</b> o embutición de chapa (carrocerías, latas).</p>'''),
        ('Mecanizado y unión', r'''<p>El <b>mecanizado</b> arranca viruta con una herramienta más dura que la pieza: en el <b>torno</b> gira la pieza (piezas de revolución: ejes, tornillos); en la <b>fresadora</b> gira la herramienta (planos, ranuras, cajeras); el <b>taladro</b> hace agujeros. Las máquinas de <b>control numérico</b> (CNC) siguen un programa generado desde el CAD. También hay corte por láser, plasma o chorro de agua. Las <b>uniones fijas</b> no se pueden deshacer sin romper: <b>soldadura</b> (funde los bordes; es la base de la construcción naval, como en los astilleros de Cartagena), remaches y adhesivos. Las <b>desmontables</b> (tornillo y tuerca, pasadores, chavetas) permiten reparar y reciclar.</p>'''),
        ('Fabricación aditiva', r'''<p>La impresora 3D construye la pieza <b>capa a capa</b> a partir de un modelo 3D que un programa «laminador» corta en capas y convierte en instrucciones (G-code). En la técnica más común (<b>FDM</b>) un cabezal funde un filamento de plástico (PLA, PETG) y lo deposita. Parámetros clave: <b>altura de capa</b> (más fina = mejor acabado y más tiempo), <b>relleno</b> (porcentaje del interior que se rellena: 15-20 % basta para muchas piezas), número de <b>perímetros</b> y <b>soportes</b> para voladizos. Ventajas: formas complejas, piezas únicas, sin molde. Inconvenientes: lenta para series grandes y piezas con resistencia distinta según la dirección de las capas.</p>'''),
        ('Seguridad y sostenibilidad', r'''<p>En el taller: gafas de protección en todo corte o taladrado, pelo recogido y sin ropa suelta cerca de máquinas que giran, pieza bien sujeta, herramientas en buen estado, extracción de humos al soldar o imprimir, y señalización (obligación en azul, prohibición en rojo, advertencia en amarillo, salvamento en verde). El <b>análisis de ciclo de vida</b> evalúa el impacto de un producto desde la extracción de la materia prima hasta su fin de vida. El <b>ecodiseño</b> reduce material y energía, usa materiales reciclados y reciclables, evita mezclar materiales que no se pueden separar y facilita reparar. La <b>economía circular</b> busca que los residuos de un proceso sean recursos de otro.</p>'''),
    ],
    reel='tec1-t4-fabricacion', sim=('impresion3d', 'Calculadora de impresión 3D', 'Elige el tamaño de una pieza, el relleno y el grosor de las paredes: estima el plástico, la masa, el coste del material y el tiempo.'),
    ejemplos=[
        dict(t='Elegir técnica', enun=r'''<p>¿Qué técnica usarías para fabricar: a) 50 000 tapones de plástico; b) un único soporte con forma rara para un sensor del robot del instituto; c) el casco de acero de un barco?</p>''',
             sol=r'''<p>a) <b>Moldeo por inyección</b>: el molde es caro, pero repartido entre 50 000 piezas el coste unitario es mínimo. b) <b>Impresión 3D</b>: pieza única y compleja, sin molde. c) Chapas obtenidas por <b>laminación</b>, cortadas y unidas por <b>soldadura</b>.</p>'''),
        dict(t='Masa y coste de una impresión', enun=r'''<p>Una pieza tiene un volumen de 40 cm³ y se imprime con relleno de forma que se deposita el 45 % de ese volumen. El PLA tiene una densidad de 1,24 g/cm³ y la bobina de 1 kg cuesta 20 €. ¿Masa y coste del material?</p>''',
             sol=r'''<p>Volumen impreso = 0,45 × 40 = 18 cm³. Masa = 18 × 1,24 = <b>22,3 g</b>. Coste = 22,3 / 1000 × 20 = <b>0,45 €</b>.</p>'''),
        dict(t='Comparar en series', enun=r'''<p>Un molde de inyección cuesta 3000 € y cada pieza inyectada 0,10 €. Imprimir cada pieza cuesta 1,60 €. ¿A partir de cuántas piezas compensa el molde?</p>''',
             sol=r'''<p>Iguales cuando 3000 + 0,10 n = 1,60 n → 1,50 n = 3000 → n = <b>2000 piezas</b>. Para más de 2000, el molde; para menos, la impresora.</p>'''),
    ],
    test=[
        dict(q='El torneado es una técnica de…', o=[
            ('Mecanizado (arranque de viruta)', True, 'Gira la pieza y una cuchilla quita material.'),
            ('Conformación', False, 'No quita material.'),
            ('Unión', False, 'No.'),
            ('Fabricación aditiva', False, 'Añade material.')]),
        dict(q='¿Cuál es una unión desmontable?', o=[
            ('Tornillo y tuerca', True, 'Se puede deshacer sin romper.'),
            ('Soldadura', False, 'Es fija.'),
            ('Remache', False, 'Es fija.'),
            ('Adhesivo', False, 'Es fija.')]),
        dict(q='Los perfiles de aluminio de las ventanas suelen fabricarse por…', o=[
            ('Extrusión', True, 'Se empuja el metal por una boquilla con la forma del perfil.'),
            ('Forja', False, 'No da perfiles largos y huecos.'),
            ('Impresión 3D', False, 'Sería carísimo.'),
            ('Taladrado', False, 'No.')]),
        dict(q='Subir el relleno de una impresión 3D del 20 % al 80 %…', o=[
            ('Aumenta la resistencia, la masa y el tiempo', True, 'Más material dentro.'),
            ('Mejora el acabado de la superficie', False, 'Eso depende sobre todo de la altura de capa.'),
            ('Reduce el tiempo', False, 'Lo aumenta.'),
            ('No cambia nada', False, 'Cambia bastante.')]),
    ],
    trucos=['Pregúntate primero cuántas piezas hay que hacer: decide mucho la técnica.', 'En impresión 3D, orienta la pieza para que las capas no trabajen separándose.', 'Diseña con tornillos si quieres que el producto se pueda reparar y reciclar.'],
    errores=['Pensar que la impresión 3D sirve para todo: para grandes series es lenta y cara.', 'Confundir forja (golpear) con fundición (verter metal líquido).', 'Olvidar la protección de ojos en cualquier operación de corte.'],
    videos=[('6FV82eLSi1U', 'Procesos de manufactura en 10 minutos', 'Fresas de metal')],
    mas=r'''<p>Busca en un objeto de plástico de casa las marcas del moldeo por inyección: un pequeño punto donde entró el plástico y líneas finas donde cerraban las dos mitades del molde. Fíjate también en el símbolo de reciclado con un número: indica el tipo de plástico.</p>''',
)
