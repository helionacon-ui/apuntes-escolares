from svgs import *
from ._fig import tabla


def figs():
    b = ''
    def bomb(x, y, c=C4):
        return f'<circle cx="{x}" cy="{y}" r="12" fill="{c}" fill-opacity=".35" stroke="{FG}" stroke-width="2"/>' + line(x - 6, y - 6, x + 6, y + 6, FG, 1.5) + line(x - 6, y + 6, x + 6, y - 6, FG, 1.5)
    # serie
    b += f'<rect x="20" y="95" width="16" height="36" fill="{C2}" opacity=".5"/>' + txt(28, 150, 'pila', MU, 11)
    b += line(28, 95, 28, 40, FG, 2) + line(28, 40, 180, 40, FG, 2) + line(180, 40, 180, 131, FG, 2) + line(180, 131, 28, 131, FG, 2)
    b += bomb(80, 40) + bomb(130, 40) + txt(100, 175, 'en serie', AC, 14, 'middle', True)
    # paralelo
    ox = 220
    b += f'<rect x="{ox}" y="95" width="16" height="36" fill="{C2}" opacity=".5"/>' + txt(ox + 8, 150, 'pila', MU, 11)
    b += line(ox + 8, 95, ox + 8, 30, FG, 2) + line(ox + 8, 30, ox + 170, 30, FG, 2) + line(ox + 8, 131, ox + 170, 131, FG, 2)
    b += line(ox + 90, 30, ox + 90, 131, FG, 2) + line(ox + 170, 30, ox + 170, 131, FG, 2)
    b += bomb(ox + 90, 80) + bomb(ox + 170, 80) + txt(ox + 90, 175, 'en paralelo', AC, 14, 'middle', True)
    f1 = svg(410, 190, b, 'Circuitos en serie y en paralelo')
    rows = [('Conductores', 'metales: cobre, aluminio, hierro', C4), ('Aislantes', 'plástico, madera, goma, vidrio', AC), ('Imán', 'atrae hierro, níquel y cobalto', C3), ('Polos', 'iguales se repelen, distintos se atraen', C5), ('Brújula', 'aguja imantada que señala el norte', C2)]
    f2 = tabla(rows, x2=130, size=14, label='Electricidad y magnetismo')
    return [('Dos formas de conectar', f1, 'En serie, si una bombilla se funde, se apagan todas. En paralelo, las demás siguen encendidas.'),
            ('Conductores, aislantes e imanes', f2, 'Los cables tienen cobre dentro (conductor) y plástico fuera (aislante).')]


