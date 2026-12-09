from svgs import *


def figs():
    b = arrow_defs()
    b += f'<path d="M20 90 v110 h140 v-110" fill="none" stroke="{FG}" stroke-width="2"/><path d="M250 90 v110 h140 v-110" fill="none" stroke="{FG}" stroke-width="2"/>'
    b += f'<rect x="21" y="120" width="138" height="79" fill="{LN}" opacity=".35"/><rect x="251" y="120" width="138" height="79" fill="{AC}" opacity=".18"/>'
    b += f'<rect x="70" y="60" width="22" height="120" fill="{MU}"/><rect x="318" y="60" width="22" height="120" fill="{C3}"/>'
    b += txt(90, 215, 'Zn²⁺ (ánodo, −)', FG, 13) + txt(320, 215, 'Cu²⁺ (cátodo, +)', FG, 13)
    b += f'<path d="M140 130 v-60 h130 v60" fill="none" stroke="{C6}" stroke-width="10" opacity=".55"/>' + txt(205, 62, 'puente salino', C6, 12, bold=True)
    b += line(81, 60, 81, 25, FG, 2) + line(81, 25, 329, 25, FG, 2) + line(329, 25, 329, 60, FG, 2)
    b += line(240, 40, 300, 40, C4, 2.5, arrow=True) + txt(270, 58, 'e⁻', C4, 14, bold=True)
    b += f'<circle cx="205" cy="25" r="15" fill="var(--bg,#fff)" stroke="{FG}" stroke-width="2"/>' + txt(205, 30, 'V', FG, 14, bold=True)
    b += txt(90, 245, 'Zn → Zn²⁺ + 2e⁻', C4, 13) + txt(320, 245, 'Cu²⁺ + 2e⁻ → Cu', AC, 13)
    f1 = svg(410, 260, b, 'Pila Daniell de cinc y cobre')
    b = ''
    pots = [(-2.37, 'Mg²⁺/Mg'), (-1.66, 'Al³⁺/Al'), (-0.76, 'Zn²⁺/Zn'), (-0.44, 'Fe²⁺/Fe'), (0.0, 'H⁺/H₂'), (0.34, 'Cu²⁺/Cu'), (0.80, 'Ag⁺/Ag'), (1.36, 'Cl₂/Cl⁻'), (1.51, 'MnO₄⁻/Mn²⁺')]
    for E, s in pots:
        y = 140 - E * 50
        c = AC if E > 0.2 else (C4 if E < -0.5 else FG)
        dy = {1.51: -5, 1.36: 6}.get(E, 0)
        b += line(120, y, 170, y, c, 3) + txt(110, y + 5 + dy, f'{E:+.2f} V'.replace('.', ','), c, 13, 'end', True) + txt(180, y + 5 + dy, s, c, 13, 'start')
    b += txt(330, 70, 'oxidantes', AC, 13, bold=True) + txt(330, 90, 'más fuertes', AC, 13, bold=True) + txt(330, 240, 'reductores', C4, 13, bold=True) + txt(330, 260, 'más fuertes', C4, 13, bold=True)
    f2 = svg(410, 280, b, 'Serie de potenciales estándar de reducción')
    return [('Pila Daniell', f1, 'El cinc se oxida en el ánodo y los electrones van por el cable al cobre. E° = 0,34 − (−0,76) = 1,10 V.'),
            ('Potenciales estándar', f2, 'Cuanto más alto el potencial, más oxidante la forma oxidada. Una especie oxida espontáneamente a cualquiera que esté por debajo.')]


