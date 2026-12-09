from svgs import *
import math


def figs():
    P = Plot(400, 260, (0, 32), (0, 105), 34).axes([8, 16, 24, 32], [25, 50, 100], 't (días)', 'N (%)')
    P.curve(lambda t: 100 * 0.5 ** (t / 8), 0, 32, AC, 3)
    for k in range(1, 4):
        P.seg(8 * k, 0, 8 * k, 100 * 0.5 ** k, MU, 1.2, '4 3').dot(8 * k, 100 * 0.5 ** k, C4, 4)
    P.label(8, 56, '50 %', C4, 12, bold=True).label(16, 31, '25 %', C4, 12, bold=True).label(24, 18, '12,5 %', C4, 12, bold=True)
    f1 = P.render('Decaimiento exponencial del yodo 131 con periodo de semidesintegración de 8 días')
    b = ''
    rows = [('Quarks', 'u, d, c, s, t, b', C4), ('Leptones', 'e, μ, τ y sus neutrinos', AC), ('Bosones', 'fotón, gluón, W, Z', C6), ('Higgs', 'da masa a las partículas', C3)]
    for k, (nm, ds, c) in enumerate(rows):
        y = 35 + k * 50
        b += f'<rect x="10" y="{y - 22}" width="390" height="42" rx="8" fill="{c}" opacity=".14" stroke="{c}"/>' + txt(22, y + 4, nm, c, 15, anchor='start', bold=True) + txt(140, y + 4, ds, FG, 14, anchor='start')
    f2 = svg(410, 220, b, 'Modelo estándar: quarks, leptones, bosones portadores y bosón de Higgs')
    return [('Ley de desintegración', f1, 'Cada periodo de semidesintegración queda la mitad de núcleos sin desintegrar.'),
            ('Modelo estándar', f2, 'Protones y neutrones no son elementales: están hechos de quarks (protón uud, neutrón udd).')]


