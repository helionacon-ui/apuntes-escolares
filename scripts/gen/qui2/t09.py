from svgs import *
import math


def ph_fuerte(v):
    na, nb = 25 * 0.1, v * 0.1
    vt = 25 + v
    if abs(na - nb) < 1e-9:
        return 7
    if na > nb:
        return -math.log10((na - nb) / vt)
    return 14 + math.log10((nb - na) / vt)


def ph_debil(v):
    Ka, na, nb = 1.8e-5, 25 * 0.1, v * 0.1
    vt = 25 + v
    if v < 1e-9:
        c = 0.1
        h = (-Ka + math.sqrt(Ka * Ka + 4 * Ka * c)) / 2
        return -math.log10(h)
    if nb < na - 1e-9:
        return -math.log10(Ka) + math.log10(nb / (na - nb))
    if abs(nb - na) < 1e-9:
        oh = math.sqrt(1e-14 / Ka * na / vt)
        return 14 + math.log10(oh)
    return 14 + math.log10((nb - na) / vt)


def figs():
    P = Plot(400, 260, (0, 50), (0, 14), 38).axes([10, 25, 40], [2, 4, 7, 10, 12], 'V NaOH (mL)', 'pH')
    P.curve(ph_fuerte, 0, 50, AC, 3).curve(ph_debil, 0.01, 50, C4, 3, dash='6 4')
    P.dot(25, 7, AC, 5, 'pH = 7', 6, 14).dot(25, ph_debil(25), C4, 5, 'pH ≈ 8,7', -64, -8)
    P.label(4, 1.3, 'HCl', AC, 13, 'start', True).label(4, 3.9, 'CH₃COOH', C4, 13, 'start', True)
    f1 = P.render('Curvas de valoración de 25 mL de ácido 0,1 M con hidróxido de sodio 0,1 M')
    b = ''
    for k in range(15):
        x = 20 + k * 25
        hue = 0 if k < 3 else (30 if k < 6 else (120 if k < 8 else (220 if k < 11 else 270)))
        b += f'<rect x="{x}" y="30" width="24" height="40" fill="hsl({hue},70%,{55 if k != 7 else 50}%)"/>' + txt(x + 12, 90, str(k), FG, 12)
    ex = [(2.4, 'HCOOH 0,1 M'), (3.0, 'vinagre'), (7, 'agua'), (8.9, 'CH₃COONa'), (11, 'NH₃ 0,05 M'), (13, 'NaOH 0,1 M')]
    for k, (p, s) in enumerate(ex):
        x = 32 + p * 25
        b += line(x, 98, x, 120 + (k % 2) * 30, MU, 1.2) + txt(x, 134 + (k % 2) * 30, s, FG, 12)
    b += txt(60, 20, 'ácido', C4, 13, bold=True) + txt(350, 20, 'básico', AC, 13, bold=True)
    f2 = svg(410, 180, b, 'Escala de pH con ejemplos')
    return [('Valoración', f1, 'Ácido fuerte: el punto de equivalencia está en pH 7. Ácido débil: en pH básico, porque el acetato se hidroliza. A mitad de valoración, pH = pKa.'),
            ('Escala de pH', f2, 'Cada unidad de pH es un factor 10 en [H₃O⁺].')]