T = dict(
    n=8, id='electricidad', titulo='Electricidad, magnetismo y máquinas', bloque='Cultura científica', saberes=['A5'],
    objetivo='Montar y explicar circuitos eléctricos sencillos en serie y en paralelo, distinguir conductores y aislantes, describir el comportamiento de los imanes y reconocer máquinas simples y compuestas.',
    flash=[
        'Circuito: pila, cables, interruptor y receptor (bombilla).',
        'Circuito cerrado: pasa la corriente. Abierto: no.',
        'Serie: un solo camino. Paralelo: varios caminos.',
        'Conductores (metales) y aislantes (plástico, madera).',
        'Máquinas simples: palanca, polea, rueda, plano inclinado.',
    ],
    cero=[
        'El interruptor de la luz abre y cierra el circuito.',
        'Un imán de la nevera se pega porque la puerta tiene hierro.',
        'Unas tijeras son dos palancas unidas.',
    ],
    fondo=[
        ('El circuito eléctrico', r'''<p>Un circuito necesita un <b>generador</b> (pila), <b>conductores</b> (cables), un <b>interruptor</b> y un <b>receptor</b> (bombilla, motor, timbre). La corriente solo circula si el circuito está <b>cerrado</b>.</p>
<p>En <b>serie</b>, los receptores van uno detrás de otro y lucen menos cuantos más pongas. En <b>paralelo</b>, cada uno tiene su camino y todos lucen igual.</p>
<div class="box trap"><b>Cuidado</b> Nunca juegues con los enchufes: la electricidad de casa es muy peligrosa. Experimenta solo con pilas pequeñas.</div>'''),
        ('Imanes y magnetismo', r'''<p>Los <b>imanes</b> atraen objetos de hierro, níquel y cobalto. Tienen dos <b>polos</b>, norte y sur: los polos iguales se repelen y los distintos se atraen. La Tierra se comporta como un enorme imán: por eso funciona la <b>brújula</b>.</p>'''),
        ('Máquinas', r'''<p>Las <b>máquinas simples</b> nos ayudan a hacer menos fuerza: la <b>palanca</b> (balancín, tijeras), la <b>polea</b> (para subir cubos), la <b>rueda</b> y el <b>plano inclinado</b> (rampas). Las <b>máquinas compuestas</b> combinan varias: una bicicleta tiene ruedas, palancas (pedales y frenos) y engranajes.</p>
<p>En el puerto de Cartagena, las grúas usan poleas para cargar los barcos.</p>'''),
    ],
    reel='c5p-t8-circuitos', sim=('bombillas', 'Monta tu circuito', 'Elige serie o paralelo, cuántas bombillas pones y si una se funde. Mira cuáles se encienden y cuánto lucen.'),
    ejemplos=[
        dict(t='Circuito', enun='En un circuito en serie con 3 bombillas se funde una. ¿Qué pasa?',
             sol='<p>Solo hay un camino para la corriente.</p><p class="sol-ok">Se apagan las tres: el circuito queda abierto.</p>'),
        dict(t='Materiales', enun='¿Qué usarías para unir los cables: una tira de papel de aluminio o una pajita?',
             sol='<p>Hace falta un conductor.</p><p class="sol-ok">El papel de aluminio, porque es un metal.</p>'),
        dict(t='Máquina', enun='¿Qué máquina simple es una rampa para sillas de ruedas?',
             sol='<p>Sube con menos esfuerzo.</p><p class="sol-ok">Un plano inclinado.</p>'),
    ],
    test=[
        dict(q='En casa las lámparas están conectadas en…', o=[
            ('paralelo', True, 'Así, si una se funde, las demás siguen encendidas.'),
            ('serie', False, 'Se apagarían todas a la vez.'),
            ('ninguna forma', False, 'Están conectadas.'),
            ('cruz', False, 'No.')]),
        dict(q='¿Cuál es un material aislante?', o=[
            ('la goma', True, 'No deja pasar la corriente.'),
            ('el cobre', False, 'Es conductor.'),
            ('el hierro', False, 'Es conductor.'),
            ('el aluminio', False, 'Es conductor.')]),
        dict(q='Dos polos norte de dos imanes…', o=[
            ('se repelen', True, 'Polos iguales se repelen.'),
            ('se atraen', False, 'Eso hacen los distintos.'),
            ('no hacen nada', False, 'Sí actúan.'),
            ('se funden', False, 'No.')]),
        dict(q='Unas tijeras son un ejemplo de…', o=[
            ('palanca', True, 'Dos palancas unidas.'),
            ('polea', False, 'No.'),
            ('plano inclinado', False, 'No.'),
            ('rueda', False, 'No.')]),
    ],
    trucos=['Sigue el camino de la corriente con el dedo: si se corta, no funciona.', 'Metal = conductor (casi siempre).'],
    errores=['Pensar que un circuito abierto funciona.', 'Creer que los imanes atraen el aluminio o el plástico.', 'Confundir serie y paralelo.'],
    videos=[('SYzxtQQSIDA', 'La electricidad, el magnetismo y el electromagnetismo', 'Smile and Learn - Español')],
    mas=r'''<p>Construye un circuito con una pila, papel de aluminio y una bombilla de linterna, siempre con un adulto. En ESO calcularás la corriente y la resistencia con la ley de Ohm.</p>''',
)