T = dict(
    n=12, id='nuclear-particulas', titulo='Física nuclear y de partículas', bloque='Física moderna', saberes=['D3', 'D4'],
    objetivo='Calcular defectos de masa y energías de enlace, aplicar la ley de desintegración radiactiva, ajustar reacciones nucleares, comparar fisión y fusión y describir el modelo estándar.',
    flash=[
        'Núcleo \\(^A_ZX\\): \\(Z\\) protones, \\(N=A-Z\\) neutrones.',
        'Defecto de masa: \\(\\Delta m=Zm_p+Nm_n-m_{núcleo}\\); \\(E_e=\\Delta m\\,c^2\\) (1 u ↔ 931,5 MeV).',
        'Desintegración: \\(N=N_0e^{-\\lambda t}\\), \\(T_{1/2}=\\frac{\\ln2}{\\lambda}\\), actividad \\(A=\\lambda N\\).',
        'α: \\(^4_2\\mathrm{He}\\); β⁻: \\(n\\to p+e^-+\\bar\\nu\\); γ: fotón. Se conservan \\(A\\) y \\(Z\\).',
        'Modelo estándar: 6 quarks, 6 leptones, bosones portadores y Higgs.',
    ],
    cero=[
        'El núcleo es diminuto pero guarda una energía enorme: los protones se repelen, y aun así una fuerza más intensa, la nuclear fuerte, los mantiene unidos. Un núcleo pesa algo menos que sus piezas por separado; esa masa «perdida» es la energía de enlace.',
        'Algunos núcleos son inestables y se transforman emitiendo radiación. No se puede saber cuándo se desintegrará un núcleo concreto, pero sí cuánto tarda en desintegrarse la mitad de una muestra.',
        'La radiactividad tiene usos médicos (diagnóstico con tecnecio, tratamientos con yodo) y energéticos (centrales de fisión). La fusión es la energía del Sol.',
    ],
    fondo=[
        ('Núcleo y energía de enlace', r'''<div class="eqd">\[\Delta m=Zm_p+(A-Z)m_n-m_{núcleo}\qquad E_e=\Delta m\,c^2\qquad\frac{E_e}{A}\ \text{(estabilidad)}\]</div><p>La energía de enlace por nucleón es máxima cerca del hierro-56. Por eso los núcleos pesados liberan energía al romperse (fisión) y los ligeros al unirse (fusión).</p>'''),
        ('Radiactividad', r'''<div class="eqd">\[N=N_0e^{-\lambda t}=N_0\left(\tfrac12\right)^{t/T_{1/2}}\qquad A=\lambda N\qquad\tau=\frac1\lambda\]</div>
<p>La actividad (Bq = desintegraciones por segundo) sigue la misma ley exponencial que el número de núcleos o la masa.</p>
<div class="box key"><b>Idea clave</b> Si el tiempo es un número entero de periodos, divide entre 2 tantas veces: es más rápido que el logaritmo.</div>'''),
        ('Reacciones nucleares y partículas', r'''<p>En toda reacción se conservan el número másico y la carga. Energía liberada: \(Q=(\sum m_{inicial}-\sum m_{final})c^2\).</p>
<p>Modelo estándar: la materia está hecha de quarks y leptones; las interacciones fuerte, débil y electromagnética se transmiten con gluones, bosones W y Z y fotones. El bosón de Higgs, descubierto en el CERN en 2012, explica la masa.</p>
<div class="box trap"><b>Cuidado</b> Usa masas nucleares (sin electrones) si el enunciado las da; no mezcles con masas atómicas.</div>'''),
    ],
    reel='f-t12-nuclear', sim=('desintegracion', 'Desintegración radiactiva', 'Elige el isótopo (o su periodo) y el tiempo: verás cuánta muestra queda, la actividad y la curva exponencial.'),
    ejemplos=[
        dict(t='Energía de enlace del helio', enun=r'Calcula la energía de enlace del \(^4_2\mathrm{He}\) y por nucleón. Masas: \(m_p=1{,}00728\) u, \(m_n=1{,}00866\) u, núcleo 4,00151 u (1 u ↔ 931,5 MeV).',
             sol=r'''<p>\(\Delta m=2\cdot1{,}00728+2\cdot1{,}00866-4{,}00151=0{,}03037\) u. \(E_e=0{,}03037\cdot931{,}5\approx28{,}3\) MeV.</p><p class="sol-ok">28,3 MeV; 7,07 MeV por nucleón.</p>'''),
        dict(t='Yodo-131 en un hospital', enun=r'El yodo-131 tiene un periodo de 8 días. De 100 mg, ¿cuánto queda a los 24 días? ¿Cuánto vale la constante de desintegración?',
             sol=r'''<p>24 días = 3 periodos: \(100\cdot\frac18=12{,}5\) mg. \(\lambda=\frac{\ln2}{8}\approx0{,}0866\ \mathrm{d^{-1}}\).</p><p class="sol-ok">12,5 mg; \(\lambda\approx0{,}0866\) por día.</p>'''),
        dict(t='Fisión del uranio', enun=r'Cada fisión de U-235 libera unos 200 MeV. ¿Cuánta energía da 1 g de U-235?',
             sol=r'''<p>Núcleos: \(\frac{1}{235}\cdot6{,}022\cdot10^{23}\approx2{,}56\cdot10^{21}\). \(E=2{,}56\cdot10^{21}\cdot200\cdot1{,}602\cdot10^{-13}\) J.</p><p class="sol-ok">\(E\approx8{,}2\cdot10^{10}\) J, lo que dan unas 2 toneladas de petróleo.</p>'''),
    ],
    test=[
        dict(q='En una desintegración β⁻, el número atómico…', o=[
            ('Aumenta en 1', True, 'Un neutrón pasa a protón.'),
            ('Disminuye en 2', False, 'Eso es α.'),
            ('No cambia', False, 'Eso es γ.'),
            ('Disminuye en 1', False, 'Eso es β⁺.')]),
        dict(q='La masa de un núcleo es…', o=[
            ('Menor que la suma de sus nucleones', True, 'La diferencia es la energía de enlace.'),
            ('Igual a la suma', False, 'Hay defecto de masa.'),
            ('Mayor', False, 'Es menor.'),
            ('Cero', False, 'No.')]),
        dict(q='Tras 4 periodos de semidesintegración queda…', o=[
            ('1/16 de la muestra', True, '\\((1/2)^4\\).'),
            ('1/4', False, 'Eso es tras 2.'),
            ('1/8', False, 'Eso es tras 3.'),
            ('Nada', False, 'Nunca llega a cero exacto.')]),
        dict(q='El protón está formado por…', o=[
            ('Dos quarks u y un quark d', True, 'Carga \\(\\frac23+\\frac23-\\frac13=1\\).'),
            ('Un electrón y un neutrón', False, 'No.'),
            ('Es elemental', False, 'Tiene estructura de quarks.'),
            ('Dos d y un u', False, 'Ese es el neutrón.')]),
    ],
    trucos=['Ajusta reacciones sumando arriba (A) y abajo (Z) a cada lado.', 'Usa \\(1\\ \\mathrm u\\to931{,}5\\) MeV para ahorrar potencias de 10.', 'Masa, número de núcleos y actividad decaen igual: usa el que te den.'],
    errores=['Confundir \\(\\lambda\\) (constante) con la longitud de onda.', 'Olvidar pasar el tiempo a las mismas unidades que \\(T_{1/2}\\).', 'Restar masas al revés (la energía saldría negativa).'],
    videos=[('deQa2banAt0', 'Física nuclear 3 · Cinética de la desintegración radiactiva', 'AntonioProfe'),
            ('NMXgIFpSst8', 'El modelo estándar de física de partículas', 'Instituto de Física Teórica IFT')],
    mas=r'''<p>El tecnecio-99m, con un periodo de unas 6 horas, se usa en miles de gammagrafías al día: dura lo justo para la prueba y luego desaparece. En la PAU de Murcia de 2025 se pedía calcular cuánto tiempo se puede guardar una dosis antes de administrarla.</p>''',
)
