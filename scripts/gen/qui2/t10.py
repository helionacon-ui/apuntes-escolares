from svgs import *


def figs():
    b = arrow_defs()
    b += f'<rect x="10" y="20" width="180" height="70" rx="10" fill="{C4}" opacity=".13" stroke="{C4}"/>' + txt(100, 48, 'OXIDACIÓN', C4, 15, bold=True) + txt(100, 74, 'pierde e⁻, sube n.º ox.', FG, 12)
    b += f'<rect x="220" y="20" width="180" height="70" rx="10" fill="{AC}" opacity=".13" stroke="{AC}"/>' + txt(310, 48, 'REDUCCIÓN', AC, 15, bold=True) + txt(310, 74, 'gana e⁻, baja n.º ox.', FG, 12)
    b += line(190, 55, 220, 55, C3, 3, arrow=True) + txt(205, 110, 'e⁻', C3, 15, bold=True)
    b += txt(100, 140, 'Fe²⁺ → Fe³⁺ + e⁻', C4, 14) + txt(310, 140, 'MnO₄⁻ + 8H⁺ + 5e⁻', AC, 14) + txt(310, 162, '→ Mn²⁺ + 4H₂O', AC, 14)
    b += txt(100, 190, 'reductor (se oxida)', MU, 12) + txt(310, 190, 'oxidante (se reduce)', MU, 12)
    f1 = svg(410, 205, b, 'Esquema de una reacción redox entre hierro dos y permanganato')
    b = ''
    lv = [(-3, 'NH₃'), (0, 'N₂'), (1, 'N₂O'), (2, 'NO'), (3, 'HNO₂'), (4, 'NO₂'), (5, 'HNO₃, NO₃⁻')]
    for k, (n, s) in enumerate(lv):
        y = 230 - (n + 3) * 25
        c = AC if n == 5 else (C6 if n == -3 else FG)
        b += line(70, y, 120, y, c, 3) + txt(60, y + 5, f'{n:+d}' if n else '0', c, 14, 'end', True) + txt(130, y + 5, s, c, 14, 'start')
    b += txt(300, 40, 'más oxidante', AC, 13, bold=True) + txt(300, 225, 'más reductor', C6, 13, bold=True)
    f2 = svg(410, 250, b, 'Números de oxidación del nitrógeno en distintos compuestos')
    return [('Pérdida y ganancia de electrones', f1, 'El reductor cede electrones y se oxida; el oxidante los capta y se reduce. Siempre van juntos.'),
            ('Escalera del nitrógeno', f2, 'El nitrógeno va de −3 a +5. El ácido nítrico está arriba: solo puede reducirse, por eso es un oxidante fuerte.')]


