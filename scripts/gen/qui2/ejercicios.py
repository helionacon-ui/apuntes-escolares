from ej import *

E = {
    1: [
        num('¿Cuántos electrones caben como máximo en un subnivel d?', 10, ['l = 2: 5 orbitales.'], ['5 orbitales · 2 = 10.']),
        num('Energía (eV) del salto n = 2 → n = 1 en el hidrógeno.', 10.2, ['Eₙ = −13,6/n².'], ['E₁ = −13,6; E₂ = −3,4.', 'ΔE = 10,2 eV.'], tol=0.05, u='eV'),
        opc('Configuración del Fe³⁺ (Z = 26).', ['[Ar] 3d⁵', '[Ar] 4s² 3d³', '[Ar] 3d⁶'], 0, ['Se quitan primero los 4s.'], ['Fe: [Ar] 4s² 3d⁶ → Fe³⁺: [Ar] 3d⁵.']),
    ],
    2: [
        orden('Ordena de mayor a menor radio (isoelectrónicos).', ['O²⁻', 'F⁻', 'Na⁺', 'Mg²⁺'], ['Más protones atraen más.'], ['O²⁻ > F⁻ > Na⁺ > Mg²⁺.']),
        opc('¿Cuál tiene mayor energía de ionización?', ['Cl', 'Na', 'K'], 0, ['Arriba a la derecha.'], ['Cl.']),
        num('Grupo de un elemento con valencia 3s² 3p⁵.', 17, ['7 electrones de valencia en s y p.'], ['Grupo 17 (halógenos).']),
    ],
    3: [
        rel('Hibridación del átomo central.', [('BeCl₂', 'sp'), ('BF₃', 'sp²'), ('CH₄', 'sp³')], ['Lineal, trigonal, tetraédrica.'], ['sp, sp², sp³.']),
        opc('El CO₂ tiene enlaces polares pero la molécula es…', ['apolar, porque es lineal y simétrica', 'polar', 'iónica'], 0, ['Los dipolos se anulan.'], ['Apolar.']),
        orden('Ordena las fuerzas intermoleculares de más débil a más fuerte.', ['Dispersión (London)', 'Dipolo-dipolo', 'Puentes de hidrógeno'], ['Puentes: H con F, O, N.'], ['Dispersión < dipolo-dipolo < puentes de H.']),
    ],
    4: [
        num('C + O₂ → CO₂ tiene ΔH = −393,5 kJ. ¿ΔH de 2 CO₂ → 2 C + 2 O₂?', 787, ['Invertir cambia el signo; multiplicar multiplica.'], ['−(−393,5) · 2 = +787 kJ.'], tol=0.5, u='kJ'),
        num('A → B: ΔH = −100 kJ; B → C: ΔH = +30 kJ. ¿ΔH de A → C?', -70, ['Ley de Hess.'], ['−100 + 30 = −70 kJ.'], u='kJ'),
        num('H₂ + Cl₂ → 2 HCl. E(H–H) = 436, E(Cl–Cl) = 243, E(H–Cl) = 432 kJ/mol. ΔH aproximada.', -185, ['Rotos − formados.'], ['436 + 243 = 679.', '2 · 432 = 864.', '679 − 864 = −185 kJ.'], u='kJ'),
    ],
    5: [
        num('ΔH = −100 kJ, ΔS = −0,2 kJ/K, T = 300 K. ΔG (kJ).', -40, ['ΔG = ΔH − TΔS.'], ['−100 − 300·(−0,2) = −100 + 60 = −40 kJ: espontánea.'], u='kJ'),
        num('ΔH = +50 kJ y ΔS = +0,1 kJ/K. ¿A partir de qué temperatura es espontánea?', 500, ['T = ΔH/ΔS.'], ['50/0,1 = 500 K.'], u='K'),
        rel('¿Cuándo es espontánea?', [('ΔH < 0, ΔS > 0', 'siempre'), ('ΔH > 0, ΔS < 0', 'nunca'), ('ΔH < 0, ΔS < 0', 'a temperatura baja'), ('ΔH > 0, ΔS > 0', 'a temperatura alta')], ['Mira el signo de ΔH − TΔS.'], ['Siempre, nunca, T baja y T alta.']),
    ],
    6: [
        num('Al duplicar [A], la velocidad se multiplica por 4. Orden respecto de A.', 2, ['2ⁿ = 4.'], ['n = 2.']),
        opc('Unidades de k para una reacción de orden 1.', ['s⁻¹', 'L·mol⁻¹·s⁻¹', 'mol·L⁻¹·s⁻¹'], 0, ['v = k[A].'], ['s⁻¹.']),
        vf('Un catalizador…', [('baja la energía de activación', True), ('acelera la reacción en los dos sentidos', True), ('cambia ΔH', False), ('desplaza el equilibrio', False)], ['No cambia la termodinámica.'], ['Baja Eₐ y acelera ambos sentidos; no cambia ΔH ni K.']),
    ],
    7: [
        num('N₂ + 3 H₂ ⇌ 2 NH₃ con [N₂] = 1, [H₂] = 1, [NH₃] = 2 M. Kc.', 4, ['Kc = [NH₃]² / ([N₂][H₂]³).'], ['4 / (1 · 1) = 4.']),
        num('Δn (gases) de esa reacción.', -2, ['Productos − reactivos.'], ['2 − 4 = −2.']),
        opc('Si aumentas la presión, ese equilibrio…', ['se desplaza hacia el NH₃ (menos moles de gas)', 'se desplaza a la izquierda', 'no cambia'], 0, ['Le Chatelier.'], ['Hacia la derecha: 2 moles frente a 4.']),
    ],
    8: [
        num('Sal AB con solubilidad s = 10⁻⁵ mol/L. Ks = 10ᵏ. ¿k?', -10, ['Ks = s².'], ['(10⁻⁵)² = 10⁻¹⁰.'], lab='k ='),
        num('s = 0,002 mol/L y M = 100 g/mol. Solubilidad en g/L.', 0.2, ['s · M.'], ['0,002 · 100 = 0,2 g/L.'], tol=0.001, u='g/L'),
        opc('Al añadir NaCl a una disolución saturada de AgCl, la solubilidad del AgCl…', ['disminuye (ion común)', 'aumenta', 'no cambia'], 0, ['Más Cl⁻.'], ['Disminuye.']),
    ],
    9: [
        num('pH de HCl 0,01 M.', 2, ['Ácido fuerte: [H₃O⁺] = c.'], ['−log 0,01 = 2.']),
        num('pH de un ácido débil 0,1 M con Ka = 10⁻⁵.', 3, ['x ≈ √(Ka·c).'], ['√(10⁻⁶) = 10⁻³.', 'pH = 3.']),
        rel('Carácter de la disolución de la sal.', [('NaCl', 'neutra'), ('CH₃COONa', 'básica'), ('NH₄Cl', 'ácida')], ['Hidrólisis del ion débil.'], ['NaCl neutra; acetato básica; amonio ácida.']),
    ],
    10: [
        num('Número de oxidación del Mn en MnO₄⁻.', 7, ['O = −2; carga total −1.'], ['x − 8 = −1 → x = +7.']),
        opc('El oxidante…', ['se reduce (gana electrones)', 'se oxida', 'no cambia'], 0, ['Oxida al otro.'], ['Se reduce.']),
        num('MnO₄⁻ → Mn²⁺ gana 5 e⁻; Fe²⁺ → Fe³⁺ pierde 1 e⁻. ¿Cuántos Fe²⁺ reaccionan por cada MnO₄⁻?', 5, ['Iguala electrones.'], ['5 Fe²⁺ por cada MnO₄⁻.']),
    ],
    11: [
        num('E°(Cu²⁺/Cu) = 0,34 V; E°(Zn²⁺/Zn) = −0,76 V. Fem de la pila Daniell.', 1.1, ['E° = cátodo − ánodo.'], ['0,34 − (−0,76) = 1,10 V.'], tol=0.005, u='V'),
        num('Electrólisis de Cu²⁺ con 2 A durante 9 650 s (M = 63,5; F = 96 485). Masa de Cu (g).', 6.35, ['m = ItM/(nF).'], ['2 · 9 650 · 63,5 / (2 · 96 485) ≈ 6,35 g.'], tol=0.02, u='g'),
        rel('Une cada electrodo de la pila.', [('ánodo', 'oxidación (polo −)'), ('cátodo', 'reducción (polo +)')], ['Vocal con vocal.'], ['Ánodo-oxidación; cátodo-reducción.']),
    ],
    12: [
        opc('Propeno + HBr (Markovnikov) da…', ['2-bromopropano', '1-bromopropano', 'propano'], 0, ['El H al carbono con más H.'], ['2-bromopropano.']),
        opc('cis- y trans-but-2-eno son isómeros…', ['geométricos', 'de función', 'ópticos'], 0, ['Doble enlace.'], ['Geométricos (cis/trans).']),
        rel('¿Polímero de adición o de condensación?', [('polietileno', 'adición'), ('PVC', 'adición'), ('nailon (poliamida)', 'condensación'), ('PET (poliéster)', 'condensación')], ['Condensación: se libera una molécula pequeña.'], ['Polietileno y PVC adición; nailon y PET condensación.']),
    ],
}
