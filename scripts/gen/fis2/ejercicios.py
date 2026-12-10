from ej import *

E = {
    1: [
        num('Si la distancia entre dos masas se duplica, ¿por qué factor se multiplica la fuerza gravitatoria?', 0.25, ['F ∝ 1/r².'], ['(1/2)² = 1/4 = 0,25.'], tol=0.001),
        num('g en la superficie = 9,8 m/s². ¿Cuánto vale g a una altura igual al radio terrestre (r = 2R)?', 2.45, ['g ∝ 1/r².'], ['9,8 / 4 = 2,45 m/s².'], tol=0.01, u='m/s²'),
        num('Un planeta tiene un radio orbital 4 veces mayor que otro. ¿Cuántas veces mayor es su periodo?', 8, ['Tercera ley de Kepler: T² ∝ r³.'], ['T ∝ r^(3/2) = 4^(3/2) = 8.']),
    ],
    2: [
        num('Velocidad de escape desde la superficie terrestre (km/s).', 11.2, ['Dato del tema.'], ['v_e = √(2GM/R) ≈ 11,2 km/s.'], tol=0.1, u='km/s'),
        opc('La energía mecánica de un satélite en órbita circular es…', ['negativa: E = −GMm/(2r)', 'positiva', 'cero'], 0, ['Está ligado al planeta.'], ['Negativa: E = −GMm/2r.']),
        num('¿Por qué número se multiplica la velocidad orbital (a ras de suelo) para obtener la de escape? (3 decimales)', 1.414, ['Compara √(GM/R) con √(2GM/R).'], ['v_e / v_o = √2 ≈ 1,414.'], tol=0.002),
    ],
    3: [
        num('Dos cargas de 1 µC separadas 0,3 m. Fuerza (N). k = 9·10⁹.', 0.1, ['F = k q₁q₂ / r².'], ['9·10⁹ · 10⁻¹² / 0,09 = 0,1 N.'], tol=0.001, u='N'),
        num('Potencial creado por q = 2 nC a 0,5 m (V).', 36, ['V = kq/r.'], ['9·10⁹ · 2·10⁻⁹ / 0,5 = 36 V.'], u='V'),
        num('Una carga de 2 µC va de V_A = 50 V a V_B = 10 V. Trabajo del campo (µJ).', 80, ['W = q(V_A − V_B).'], ['2 µC · 40 V = 80 µJ.'], u='µJ'),
    ],
    4: [
        num('Si una partícula entra perpendicular a B con el doble de velocidad, ¿por qué factor cambia el radio de su órbita?', 2, ['r = mv/(|q|B).'], ['r ∝ v: se duplica.']),
        num('Campo de un hilo con I = 10 A a d = 0,1 m (en µT). µ₀ = 4π·10⁻⁷.', 20, ['B = µ₀I / (2πd).'], ['2·10⁻⁷ · 10 / 0,1 = 2·10⁻⁵ T = 20 µT.'], u='µT'),
        opc('Una carga se mueve paralela a B. La fuerza magnética es…', ['nula', 'máxima', 'igual a qE'], 0, ['sen 0° = 0.'], ['F = qvB sen 0° = 0.']),
    ],
    5: [
        num('Transformador: N₁ = 1 000, N₂ = 50, V₁ = 230 V. ¿V₂?', 11.5, ['V₂/V₁ = N₂/N₁.'], ['230 · 50 / 1 000 = 11,5 V.'], tol=0.01, u='V'),
        num('Barra de 0,2 m a 3 m/s, perpendicular a B = 0,5 T. Fem inducida (V).', 0.3, ['ε = BLv.'], ['0,5 · 0,2 · 3 = 0,3 V.'], tol=0.001, u='V'),
        opc('Acercas el polo norte de un imán a una espira. La corriente inducida…', ['crea un norte enfrentado al imán (se opone al acercamiento)', 'crea un sur enfrentado', 'no aparece'], 0, ['Ley de Lenz.'], ['Se opone a la variación: repele al imán.']),
    ],
    6: [
        num('Periodo de un péndulo de 1 m (g = 9,8 m/s²).', 2.007, ['T = 2π√(L/g).'], ['2π · √(1/9,8) ≈ 2,007 s.'], tol=0.01, u='s'),
        num('Muelle k = 100 N/m, masa 1 kg, amplitud 0,05 m. Velocidad máxima.', 0.5, ['ω = √(k/m); v_max = Aω.'], ['ω = 10 rad/s.', 'v_max = 0,05 · 10 = 0,5 m/s.'], tol=0.001, u='m/s'),
        num('Energía de un oscilador con k = 200 N/m y A = 0,1 m.', 1, ['E = ½kA².'], ['½ · 200 · 0,01 = 1 J.'], u='J'),
    ],
    7: [
        num('Onda con λ = 0,5 m y f = 680 Hz. Velocidad de propagación.', 340, ['v = λf.'], ['0,5 · 680 = 340 m/s.'], u='m/s'),
        num('Nivel de intensidad de un sonido de I = 10⁻⁶ W/m² (dB).', 60, ['β = 10 log(I/I₀), I₀ = 10⁻¹².'], ['10 · log 10⁶ = 60 dB.'], u='dB'),
        num('Si te alejas al doble de distancia de una fuente puntual, la intensidad se multiplica por…', 0.25, ['I = P/(4πr²).'], ['1/2² = 0,25.'], tol=0.001),
    ],
    8: [
        num('La luz va a 2·10⁸ m/s en un vidrio. Índice de refracción.', 1.5, ['n = c/v.'], ['3·10⁸ / 2·10⁸ = 1,5.'], tol=0.001),
        num('Luz del aire (n = 1) al vidrio (n = 1,5) con 30°. Ángulo de refracción (°).', 19.47, ['n₁ sen θ₁ = n₂ sen θ₂.'], ['sen θ₂ = 0,5 / 1,5 = 0,333.', 'θ₂ ≈ 19,47°.'], tol=0.1, u='°'),
        num('Ángulo límite del agua (n = 1,33) al aire (°).', 48.75, ['sen θ_L = n₂/n₁.'], ['sen θ_L = 1/1,33 = 0,752.', 'θ_L ≈ 48,8°.'], tol=0.2, u='°'),
    ],
    9: [
        num('Potencia de una lente de f\' = 0,2 m (dioptrías).', 5, ['P = 1/f\'.'], ['1/0,2 = 5 D.'], u='D'),
        num('Lente convergente f\' = 10 cm, objeto en s = −30 cm. ¿s\' (cm)?', 15, ['1/s\' − 1/s = 1/f\'.'], ['1/s\' = 1/10 + 1/(−30) = 2/30.', 's\' = 15 cm (imagen real).'], u='cm'),
        opc('La miopía se corrige con lentes…', ['divergentes', 'convergentes', 'cilíndricas siempre'], 0, ['La imagen se forma delante de la retina.'], ['Divergentes.']),
    ],
    10: [
        num('Factor γ para v = 0,6c.', 1.25, ['γ = 1/√(1 − v²/c²).'], ['√(1 − 0,36) = 0,8.', 'γ = 1,25.'], tol=0.001),
        num('Un muon vive 2 µs en reposo. ¿Cuánto vive medido desde la Tierra si va a 0,6c? (µs)', 2.5, ['Δt = γΔt₀.'], ['1,25 · 2 = 2,5 µs.'], tol=0.001, u='µs'),
        num('Una nave de 10 m en reposo pasa a 0,8c. ¿Longitud medida desde fuera?', 6, ['L = L₀/γ.'], ['γ = 1/0,6.', 'L = 10 · 0,6 = 6 m.'], u='m'),
    ],
    11: [
        num('Fotones de 5 eV sobre un metal con W₀ = 2 eV. Energía cinética máxima (eV).', 3, ['hf = W₀ + E_c.'], ['5 − 2 = 3 eV.'], u='eV'),
        num('Con esos datos, potencial de frenado V₀ (V).', 3, ['E_c = eV₀.'], ['3 eV → 3 V.'], u='V'),
        opc('Si la luz tiene frecuencia menor que la umbral, aumentar su intensidad…', ['no arranca electrones', 'arranca más electrones', 'arranca electrones más rápidos'], 0, ['Cada fotón actúa solo.'], ['No hay emisión, por intensa que sea.']),
    ],
    12: [
        num('Neutrones del uranio-235 (Z = 92).', 143, ['N = A − Z.'], ['235 − 92 = 143.']),
        num('Fracción de núcleos que queda tras 3 periodos de semidesintegración.', 0.125, ['Cada periodo, la mitad.'], ['(1/2)³ = 1/8 = 0,125.'], tol=0.001),
        opc('En una desintegración α, el núcleo…', ['pierde 4 en A y 2 en Z', 'gana 1 en Z', 'no cambia A ni Z'], 0, ['Emite ⁴₂He.'], ['A − 4, Z − 2.']),
    ],
}