T = dict(
    n=10, id='redox', titulo='Reacciones redox: ajuste y valoraciones', bloque='Reacciones químicas', saberes=['B8'],
    objetivo='Asignar números de oxidación, identificar oxidante y reductor, ajustar reacciones por el método del ion-electrón en medio ácido y básico y resolver valoraciones redox.',
    flash=[
        'Oxidación: pierde e⁻ (sube n.º ox.). Reducción: gana e⁻ (baja n.º ox.).',
        'El oxidante se reduce; el reductor se oxida.',
        'Ion-electrón (ácido): ajusta O con H₂O, H con H⁺, carga con e⁻; iguala electrones y suma.',
        'Medio básico: ajusta como en ácido y añade OH⁻ a ambos lados para neutralizar H⁺.',
        'Valoración: moles de e⁻ cedidos = moles de e⁻ ganados.',
    ],
    cero=[
        'Cuando el hierro se oxida, el cobre se pone verde o la madera arde, hay electrones que pasan de una sustancia a otra. Son las reacciones redox.',
        'El número de oxidación es como una contabilidad de electrones: si sube, la sustancia ha perdido electrones (se oxida); si baja, los ha ganado (se reduce).',
        'Ajustarlas es más difícil que una reacción normal, porque hay que cuadrar también los electrones. El método del ion-electrón lo hace paso a paso.',
    ],
    fondo=[
        ('Números de oxidación', r'''<ul><li>Elementos libres: 0. Iones simples: su carga.</li><li>O: −2 (peróxidos −1); H: +1 (hidruros metálicos −1).</li><li>La suma en una molécula es 0; en un ion, su carga.</li></ul><p>En la pirita FeS₂, el hierro es +2 y el azufre −1. Al tostarla, \(\mathrm{4FeS_2+11O_2\to2Fe_2O_3+8SO_2}\), se oxidan Fe (+2→+3) y S (−1→+4).</p>'''),
        ('Método del ion-electrón', r'''<ol><li>Escribe las semirreacciones con las especies que cambian.</li><li>Ajusta los átomos distintos de O e H.</li><li>Ajusta O con H₂O y H con H⁺.</li><li>Ajusta la carga con electrones.</li><li>Multiplica para igualar electrones y suma.</li></ol><div class="eqd">\[\mathrm{3Cu+8HNO_3\to3Cu(NO_3)_2+2NO+4H_2O}\]</div>
<div class="box trap"><b>Cuidado</b> En la ecuación molecular, parte del HNO₃ actúa como ácido (forma nitrato) y solo una parte se reduce.</div>'''),
        ('Valoraciones redox', r'''<p>La permanganimetría usa KMnO₄, que es su propio indicador: violeta en exceso, incoloro como Mn²⁺. En la equivalencia: \(n_{ox}\cdot e^-_{ox}=n_{red}\cdot e^-_{red}\).</p>'''),
    ],
    reel='q-t10-redox', sim=('valoredox', 'Valoración con permanganato', 'Añade permanganato a una muestra de Fe²⁺: el color cambia en la equivalencia y el simulador calcula la concentración.'),
    ejemplos=[
        dict(t='Cobre y ácido nítrico', enun=r'Ajusta por ion-electrón: \(\mathrm{Cu+HNO_3\to Cu(NO_3)_2+NO+H_2O}\).',
             sol=r'''<p>Oxidación: \(\mathrm{Cu\to Cu^{2+}+2e^-}\) (×3). Reducción: \(\mathrm{NO_3^-+4H^++3e^-\to NO+2H_2O}\) (×2).</p><p>Iónica: \(\mathrm{3Cu+2NO_3^-+8H^+\to3Cu^{2+}+2NO+4H_2O}\).</p><p class="sol-ok">\(\mathrm{3Cu+8HNO_3\to3Cu(NO_3)_2+2NO+4H_2O}\).</p>'''),
        dict(t='Permanganato y hierro(II)', enun=r'20 mL de una disolución de Fe²⁺ gastan 15 mL de KMnO₄ 0,02 M en medio ácido. Halla [Fe²⁺].',
             sol=r'''<p>\(\mathrm{MnO_4^-+5Fe^{2+}+8H^+\to Mn^{2+}+5Fe^{3+}+4H_2O}\). \(n(\mathrm{MnO_4^-})=3\cdot10^{-4}\) mol ⇒ \(n(\mathrm{Fe^{2+}})=1{,}5\cdot10^{-3}\) mol.</p><p class="sol-ok">[Fe²⁺] = 0,075 M.</p>'''),
        dict(t='Tostación de la pirita', enun=r'En \(\mathrm{4FeS_2+11O_2\to2Fe_2O_3+8SO_2}\), indica qué se oxida y qué se reduce y cuántos electrones se transfieren por mol de FeS₂.',
             sol=r'''<p>Fe: +2→+3 (1 e⁻). Cada S: −1→+4 (5 e⁻), dos S: 10 e⁻. Total 11 e⁻ por FeS₂. El O₂ se reduce (0→−2): 11/4 mol O₂ × 4 e⁻ = 11 e⁻.</p><p class="sol-ok">Se oxidan Fe y S (11 e⁻ por FeS₂); el oxígeno se reduce.</p>'''),
    ],
    test=[
        dict(q='En el K₂Cr₂O₇, el número de oxidación del Cr es…', o=[
            ('+6', True, '2 + 2x − 14 = 0.'),
            ('+3', False, 'Ese es el del Cr³⁺.'),
            ('+7', False, 'No.'),
            ('+12', False, 'Son dos cromos.')]),
        dict(q='El oxidante…', o=[
            ('Gana electrones y se reduce', True, 'Oxida a otro.'),
            ('Pierde electrones', False, 'Ese es el reductor.'),
            ('Se oxida', False, 'Al revés.'),
            ('Siempre es el oxígeno', False, 'Hay muchos oxidantes.')]),
        dict(q='En medio ácido el oxígeno se ajusta con…', o=[
            ('H₂O', True, 'Y luego H con H⁺.'),
            ('O₂', False, 'No se añade O₂.'),
            ('OH⁻', False, 'Eso es en medio básico.'),
            ('e⁻', False, 'Los e⁻ ajustan carga.')]),
        dict(q='¿Cuántos electrones gana el MnO₄⁻ al pasar a Mn²⁺?', o=[
            ('5', True, '+7 → +2.'),
            ('2', False, 'Esa es la carga final.'),
            ('7', False, 'No llega a 0.'),
            ('3', False, 'Eso es hasta MnO₂.')]),
    ],
    trucos=['Comprueba al final átomos y cargas.', 'El permanganato en ácido siempre a Mn²⁺ (5 e⁻); el dicromato a Cr³⁺ (6 e⁻ por Cr₂O₇²⁻).', 'En medio básico, cambia H⁺ por H₂O y añade OH⁻ al otro lado.'],
    errores=['Ajustar O con O₂.', 'No igualar los electrones de las dos semirreacciones.', 'Olvidar los iones espectadores al pasar a la ecuación molecular.'],
    videos=[('leO0I_wyWmI', 'Ajustar una reacción redox en medio ácido: ion-electrón', 'profesor10demates'),
            ('6BPAwUbSKLg', 'Ajustar una reacción redox en medio ácido', 'La Academia 2.0')],
    mas=r'''<p>El método Winkler mide el oxígeno disuelto en el agua del Mar Menor con una cadena de reacciones redox: el O₂ oxida Mn(II), el Mn(III) oxida al yoduro y el yodo se valora con tiosulfato. Así se detectan los episodios de anoxia.</p>''',
)