T = dict(
    n=9, id='acidobase', titulo='Ácidos y bases', bloque='Reacciones químicas', saberes=['B6', 'B7'],
    objetivo='Aplicar la teoría de Brønsted-Lowry, calcular el pH de ácidos y bases fuertes y débiles y de sales que se hidrolizan, y analizar valoraciones ácido-base.',
    flash=[
        'Brønsted-Lowry: ácido cede H⁺, base lo acepta. Pares conjugados HA/A⁻.',
        '\\(pH=-\\log[H_3O^+]\\); \\(pH+pOH=14\\) a 25 °C (\\(K_w=10^{-14}\\)).',
        'Débil: \\(K_a=\\frac{x^2}{c-x}\\); si \\(c/K_a&gt;400\\), \\(x\\approx\\sqrt{K_ac}\\).',
        '\\(K_a\\cdot K_b=K_w\\) para un par conjugado.',
        'Hidrólisis: sal de ácido débil → básica; de base débil → ácida; de fuertes → neutra.',
        'Valoración: \\(n_{H^+}=n_{OH^-}\\) en la equivalencia.',
    ],
    cero=[
        'El limón, el vinagre y el zumo gástrico son ácidos; la lejía y el bicarbonato, básicos. El pH es un número de 0 a 14 que mide cuánta acidez hay: 7 es neutro.',
        'Según Brønsted, un ácido es una sustancia que regala un protón (H⁺) y una base la que lo recoge. Cuando un ácido lo pierde se convierte en su base conjugada.',
        'Los ácidos fuertes se disocian del todo; los débiles, solo un poco. Para los débiles hay que resolver un equilibrio con su constante Ka.',
    ],
    fondo=[
        ('pH de ácidos y bases', r'''<div class="eqd">\[\mathrm{HA+H_2O\rightleftharpoons A^-+H_3O^+}\qquad K_a=\frac{[A^-][H_3O^+]}{[HA]}=\frac{c\alpha^2}{1-\alpha}\]</div><p>Fuertes: HCl, HNO₃, H₂SO₄ (1.ª), HClO₄, NaOH, KOH. Débiles: CH₃COOH, HCOOH, HF, NH₃.</p>'''),
        ('Hidrólisis de sales', r'''<p>El ion conjugado de un débil reacciona con el agua: \(\mathrm{CH_3COO^-+H_2O\rightleftharpoons CH_3COOH+OH^-}\), con \(K_h=K_w/K_a\).</p>
<div class="box key"><b>Idea clave</b> El NaHCO₃ es anfótero: el HCO₃⁻ puede ceder o aceptar un protón. En el estómago actúa como base y neutraliza el exceso de ácido.</div>'''),
        ('Valoraciones', r'''<div class="eqd">\[V_aM_a\cdot(\text{n.º }H^+)=V_bM_b\cdot(\text{n.º }OH^-)\]</div><p>El indicador se elige para que vire cerca del pH de equivalencia: fenolftaleína (8,2–10) para ácido débil con base fuerte.</p>
<div class="box trap"><b>Cuidado</b> Punto de equivalencia no es lo mismo que pH neutro.</div>'''),
    ],
    reel='q-t9-acidobase', sim=('ph', 'Calculadora de pH', 'Elige ácido o base, fuerte o débil, concentración y constante: verás el pH, el grado de disociación y la proporción de cada especie.'),
    ejemplos=[
        dict(t='Ácido fórmico', enun=r'Calcula el pH y el grado de disociación de HCOOH 0,1 M (\(K_a=1{,}8\cdot10^{-4}\)).',
             sol=r'''<p>\(\frac{x^2}{0{,}1-x}=1{,}8\cdot10^{-4}\Rightarrow x=4{,}15\cdot10^{-3}\).</p><p class="sol-ok">pH = 2,38; α = 4,2 %.</p>'''),
        dict(t='Amoniaco', enun=r'pH de NH₃ 0,05 M (\(K_b=1{,}8\cdot10^{-5}\)).',
             sol=r'''<p>\([OH^-]=9{,}40\cdot10^{-4}\); pOH = 3,03.</p><p class="sol-ok">pH = 10,97.</p>'''),
        dict(t='Hidrólisis del acetato', enun=r'pH de CH₃COONa 0,1 M (\(K_a\) del acético \(=1{,}8\cdot10^{-5}\)).',
             sol=r'''<p>\(K_h=10^{-14}/1{,}8\cdot10^{-5}=5{,}56\cdot10^{-10}\); \([OH^-]=\sqrt{5{,}56\cdot10^{-11}}=7{,}45\cdot10^{-6}\).</p><p class="sol-ok">pH = 8,87 (básico).</p>'''),
    ],
    test=[
        dict(q='La base conjugada del HCO₃⁻ es…', o=[
            ('CO₃²⁻', True, 'Pierde un H⁺.'),
            ('H₂CO₃', False, 'Ese es su ácido conjugado.'),
            ('OH⁻', False, 'No.'),
            ('CO₂', False, 'No.')]),
        dict(q='Una disolución de NH₄Cl es…', o=[
            ('Ácida', True, 'El NH₄⁺ se hidroliza dando H₃O⁺.'),
            ('Básica', False, 'El Cl⁻ no se hidroliza y el NH₄⁺ es ácido.'),
            ('Neutra', False, 'Viene de base débil.'),
            ('Depende de la cantidad', False, 'Siempre es ácida.')]),
        dict(q='pH de HCl 0,001 M…', o=[
            ('3', True, '−log 10⁻³.'),
            ('11', False, 'Eso sería NaOH 0,001 M.'),
            ('0,001', False, 'Eso es la concentración.'),
            ('1', False, 'No.')]),
        dict(q='Al valorar ácido acético con NaOH, en la equivalencia el pH es…', o=[
            ('Mayor que 7', True, 'Queda acetato, que es básico.'),
            ('7', False, 'Solo con ácido y base fuertes.'),
            ('Menor que 7', False, 'No.'),
            ('Igual a pKa', False, 'Eso es en la mitad.')]),
    ],
    trucos=['Comprueba la aproximación: si x &lt; 5 % de c, vale.', 'Base: calcula pOH primero.', 'Mitad de valoración de un débil: pH = pKa.'],
    errores=['Calcular pH de un débil como si fuera fuerte.', 'Olvidar que H₂SO₄ aporta 2 H⁺ en las valoraciones.', 'Decir que toda sal es neutra.'],
    videos=[('p6ya13Ue7qA', 'Cálculo de Ka y pH en un ácido débil', 'Angel Cuesta'),
            ('r1VqPRzdxok', 'Hidrólisis de sales y pH: ejercicio resuelto', 'Quantum Academia')],
    mas=r'''<p>La sangre se mantiene en pH 7,35–7,45 gracias al tampón H₂CO₃/HCO₃⁻. Un tampón es una mezcla de un ácido débil y su base conjugada que apenas cambia de pH al añadir un poco de ácido o de base.</p>''',
)
