from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 230, (0, 10), (0, 2.2), pad=34)
    P.axes(xt=[2, 4, 6, 8, 10], yt=[1, 2], xl='profundidad (m)', yl='p (atm)')
    P.curve(lambda h: 1 + 1025 * 9.8 * h / 101300, 0, 10, C2)
    P.label(4.6, 1.95, 'p = p₀ + d·g·h', C2, 12.5, 'end', True)
    P.label(0.3, 0.85, 'superficie: 1 atm', MU, 11.5, 'start')
    f1 = P.render('Presión total al bucear en el mar frente a la profundidad')
    rows = [('Presión', 'p = F / S (pascales)', AC), ('Hidrostática', 'p = d·g·h', C2), ('Atmosférica', '1 atm = 101 300 Pa ≈ 760 mmHg', MU),
            ('Pascal', 'la presión se transmite por todo el fluido: prensa hidráulica', C4), ('Arquímedes', 'empuje = peso del fluido desalojado', C6)]
    f2 = tabla(rows, x2=120, size=12.5, label='Presión y fluidos')
    return [('Buceo', f1, 'Cada 10 m de agua de mar, la presión aumenta aproximadamente 1 atm.'),
            ('Principios', f2, 'Presión, Pascal y Arquímedes.')]


T = dict(
    n=11, id='presion', titulo='La presión y los fluidos', bloque='La interacción', saberes=['D3'],
    objetivo='Calcular presiones en sólidos y fluidos, explicar la presión atmosférica, y aplicar los principios de Pascal y de Arquímedes a situaciones cotidianas como el buceo, la prensa hidráulica y la flotación.',
    flash=[
        'Presión: fuerza por unidad de superficie; p = F/S; se mide en Pa.',
        'Hidrostática: p = d·g·h; aumenta con la profundidad.',
        'Presión atmosférica ≈ 101 300 Pa (experimento de Torricelli).',
        'Pascal: la presión se transmite íntegra por todo el líquido.',
        'Arquímedes: E = d_líquido·V_sumergido·g; flota si su densidad es menor que la del líquido.',
    ],
    cero=[
        'Un cuchillo afilado corta mejor porque apoya en menos superficie.',
        'Cuanto más bajamos al bucear, más presión notamos en los oídos.',
        'Los barcos flotan porque el agua los empuja hacia arriba.',
    ],
    fondo=[
        ('Presión en sólidos', r'''<p>La <b>presión</b> es p = F/S. Con la misma fuerza, menos superficie da más presión: por eso un cuchillo afilado corta y unas raquetas de nieve evitan hundirse. La unidad SI es el <b>pascal</b> (1 Pa = 1 N/m²).</p>'''),
        ('Fluidos y atmósfera', r'''<p>En un líquido, la presión aumenta con la profundidad: p = d·g·h. En el mar, cada 10 m añaden aproximadamente 1 atm; los buceadores de Cabo de Palos, una de las reservas marinas más conocidas del Mediterráneo, lo notan en los oídos. El aire también pesa: la <b>presión atmosférica</b> al nivel del mar es de unos 101 300 Pa (Torricelli la midió con una columna de mercurio de 760 mm) y disminuye con la altitud.</p>'''),
        ('Pascal y Arquímedes', r'''<p><b>Principio de Pascal</b>: la presión aplicada a un líquido encerrado se transmite por igual a todos sus puntos. En una prensa hidráulica, F₁/S₁ = F₂/S₂: con poca fuerza en el émbolo pequeño se levanta un coche. <b>Principio de Arquímedes</b>: un cuerpo sumergido recibe un empuje igual al peso del fluido que desaloja. Si su densidad es menor que la del líquido, flota. En el Mar Menor, más salado y denso que el Mediterráneo, se flota con más facilidad.</p>
<div class="box trap"><b>Cuidado</b> La presión hidrostática depende de la profundidad, no de la forma ni de la cantidad total de líquido.</div>'''),
    ],
    reel='fq4-t11-presion', sim=('flota', '¿Flota o se hunde?', 'Elige el líquido (agua dulce, mar, Mar Menor o aceite) y el objeto: verás el peso, el empuje y qué parte queda sumergida.'),
    ejemplos=[
        dict(t='Presión', enun='Una persona de 600 N sobre unas botas con 0,05 m² de suela y sobre unos tacones con 0,002 m². Compara presiones.',
             sol='<p>Botas: 600 / 0,05 = 12 000 Pa. Tacones: 600 / 0,002 = 300 000 Pa, 25 veces más.</p><p class="sol-ok">Menos superficie, más presión.</p>'),
        dict(t='Hidrostática', enun='¿Qué presión del agua soporta un buzo a 20 m en el mar? (d = 1 025 kg/m³, g = 9,8)',
             sol='<p>p = 1 025 · 9,8 · 20 ≈ 200 900 Pa (unas 2 atm), más la atmosférica.</p><p class="sol-ok">≈ 2 atm de agua.</p>'),
        dict(t='Arquímedes', enun='Un bloque de 2 L se sumerge del todo en agua dulce. ¿Qué empuje recibe?',
             sol='<p>E = 1 000 · 0,002 · 9,8 = 19,6 N.</p><p class="sol-ok">19,6 N.</p>'),
    ],
    test=[
        dict(q='La unidad de presión en el SI es el…', o=[
            ('pascal', True, 'N/m².'),
            ('newton', False, 'Fuerza.'),
            ('julio', False, 'Energía.'),
            ('vatio', False, 'Potencia.')]),
        dict(q='Al bajar más en una piscina, la presión…', o=[
            ('aumenta', True, 'p = d·g·h.'),
            ('disminuye', False, 'No.'),
            ('no cambia', False, 'No.'),
            ('se anula', False, 'No.')]),
        dict(q='La prensa hidráulica se basa en el principio de…', o=[
            ('Pascal', True, 'Transmisión de la presión.'),
            ('Arquímedes', False, 'Flotación.'),
            ('Newton', False, 'No.'),
            ('Torricelli', False, 'Presión atmosférica.')]),
        dict(q='Un cuerpo flota si su densidad es…', o=[
            ('menor que la del líquido', True, 'El empuje supera al peso al sumergirse.'),
            ('mayor que la del líquido', False, 'Se hunde.'),
            ('igual a 1 000 kg/m³ siempre', False, 'Depende del líquido.'),
            ('cero', False, 'No.')]),
    ],
    trucos=['p = F/S: «fuerza repartida».', 'Cada 10 m de agua ≈ 1 atm.', 'Flota si d_objeto < d_líquido.'],
    errores=['Pensar que la presión depende de la forma del recipiente.', 'Olvidar la presión atmosférica en la total.', 'Usar el volumen total en vez del sumergido.'],
    videos=[('4nBcAfJg1X8', 'Fuerzas en fluidos: principios de Pascal y Arquímedes (4.º ESO)', 'AntonioProfe')],
    mas=r'''<p>Pon un huevo en agua del grifo y ve añadiendo sal poco a poco: ¿cuándo empieza a flotar? Relaciónalo con la densidad del Mar Menor.</p>''',
)
