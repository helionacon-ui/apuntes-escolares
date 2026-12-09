from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['Renacimiento', 'Barroco'],
                 [('Ideal', ['equilibrio, calma', 'movimiento, emoción']), ('Línea', ['recta, contorno', 'curva, mancha']), ('Luz', ['uniforme', 'contrastes (claroscuro)']),
                  ('Composición', ['cerrada, simétrica', 'abierta, diagonales']), ('Finalidad', ['belleza clásica', 'convencer y conmover'])],
                 w0=110, cw=150, rh=30, size=12.5, label='Renacimiento y Barroco')
    rows = [('Bernini', 'Roma: columnata de San Pedro, éxtasis de santa Teresa', AC), ('Caravaggio', 'tenebrismo: luz violenta sobre fondo oscuro', C2), ('Velázquez', 'Las Meninas, Las hilanderas, retratos de corte', C3),
            ('Murillo y Zurbarán', 'pintura religiosa sevillana', C4), ('Salzillo', 'imaginería murciana del siglo XVIII: pasos de Semana Santa', C5), ('Catedral de Murcia', 'fachada barroca de Jaime Bort (siglo XVIII)', C6)]
    f2 = tabla(rows, x2=150, size=12.5, label='Artistas y obras')
    return [('Dos estilos', f1, 'El Barroco usa el arte para impresionar: es el arte de la Contrarreforma y de las monarquías absolutas.'),
            ('El Barroco en España y en Murcia', f2, 'En la Región el Barroco se prolonga en el siglo XVIII con Bort y Salzillo.')]