T = dict(
    n=11, id='electroquimica', titulo='Electroquímica: pilas y electrólisis', bloque='Reacciones químicas', saberes=['B8'],
    objetivo='Construir y representar pilas galvánicas, calcular su fuerza electromotriz con potenciales estándar, predecir la espontaneidad de reacciones redox y aplicar las leyes de Faraday a la electrólisis.',
    flash=[
        'Pila: ánodo (−) oxidación; cátodo (+) reducción. «Ánodo-oxidación», las dos empiezan por vocal.',
        'Notación: Zn | Zn²⁺ ‖ Cu²⁺ | Cu.',
        '\\(E^\\circ_{pila}=E^\\circ_{cátodo}-E^\\circ_{ánodo}\\). Espontánea si \\(E^\\circ&gt;0\\).',
        '\\(\\Delta G^\\circ=-nFE^\\circ\\), F = 96 485 C/mol.',
        'Faraday: \\(m=\\frac{I\\,t\\,M}{n\\,F}\\).',
    ],
    cero=[
        'Una pila convierte una reacción redox en corriente eléctrica: en vez de pasarse los electrones directamente, los obligamos a ir por un cable.',
        'La electrólisis hace lo contrario: usa corriente para forzar una reacción que no ocurriría sola, como descomponer agua o recubrir una pieza de cromo.',
        'Los potenciales estándar ordenan las sustancias según sus ganas de captar electrones. Con esa tabla sabemos qué metal se corroe y cuál protege a otro.',
    ],
    fondo=[
        ('Pilas galvánicas', r'''<p>Dos semipilas unidas por un cable y un puente salino que cierra el circuito y mantiene la neutralidad.</p><div class="eqd">\[E^\circ=E^\circ_{red}(\text{cátodo})-E^\circ_{red}(\text{ánodo})\qquad\Delta G^\circ=-nFE^\circ\]</div>
<div class="box trap"><b>Cuidado</b> Los potenciales no se multiplican por los coeficientes al ajustar.</div>'''),
        ('Corrosión y protección', r'''<p>El hierro se oxida porque \(E^\circ(\mathrm{Fe^{2+}/Fe})=-0{,}44\) V está por debajo del O₂. Se protege con un ánodo de sacrificio de un metal más reductor (Zn, Mg), que se oxida en su lugar: así se protegen los cascos de los barcos del puerto de Cartagena.</p><p>El aluminio es muy reductor (−1,66 V) pero resiste porque se cubre de una capa de Al₂O₃ que lo pasiva.</p>'''),
        ('Electrólisis y leyes de Faraday', r'''<p>En la cuba electrolítica el ánodo es + (oxidación) y el cátodo − (reducción). La carga \(Q=It\) mide los moles de electrones: \(n_{e^-}=Q/F\).</p><div class="eqd">\[m=\frac{I\,t\,M}{n\,F}\]</div>'''),
    ],
    reel='q-t11-pilas', sim=('pila', 'Constructor de pilas', 'Elige los dos electrodos: el simulador decide cuál es ánodo y cátodo, calcula E° y ΔG° y escribe la notación de la pila.'),
    ejemplos=[
        dict(t='Pila Daniell', enun=r'Con \(E^\circ(\mathrm{Zn^{2+}/Zn})=-0{,}76\) V y \(E^\circ(\mathrm{Cu^{2+}/Cu})=+0{,}34\) V, escribe la notación, calcula la fem y ΔG°.',
             sol=r'''<p>Ánodo Zn, cátodo Cu: Zn | Zn²⁺ ‖ Cu²⁺ | Cu. \(E^\circ=0{,}34-(-0{,}76)=1{,}10\) V.</p><p>\(\Delta G^\circ=-2\cdot96485\cdot1{,}10=-212\) kJ/mol.</p><p class="sol-ok">1,10 V; ΔG° = −212 kJ/mol (espontánea).</p>'''),
        dict(t='Ánodo de sacrificio', enun=r'¿Qué metal sirve para proteger una tubería de hierro: Cu (+0,34 V), Zn (−0,76 V) o Mg (−2,37 V)? \(E^\circ(\mathrm{Fe^{2+}/Fe})=-0{,}44\) V.',
             sol=r'''<p>Tiene que oxidarse antes que el hierro: potencial más negativo.</p><p class="sol-ok">Zn o Mg. El Cu aceleraría la corrosión del hierro.</p>'''),
        dict(t='Cobreado', enun=r'Se electroliza CuSO₄ con 2 A durante 1 h. ¿Qué masa de cobre se deposita? (M = 63,55 g/mol)',
             sol=r'''<p>\(m=\frac{2\cdot3600\cdot63{,}55}{2\cdot96485}=2{,}37\) g.</p><p class="sol-ok">2,37 g de Cu en el cátodo.</p>'''),
    ],
    test=[
        dict(q='En una pila, la oxidación ocurre en…', o=[
            ('El ánodo, polo negativo', True, 'Allí salen los electrones.'),
            ('El cátodo', False, 'Allí se reduce.'),
            ('El puente salino', False, 'Solo cierra el circuito.'),
            ('El ánodo, polo positivo', False, 'En la pila el ánodo es −.')]),
        dict(q='¿Reacciona el Cu con HCl 1 M (E°(Cu²⁺/Cu) = +0,34 V)?', o=[
            ('No: el H⁺ no puede oxidar al Cu', True, 'E° = 0 − 0,34 &lt; 0.'),
            ('Sí, desprende H₂', False, 'El Cu está por encima del H₂.'),
            ('Solo en caliente', False, 'Termodinámicamente no.'),
            ('Sí, da Cu⁺', False, 'No.')]),
        dict(q='Si E° &gt; 0, ΔG° es…', o=[
            ('Negativa', True, 'ΔG° = −nFE°.'),
            ('Positiva', False, 'Al revés.'),
            ('Cero', False, 'Solo si E° = 0.'),
            ('No se puede saber', False, 'Se puede.')]),
        dict(q='Al duplicar el tiempo de electrólisis, la masa depositada…', o=[
            ('Se duplica', True, 'm ∝ I·t.'),
            ('Se reduce a la mitad', False, 'No.'),
            ('No cambia', False, 'Depende de la carga.'),
            ('Se cuadruplica', False, 'Es lineal.')]),
    ],
    trucos=['«Ánodo-oxidación, cátodo-reducción»: vocal con vocal, consonante con consonante.', 'E° de pila: cátodo − ánodo, ambos como reducción.', 'En Faraday, n son los electrones por ion.'],
    errores=['Multiplicar E° por coeficientes.', 'Cambiar el signo de E° y además restar.', 'Olvidar pasar el tiempo a segundos.'],
    videos=[('sUUUYnptt5o', 'Potencial estándar de una pila', 'AntonioProfe'),
            ('KPrCCMoF40Q', 'Ley de Faraday: electrólisis, ejercicios resueltos', 'profesor10demates')],
    mas=r'''<p>Las baterías de ion litio de los móviles son pilas recargables: al cargarlas hacemos una electrólisis y al usarlas funcionan como pila galvánica. La ecuación de Nernst explica por qué el voltaje baja a medida que se gastan los reactivos.</p>''',
)
