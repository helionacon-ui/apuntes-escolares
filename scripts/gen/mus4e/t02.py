from svgs import *
from ._fig import tabla


def figs():
    b = ''
    blancas = ['Do', 'Re', 'Mi', 'Fa', 'Sol', 'La', 'Si', 'Do']
    for i, n in enumerate(blancas):
        b += f'<rect x="{20 + i * 44}" y="20" width="44" height="130" fill="#fff" stroke="{MU}"/>' + txt(42 + i * 44, 140, n, FG, 12, 'middle', True)
    for i in [0, 1, 3, 4, 5]:
        b += f'<rect x="{50 + i * 44}" y="20" width="28" height="80" fill="#222"/>'
    pasos = ['T', 'T', 's', 'T', 'T', 'T', 's']
    for i, p in enumerate(pasos):
        b += txt(64 + i * 44, 172, p, AC if p == 'T' else C4, 13, 'middle', True)
    b += txt(196, 194, 'Escala mayor: T T s T T T s', FG, 12, 'middle')
    f1 = svg(400, 202, b, 'Teclado y escala de Do mayor')
    rows = [('Intervalo', 'distancia entre dos notas: 2.ª, 3.ª, 5.ª, 8.ª…', AC), ('Tono / semitono', 'semitono = tecla vecina; tono = 2 semitonos', C2),
            ('Acorde', 'tres o más notas a la vez; tríada = 1.ª, 3.ª y 5.ª', C3), ('Mayor / menor', '3.ª mayor (4 semitonos) / 3.ª menor (3)', C4),
            ('Tonalidad', 'escala y acordes alrededor de una nota central (tónica)', C5), ('Alteraciones', 'sostenido ♯ sube, bemol ♭ baja un semitono', C6)]
    f2 = tabla(rows, x2=120, size=12, label='Melodía y armonía')
    return [('Escala mayor', f1, 'Entre Mi-Fa y Si-Do solo hay un semitono: no hay tecla negra entre ellas.'),
            ('Conceptos', f2, 'La melodía es horizontal (notas sucesivas); la armonía, vertical (notas simultáneas).')]


T = dict(
    n=2, id='armonia', titulo='Melodía, escalas y acordes', bloque='Lenguaje musical', saberes=['B1'],
    objetivo='Reconocer intervalos, construir escalas mayores y menores, formar acordes mayores y menores y entender el papel de la tónica en una tonalidad.',
    flash=[
        'Semitono: tecla vecina. Tono: dos semitonos.',
        'Escala mayor: T T s T T T s. Menor natural: T s T T s T T.',
        'Acorde (tríada): tónica + tercera + quinta.',
        'Mayor: 3.ª de 4 semitonos (luminoso). Menor: 3.ª de 3 (más íntimo).',
        'Grados principales: I (tónica), IV (subdominante), V (dominante).',
    ],
    cero=[
        'La melodía es la parte que tarareas.',
        'Los acordes son el «colchón» de notas que la acompaña.',
        'Un teclado ayuda a ver las distancias entre notas.',
    ],
    fondo=[
        ('Intervalos y escalas', r'''<p>Un <b>intervalo</b> es la distancia entre dos notas: de Do a Mi hay una 3.ª; de Do a Sol, una 5.ª; de Do a Do agudo, una 8.ª. La unidad más pequeña es el <b>semitono</b>. Una <b>escala</b> es una serie ordenada de notas: la <b>mayor</b> sigue el esquema tono-tono-semitono-tono-tono-tono-semitono; la <b>menor natural</b>, tono-semitono-tono-tono-semitono-tono-tono. La <b>pentatónica</b> tiene cinco notas y aparece en músicas de todo el mundo.</p>'''),
        ('Acordes', r'''<p>Un <b>acorde</b> es la combinación de tres o más notas simultáneas. La <b>tríada</b> se forma con una nota, su tercera y su quinta: Do-Mi-Sol (Do mayor), La-Do-Mi (La menor). Si se añade la séptima, se forma un acorde de séptima, muy usado en el blues y el jazz.</p>'''),
        ('Tonalidad', r'''<p>En una <b>tonalidad</b> todo gira alrededor de la <b>tónica</b> (grado I). El grado V (<b>dominante</b>) crea tensión que se resuelve al volver al I; el IV (<b>subdominante</b>) da movimiento. Con solo I, IV y V se acompañan miles de canciones populares.</p>
<div class="box trap"><b>Cuidado</b> Entre Mi y Fa, y entre Si y Do, hay un semitono, no un tono.</div>'''),
    ],
    reel='mu4-t2-armonia', sim=('acordes', 'Escalas y acordes en el teclado', 'Elige una tónica y un tipo de escala o acorde: verás las teclas en el piano y podrás escucharlo.'),
    ejemplos=[
        dict(t='Escala', enun='Escribe la escala de Sol mayor.',
             sol='<p>Sol, La, Si, Do, Re, Mi, <b>Fa♯</b>, Sol. Hace falta el Fa sostenido para que el último paso sea un semitono.</p><p class="sol-ok">Una alteración: Fa♯.</p>'),
        dict(t='Acorde', enun='Forma los acordes de Fa mayor y Re menor.',
             sol='<p>Fa mayor: Fa-La-Do. Re menor: Re-Fa-La.</p><p class="sol-ok">Tónica, tercera, quinta.</p>'),
        dict(t='Grados', enun='En Do mayor, ¿qué acordes son I, IV y V?',
             sol='<p>I = Do mayor, IV = Fa mayor, V = Sol mayor.</p><p class="sol-ok">Do, Fa, Sol.</p>'),
    ],
    test=[
        dict(q='Un tono equivale a…', o=[
            ('dos semitonos', True, 'Dos teclas vecinas.'),
            ('un semitono', False, 'Es la mitad.'),
            ('tres semitonos', False, 'Eso es una 3.ª menor.'),
            ('una octava', False, 'Doce semitonos.')]),
        dict(q='El acorde La-Do-Mi es…', o=[
            ('La menor', True, 'Tercera de 3 semitonos.'),
            ('La mayor', False, 'Sería La-Do♯-Mi.'),
            ('Do mayor', False, 'Sería Do-Mi-Sol.'),
            ('Mi menor', False, 'Sería Mi-Sol-Si.')]),
        dict(q='El grado V de una tonalidad se llama…', o=[
            ('dominante', True, 'Crea tensión hacia el I.'),
            ('tónica', False, 'Es el I.'),
            ('subdominante', False, 'Es el IV.'),
            ('sensible', False, 'Es el VII.')]),
        dict(q='Una escala de cinco notas se llama…', o=[
            ('pentatónica', True, 'Penta = cinco.'),
            ('cromática', False, 'Tiene 12.'),
            ('mayor', False, 'Tiene 7.'),
            ('menor', False, 'Tiene 7.')]),
    ],
    trucos=['T T s T T T s.', 'Tríada: salta una nota cada vez.', 'I-IV-V acompaña casi todo.'],
    errores=['Poner un tono entre Mi y Fa.', 'Confundir la 3.ª mayor y la menor.', 'Olvidar las alteraciones de la escala.'],
    videos=[('Fu5-4ws8ckc', 'Acordes de la escala mayor: mayores, menores y disminuido', 'Crea Tu Música')],
    mas=r'''<p>Con una aplicación de piano sin registro, toca I-IV-V-I en Do mayor y canta encima una melodía inventada.</p>''',
)
