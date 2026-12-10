from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Desplazamientos', 'andar, correr, reptar, trepar', AC), ('Saltos', 'con pies juntos, a la pata coja', C4), ('Giros', 'volteretas, rueda, pivotar', C3),
            ('Lanzamientos', 'tirar, pasar, golpear', C5), ('Recepciones', 'atrapar, parar, controlar', C2)]
    f1 = tabla(rows, x2=170, size=15, label='Habilidades motrices básicas')
    f2 = flujo([('Equilibrio', ['mantener', 'la postura'], C6), ('Coordinación', ['mover partes', 'a la vez'], AC), ('Lateralidad', ['lado', 'dominante'], C4)],
               label='Lo que las hace posibles', bw=120, gap=24, h=78, size=14)
    return [('Cinco familias de habilidades', f1, 'Casi todos los deportes combinan estas habilidades.'),
            ('Control del cuerpo', f2, 'Ser diestro o zurdo es la lateralidad: trabaja también tu lado menos hábil.')]


T = dict(
    n=2, id='habilidades', titulo='Habilidades motrices: correr, saltar, girar y lanzar', bloque='Resolución de problemas en situaciones motrices', saberes=['C1'],
    objetivo='Identificar y mejorar las habilidades motrices básicas (desplazamientos, saltos, giros, lanzamientos y recepciones), el equilibrio y la coordinación, usando los dos lados del cuerpo.',
    flash=[
        'Desplazamientos: ir de un sitio a otro.',
        'Saltos: despegar, volar y caer amortiguando.',
        'Giros: rotar el cuerpo (voltereta, rueda).',
        'Lanzamientos y recepciones: tirar y atrapar.',
        'Equilibrio, coordinación y lateralidad.',
    ],
    cero=[
        'En el baloncesto corres, saltas, pivotas, pasas y recibes: todas las habilidades.',
        'Caer de un salto con las rodillas flexionadas protege tus articulaciones.',
        'Si eres diestro, botar con la izquierda te hará mejor jugador.',
    ],
    fondo=[
        ('Las habilidades básicas', r'''<p>Las <b>habilidades motrices básicas</b> son los movimientos con los que se construyen todos los juegos y deportes: <b>desplazamientos</b> (andar, correr, reptar, trepar), <b>saltos</b>, <b>giros</b>, <b>lanzamientos</b> y <b>recepciones</b>.</p>
<p>En un salto hay tres fases: <b>impulso</b>, <b>vuelo</b> y <b>caída</b>. Cae siempre con las piernas flexionadas.</p>'''),
        ('Equilibrio y coordinación', r'''<p>El <b>equilibrio</b> es mantener la postura, quieto (a la pata coja) o en movimiento (sobre un banco). La <b>coordinación</b> es mover varias partes del cuerpo a la vez de forma ordenada, como al botar y correr. La coordinación <b>óculo-manual</b> une vista y manos; la <b>óculo-pédica</b>, vista y pies.</p>'''),
        ('Los dos lados', r'''<p>La <b>lateralidad</b> es el lado del cuerpo que usas más (diestro, zurdo). Practicar con los dos lados te hace más completo y equilibra el trabajo de los músculos.</p>
<div class="box tip"><b>Seguridad</b> Las volteretas, siempre sobre colchoneta, con la barbilla pegada al pecho.</div>'''),
    ],
    reel='e5p-t2-habilidades', sim=('habilidades', '¿Qué habilidad es?', 'Lee cada acción y elige a qué habilidad motriz básica pertenece.'),
    ejemplos=[
        dict(t='Identificar', enun='Un portero se tira, atrapa el balón y se levanta para sacar con la mano. ¿Qué habilidades usa?',
             sol='<p>Se lanza al suelo (desplazamiento/salto), atrapa (recepción) y saca (lanzamiento).</p><p class="sol-ok">Salto, recepción y lanzamiento.</p>'),
        dict(t='Caer', enun='¿Cómo debes caer tras saltar desde un plinto bajo?',
             sol='<p>Hay que amortiguar.</p><p class="sol-ok">Sobre las puntas de los pies, con las rodillas flexionadas y los brazos delante.</p>'),
        dict(t='Lateralidad', enun='Eres zurda y en baloncesto siempre botas con la izquierda. ¿Qué te conviene practicar?',
             sol='<p>Los defensas adivinarán hacia dónde vas.</p><p class="sol-ok">Botar también con la derecha.</p>'),
    ],
    test=[
        dict(q='Atrapar un balón es una…', o=[
            ('recepción', True, 'Controlas un objeto que llega.'),
            ('lanzamiento', False, 'Eso es tirarlo.'),
            ('giro', False, 'No.'),
            ('salto', False, 'No.')]),
        dict(q='Al caer de un salto…', o=[
            ('flexiono las rodillas', True, 'Para amortiguar.'),
            ('caigo con las piernas rectas', False, 'Daña las articulaciones.'),
            ('caigo de espaldas', False, 'No.'),
            ('cierro los ojos', False, 'No.')]),
        dict(q='Mantenerse a la pata coja es trabajar el…', o=[
            ('equilibrio', True, 'Equilibrio estático.'),
            ('lanzamiento', False, 'No.'),
            ('giro', False, 'No.'),
            ('desplazamiento', False, 'No.')]),
        dict(q='Ser diestro o zurdo es la…', o=[
            ('lateralidad', True, 'Lado dominante.'),
            ('resistencia', False, 'No.'),
            ('flexibilidad', False, 'No.'),
            ('velocidad', False, 'No.')]),
    ],
    trucos=['Salto: impulso, vuelo y caída suave.', 'Practica con tu lado «malo»: mejora rápido.'],
    errores=['Caer con las piernas rectas.', 'Hacer volteretas fuera de la colchoneta.', 'Usar siempre el mismo lado.'],
    videos=[('EaaUQTZS9X0', 'Habilidades motrices básicas', 'Nacho Pérez EF')],
    mas=r'''<p>Monta en casa un pequeño circuito con cojines y una cuerda en el suelo: salta, gira y equilibra. En ESO estas habilidades se convertirán en técnicas deportivas.</p>''',
)
