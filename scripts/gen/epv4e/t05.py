from svgs import *
from ._fig import tabla


def figs():
    b = f'<defs><radialGradient id="esf" cx="35%" cy="35%" r="70%"><stop offset="0" stop-color="#fff"/><stop offset=".45" stop-color="#bbb"/><stop offset=".85" stop-color="#555"/><stop offset="1" stop-color="#888"/></radialGradient></defs>'
    b += f'<ellipse cx="190" cy="178" rx="80" ry="16" fill="#333" opacity=".35"/><circle cx="160" cy="110" r="66" fill="url(#esf)"/>'
    b += line(40, 20, 110, 66, C3, 2) + txt(40, 16, 'foco', C3, 12, 'middle', True)
    for t, x, y, ly in [('brillo', 128, 74, 30), ('luz', 132, 104, 56), ('penumbra', 168, 128, 82), ('sombra propia', 196, 150, 108), ('luz reflejada', 214, 160, 134)]:
        b += f'<circle cx="{x}" cy="{y}" r="3" fill="{C4}"/>' + line(x, y, 290, ly, MU, .7) + txt(295, ly + 4, t, C4, 11.5, 'start', True)
    b += line(250, 182, 290, 172, MU, .7) + txt(295, 176, 'sombra arrojada', C4, 11.5, 'start', True)
    f1 = svg(400, 200, b, 'Luz y sombra en una esfera')
    rows = [('Modelado', 'añadir material: barro, plastilina, cera', AC), ('Talla', 'quitar material: piedra, madera', C2), ('Construcción', 'unir piezas: cartón, metal, objetos', C3),
            ('Relieve', 'adosado a un fondo: alto, medio o bajo relieve', C4), ('Bulto redondo', 'se puede rodear y ver desde todos los lados', C5), ('Imaginería', 'escultura religiosa policromada (Salzillo)', C6)]
    f2 = tabla(rows, x2=120, size=12, label='Procedimientos escultóricos')
    return [('Claroscuro', f1, 'Las sombras y los reflejos dan sensación de volumen en una superficie plana.'),
            ('Escultura', f2, 'Francisco Salzillo, escultor murciano del siglo XVIII, es una figura clave de la imaginería.')]


T = dict(
    n=5, id='volumen', titulo='Volumen: escultura, luz y sombra', bloque='Técnicas y volumen', saberes=['B3'],
    objetivo='Representar el volumen en el plano mediante el claroscuro, distinguir los procedimientos escultóricos (modelado, talla, construcción) y valorar el patrimonio escultórico de la Región.',
    flash=[
        'Claroscuro: luz, penumbra, sombra propia, sombra arrojada y luz reflejada.',
        'Luz frontal aplana; luz lateral marca el volumen.',
        'Escultura: modelado (añadir), talla (quitar), construcción (unir).',
        'Bulto redondo frente a relieve.',
        'Salzillo: imaginería barroca murciana del siglo XVIII.',
    ],
    cero=[
        'Un dibujo plano puede parecer redondo gracias a las sombras.',
        'La escultura ocupa espacio real: se puede rodear.',
        'La luz cambia por completo cómo vemos un volumen.',
    ],
    fondo=[
        ('El claroscuro', r'''<p>Para que un objeto parezca tener volumen se gradúan los valores: zona de <b>luz</b> (con un <b>brillo</b> en las superficies pulidas), <b>penumbra</b>, <b>sombra propia</b> (la parte del objeto que no recibe luz), <b>luz reflejada</b> (luz que rebota del suelo) y <b>sombra arrojada</b> (la que proyecta sobre otras superficies). La luz <b>lateral</b> marca mucho el volumen; la <b>frontal</b> lo aplana; el contraste fuerte crea dramatismo, como en el tenebrismo barroco.</p>'''),
        ('La escultura', r'''<p>Se puede <b>modelar</b> (añadir barro, cera, plastilina), <b>tallar</b> (quitar material de piedra o madera) o <b>construir</b> (ensamblar cartón, metal, objetos). Una escultura de <b>bulto redondo</b> se puede rodear; un <b>relieve</b> está unido a un fondo. Hoy también se modela en 3D con el ordenador y se imprime.</p>'''),
        ('Patrimonio escultórico', r'''<p>El murciano <b>Francisco Salzillo</b> (1707-1783) realizó pasos procesionales de madera policromada que se conservan en el Museo Salzillo de Murcia. En Cartagena, el teatro romano conserva esculturas y relieves de época de Augusto. Observar cómo la luz natural modela estas obras es una gran lección de volumen.</p>
<div class="box trap"><b>Cuidado</b> La sombra arrojada siempre va en dirección opuesta al foco de luz.</div>'''),
    ],
    reel='pl4-t5-volumen', sim=('luz', 'Laboratorio de luz', 'Cambia la dirección del foco y el contraste: pasa de la luz homogénea al claroscuro y al tenebrismo y observa el volumen.'),
    ejemplos=[
        dict(t='Sombra', enun='La luz viene de arriba a la izquierda. ¿Dónde dibujas la sombra arrojada de una esfera?',
             sol='<p>Abajo a la derecha, sobre el suelo, unida a la base de la esfera.</p><p class="sol-ok">Opuesta al foco.</p>'),
        dict(t='Procedimiento', enun='Clasifica: un busto de barro, una talla de madera de olivo, una escultura de chatarra soldada.',
             sol='<p>Modelado, talla y construcción, respectivamente.</p><p class="sol-ok">Añadir, quitar, unir.</p>'),
        dict(t='Luz', enun='¿Por qué una foto con flash frontal hace que las caras parezcan planas?',
             sol='<p>Porque la luz frontal elimina casi todas las sombras propias, que son las que revelan el volumen.</p><p class="sol-ok">Sin sombras no hay volumen.</p>'),
    ],
    test=[
        dict(q='La sombra que un objeto proyecta sobre el suelo es la…', o=[
            ('sombra arrojada', True, 'Sobre otra superficie.'),
            ('sombra propia', False, 'Está en el objeto.'),
            ('penumbra', False, 'Transición.'),
            ('luz reflejada', False, 'No.')]),
        dict(q='Tallar es…', o=[
            ('quitar material', True, 'Piedra, madera.'),
            ('añadir material', False, 'Modelar.'),
            ('unir piezas', False, 'Construir.'),
            ('pintar', False, 'No.')]),
        dict(q='Una escultura que se puede rodear es de…', o=[
            ('bulto redondo', True, 'Exenta.'),
            ('bajorrelieve', False, 'Unida al fondo.'),
            ('altorrelieve', False, 'Unida al fondo.'),
            ('mosaico', False, 'No es escultura.')]),
        dict(q='Francisco Salzillo fue…', o=[
            ('escultor barroco murciano', True, 'Siglo XVIII.'),
            ('pintor impresionista', False, 'No.'),
            ('arquitecto romano', False, 'No.'),
            ('fotógrafo', False, 'No.')]),
    ],
    trucos=['Foco → sombra al lado contrario.', 'Luz lateral = más volumen.', 'Modelar añade, tallar quita.'],
    errores=['Olvidar la luz reflejada.', 'Poner la sombra arrojada en el lado del foco.', 'Confundir relieve y bulto redondo.'],
    videos=[('ck0BZzXLW4w', 'Luces y sombras: el claroscuro', 'Lineas y Colores')],
    mas=r'''<p>Dibuja un huevo blanco iluminado con una linterna lateral y marca las seis zonas de luz y sombra.</p>''',
)
