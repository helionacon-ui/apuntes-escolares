from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Agua', ['raíz →', 'savia bruta'], C3), ('CO₂', ['entra por', 'los estomas'], MU), ('Luz', ['clorofila de', 'las hojas'], C4), ('Glucosa', ['savia elaborada', '+ oxígeno'], C6)],
               label='La fotosíntesis', bw=104)
    rows = [('Musgos', 'sin vasos ni raíces verdaderas; esporas; lugares húmedos', C6), ('Helechos', 'con vasos; esporas bajo las hojas', AC), ('Gimnospermas', 'semillas sin fruto: pino, ciprés, sabina', C2),
            ('Angiospermas', 'flores y frutos: almendro, naranjo, palmera', C4), ('Reproducción', 'flor → polinización → fecundación → semilla y fruto', C5)]
    f2 = tabla(rows, x2=120, size=12, label='Grupos de plantas')
    return [('Fotosíntesis', f1, 'Agua + CO₂ + luz → glucosa + oxígeno.'),
            ('Clasificación', f2, 'Las plantas con semilla dominan casi todos los paisajes.')]


T = dict(
    n=8, id='plantas', titulo='Las plantas', bloque='Biodiversidad', saberes=['D2', 'F1'],
    objetivo='Describir las partes de una planta, explicar la fotosíntesis y la respiración, la relación (tropismos) y la reproducción sexual y asexual, y clasificar musgos, helechos, gimnospermas y angiospermas, con ejemplos de la flora de la Región.',
    flash=[
        'Partes: raíz, tallo, hojas (y flores, frutos, semillas).',
        'Fotosíntesis: agua + CO₂ + luz → glucosa + O₂.',
        'Las plantas también respiran, día y noche.',
        'Musgos y helechos: esporas. Gimnospermas y angiospermas: semillas.',
        'Flor → polinización → fecundación → fruto con semillas.',
    ],
    cero=[
        'Las plantas fabrican su propio alimento con luz.',
        'Casi toda la comida del planeta empieza en una planta.',
        'Las plantas de la Región están adaptadas a la sequía.',
    ],
    fondo=[
        ('Nutrición', r'''<p>La <b>raíz</b> absorbe agua y sales minerales (savia bruta), que suben por los vasos del <b>tallo</b> hasta las <b>hojas</b>. Allí, en los cloroplastos, la <b>clorofila</b> capta la luz y, con el CO₂ que entra por los <b>estomas</b>, fabrica glucosa: es la <b>fotosíntesis</b>, que libera oxígeno. La savia elaborada reparte la glucosa. Las plantas, como todos los seres vivos, también <b>respiran</b>: usan oxígeno para obtener energía.</p>'''),
        ('Relación y reproducción', r'''<p>Las plantas responden a estímulos con <b>tropismos</b>: el tallo crece hacia la luz (fototropismo) y la raíz hacia abajo (geotropismo). Se reproducen de forma <b>asexual</b> (esquejes, estolones, bulbos) o <b>sexual</b>: en la <b>flor</b>, el polen (estambres) llega al pistilo gracias al viento o a los insectos (<b>polinización</b>); tras la <b>fecundación</b> se forma la <b>semilla</b> y el ovario se convierte en <b>fruto</b>.</p>'''),
        ('Clasificación y flora local', r'''<p><b>Sin semillas</b>: musgos (sin vasos) y helechos (con vasos). <b>Con semillas</b>: <b>gimnospermas</b> (semillas sin fruto: pino carrasco de Sierra Espuña, sabina mora de Calblanque) y <b>angiospermas</b> (flores y frutos: almendro, limonero, palmito, una palmera autóctona). Muchas plantas murcianas tienen hojas pequeñas, duras o con pelos para ahorrar agua.</p>
<div class="box trap"><b>Cuidado</b> No arranques plantas en espacios naturales: muchas están protegidas.</div>'''),
    ],
    reel='bg1e-t8-plantas', sim=('fotosintesis', 'Laboratorio de fotosíntesis', 'Cambia la luz, el CO₂ y la temperatura: verás la velocidad de la fotosíntesis y cuál es el factor que la limita.'),
    ejemplos=[
        dict(t='Fotosíntesis', enun='¿Por qué una planta encerrada en un armario oscuro acaba muriendo aunque la riegues?',
             sol='<p>Falta un ingrediente.</p><p class="sol-ok">Sin luz no hay fotosíntesis: no fabrica glucosa y gasta sus reservas al respirar.</p>'),
        dict(t='Clasificar', enun='Clasifica: helecho, pino, musgo, almendro.',
             sol='<p>Esporas o semillas; fruto o no.</p><p class="sol-ok">Helecho y musgo: sin semillas. Pino: gimnosperma. Almendro: angiosperma.</p>'),
        dict(t='Fruto', enun='¿De qué parte de la flor procede la almendra que comemos?',
             sol='<p>Semilla dentro del fruto.</p><p class="sol-ok">La almendra es la semilla; el fruto (con la cáscara) procede del ovario.</p>'),
    ],
    test=[
        dict(q='La fotosíntesis produce…', o=[
            ('glucosa y oxígeno', True, 'Con agua, CO₂ y luz.'),
            ('CO₂ y agua', False, 'Eso es la respiración.'),
            ('solo agua', False, 'No.'),
            ('nitrógeno', False, 'No.')]),
        dict(q='El pino es una…', o=[
            ('gimnosperma', True, 'Semilla sin fruto.'),
            ('angiosperma', False, 'No tiene flores con fruto.'),
            ('helecho', False, 'No.'),
            ('alga', False, 'No.')]),
        dict(q='¿Por dónde entra el CO₂ en la hoja?', o=[
            ('por los estomas', True, 'Poros de la hoja.'),
            ('por la raíz', False, 'Absorbe agua.'),
            ('por la flor', False, 'No.'),
            ('por el tronco', False, 'No.')]),
        dict(q='La polinización es…', o=[
            ('el transporte del polen al pistilo', True, 'Viento o insectos.'),
            ('la caída de las hojas', False, 'No.'),
            ('la germinación', False, 'Es otra fase.'),
            ('la fotosíntesis', False, 'No.')]),
    ],
    trucos=['Foto-síntesis: con luz se fabrica.', 'Gimno = desnuda (semilla sin fruto).', 'Las plantas respiran siempre; fotosíntesis, solo con luz.'],
    errores=['Decir que las plantas no respiran.', 'Creer que la planta se alimenta de la tierra.', 'Confundir semilla y fruto.'],
    videos=[('r95qDS8I-NA', 'La nutrición en las plantas (1.º ESO)', 'Cuaderno de ciencias')],
    mas=r'''<p>Germina lentejas en algodón húmedo: una caja a la luz y otra a oscuras. Mide durante una semana la altura y el color de los brotes y explica las diferencias.</p>''',
)