T = dict(
    n=12, id='barroco', titulo='El Barroco y la Región en la Edad Moderna', bloque='Sociedades y territorios: la Edad Moderna', saberes=['B6', 'B7'],
    objetivo='Reconocer las características del arte barroco en Europa y en España, compararlo con el Renacimiento, conocer el Siglo de Oro y el patrimonio moderno de la Región de Murcia.',
    flash=[
        'Barroco: siglo XVII (y buena parte del XVIII); movimiento, emoción, contrastes de luz.',
        'Arte de la Contrarreforma y de las cortes absolutas.',
        'Siglo de Oro: Cervantes, Lope de Vega, Quevedo, Calderón; Velázquez, Murillo, Zurbarán.',
        'Murcia: fachada de la catedral (Jaime Bort), Francisco Salzillo, iglesias y palacios.',
        'Cartagena en el XVIII: Arsenal y capital del Departamento Marítimo.',
    ],
    cero=[
        'El Barroco quiere que el espectador se emocione.',
        'Curvas, dorados y luces dramáticas.',
        'En Murcia lo ves en la catedral y en las procesiones.',
    ],
    fondo=[
        ('El arte barroco', r'''<p>Frente al equilibrio renacentista, el Barroco busca el <b>movimiento</b>, la <b>emoción</b> y el efecto teatral. En arquitectura usa curvas, columnas salomónicas y fachadas que parecen moverse (Borromini, Bernini). En escultura, figuras en acción. En pintura, <b>Caravaggio</b> inventa el <b>tenebrismo</b>; Rubens llena el lienzo de color y Rembrandt explora la luz en el retrato.</p>'''),
        ('El Siglo de Oro español', r'''<p>Mientras la Monarquía entraba en crisis, la cultura vivió su gran época: las novelas de <b>Cervantes</b>, el teatro de <b>Lope de Vega</b> y <b>Calderón</b>, la poesía de Góngora y Quevedo. En pintura, <b>Velázquez</b>, pintor de cámara de Felipe IV, alcanzó una maestría única con la perspectiva aérea de <b>Las Meninas</b>; Murillo y Zurbarán pintaron sobre todo temas religiosos. La imaginería en madera policromada (Gregorio Fernández, Martínez Montañés) llenó iglesias y procesiones.</p>'''),
        ('La Región en la Edad Moderna', r'''<p>El Reino de Murcia formaba parte de la Corona de Castilla. En el siglo XVIII creció la población y se amplió el regadío. <b>Jaime Bort</b> levantó la espectacular <b>fachada de la catedral de Murcia</b> (h. 1737-1754) y <b>Francisco Salzillo</b> (1707-1783) talló los pasos de la cofradía de Jesús, como La Oración en el Huerto. <b>Cartagena</b> se convirtió en capital del Departamento Marítimo del Mediterráneo con la construcción del <b>Arsenal</b> en el siglo XVIII.</p>
<div class="box trap"><b>Cuidado</b> Salzillo es del siglo XVIII, aunque su estilo sea barroco.</div>'''),
    ],
    reel='gh3-t12-barroco', sim=('barroco', '¿Renacimiento o Barroco?', 'Lee cada pista de obra o artista y adivina quién o qué es.'),
    ejemplos=[
        dict(t='Comparar', enun='Compara la luz en una pintura de Rafael y en una de Caravaggio.',
             sol='<p>Uniforme frente a contrastada.</p><p class="sol-ok">Rafael ilumina todo por igual y con suavidad; Caravaggio lanza un foco intenso que deja zonas en sombra total (tenebrismo).</p>'),
        dict(t='Finalidad', enun='¿Por qué se dice que el Barroco es un arte «de propaganda»?',
             sol='<p>¿A quién sirve?</p><p class="sol-ok">Porque la Iglesia de la Contrarreforma y los reyes absolutos lo usaron para emocionar y convencer de su poder y su fe.</p>'),
        dict(t='Patrimonio local', enun='Cita dos obras barrocas de la ciudad de Murcia y su autor.',
             sol='<p>Arquitectura y escultura.</p><p class="sol-ok">La fachada de la catedral, de Jaime Bort, y los pasos de Salzillo del Museo Salzillo, como La Oración en el Huerto.</p>'),
    ],
    test=[
        dict(q='El tenebrismo lo inicia…', o=[
            ('Caravaggio', True, 'Contrastes violentos de luz.'),
            ('Rafael', False, 'Es renacentista.'),
            ('Bernini', False, 'Es escultor y arquitecto.'),
            ('Salzillo', False, 'Es imaginero.')]),
        dict(q='Las Meninas es obra de…', o=[
            ('Velázquez', True, 'Hacia 1656.'),
            ('Murillo', False, 'No.'),
            ('El Greco', False, 'No.'),
            ('Goya', False, 'No.')]),
        dict(q='La fachada barroca de la catedral de Murcia es de…', o=[
            ('Jaime Bort', True, 'Siglo XVIII.'),
            ('Salzillo', False, 'Era escultor.'),
            ('Bernini', False, 'Trabajó en Roma.'),
            ('Juan de Herrera', False, 'Arquitecto de El Escorial.')]),
        dict(q='Un rasgo barroco es…', o=[
            ('el movimiento y la línea curva', True, 'Busca dinamismo.'),
            ('la simetría tranquila', False, 'Es renacentista.'),
            ('la luz uniforme', False, 'Es renacentista.'),
            ('la sencillez sin adornos', False, 'No.')]),
    ],
    trucos=['Renacimiento = razón; Barroco = emoción.', 'Recta y calma frente a curva y movimiento.', 'En Murcia: Bort (piedra) y Salzillo (madera).'],
    errores=['Confundir el Barroco con el gótico por los adornos.', 'Situar a Salzillo en el siglo XVI.', 'Pensar que la crisis política frenó la cultura.'],
    videos=[('4zpNctE0fc0', 'Análisis y explicación de Las Meninas', 'Los Secretos del Arte')],
    mas=r'''<p>Visita el Museo Salzillo de Murcia o su web y elige un paso. Describe cómo consigue el escultor movimiento y emoción: gestos, ropajes, composición.</p>''',
)
