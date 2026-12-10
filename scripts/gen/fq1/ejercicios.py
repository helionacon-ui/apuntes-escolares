from ej import *

E = {
    1: [
        num('Moles en 36 g de agua (M = 18 g/mol).', 2, ['n = m/M.'], ['36 / 18 = 2 mol.'], u='mol'),
        num('Masa molar del CO₂ (C = 12, O = 16).', 44, ['Suma las masas atómicas.'], ['12 + 2·16 = 44 g/mol.'], u='g/mol'),
        num('Porcentaje de hidrógeno en el agua (2 decimales).', 11.11, ['2 g de H en 18 g.'], ['2/18 · 100 = 11,11 %.'], tol=0.02, u='%'),
    ],
    2: [
        num('2 mol de gas a 300 K y 1 atm. Volumen (L). R = 0,082.', 49.2, ['V = nRT/p.'], ['2 · 0,082 · 300 = 49,2 L.'], tol=0.05, u='L'),
        num('25 °C en kelvin.', 298, ['Suma 273.'], ['298 K.'], u='K'),
        num('Diluyes 100 mL de disolución 0,5 M hasta 0,1 M. Volumen final (mL).', 500, ['M₁V₁ = M₂V₂.'], ['0,5 · 100 / 0,1 = 500 mL.'], u='mL'),
    ],
    3: [
        num('Neutrones del cloro-35 (Z = 17).', 18, ['N = A − Z.'], ['35 − 17 = 18.']),
        num('Valor máximo de l para n = 3.', 2, ['l va de 0 a n − 1.'], ['l = 0, 1, 2: máximo 2 (orbitales d).']),
        opc('¿Qué elemento es el más electronegativo?', ['flúor', 'cesio', 'hierro'], 0, ['Arriba a la derecha.'], ['Flúor.']),
    ],
    4: [
        rel('Tipo de enlace.', [('NaCl', 'iónico'), ('Cl₂', 'covalente apolar'), ('HCl', 'covalente polar'), ('Cu', 'metálico')], ['Diferencia de electronegatividad.'], ['NaCl iónico; Cl₂ apolar; HCl polar; Cu metálico.']),
        rel('Geometría (TRPECV).', [('CH₄', 'tetraédrica'), ('H₂O', 'angular'), ('NH₃', 'piramidal'), ('CO₂', 'lineal')], ['Pares libres deforman.'], ['CH₄ tetraédrica, H₂O angular, NH₃ piramidal, CO₂ lineal.']),
        opc('El agua hierve a 100 °C (mucho más de lo esperado) por…', ['los puentes de hidrógeno', 'su masa molar alta', 'el enlace iónico'], 0, ['Fuerzas intermoleculares.'], ['Puentes de hidrógeno.']),
    ],
    5: [
        num('2 H₂ + O₂ → 2 H₂O. ¿Gramos de agua con 4 g de H₂? (H = 1, O = 16)', 36, ['4 g H₂ = 2 mol.'], ['2 mol H₂ → 2 mol H₂O.', '2 · 18 = 36 g.'], u='g'),
        num('Teóricamente se obtienen 50 g y se recogen 40 g. Rendimiento (%).', 80, ['real/teórico · 100.'], ['40/50 · 100 = 80 %.'], u='%'),
        opc('Con 3 mol de H₂ y 1 mol de O₂ (2 H₂ + O₂ → 2 H₂O), el reactivo limitante es…', ['O₂', 'H₂', 'ninguno'], 0, ['1 mol de O₂ solo gasta 2 de H₂.'], ['El O₂: sobra 1 mol de H₂.']),
    ],
    6: [
        rel('Nombra.', [('CH₃–CH₂–OH', 'etanol'), ('CH₃–CH₃', 'etano'), ('CH₂=CH₂', 'eteno'), ('CH₃–CO–CH₃', 'propanona')], ['-ol alcohol; -ona cetona.'], ['Etanol, etano, eteno y propanona.']),
        opc('Butano y metilpropano (C₄H₁₀) son isómeros de…', ['cadena', 'función', 'posición'], 0, ['Misma fórmula, distinta cadena.'], ['De cadena.']),
        huecos('Combustión completa de un hidrocarburo: produce [[CO₂]] y [[H₂O]].', ['Con oxígeno.'], ['CO₂ + H₂O + energía.'], sel=True, extra=['CO', 'H₂']),
    ],
    7: [
        num('Un coche pasa de 0 a 20 m/s en 5 s. Aceleración.', 4, ['a = Δv/t.'], ['20/5 = 4 m/s².'], u='m/s²'),
        num('¿Qué distancia recorre en esos 5 s?', 50, ['x = ½at².'], ['½ · 4 · 25 = 50 m.'], u='m'),
        num('90 km/h en m/s.', 25, ['Divide entre 3,6.'], ['90/3,6 = 25 m/s.'], u='m/s'),
    ],
    8: [
        num('Alcance de un tiro con v₀ = 20 m/s y 45° (g = 9,8).', 40.8, ['R = v₀² sen 2α / g.'], ['400 · 1 / 9,8 ≈ 40,8 m.'], tol=0.1, u='m'),
        num('MCU con ω = 2 rad/s y R = 3 m. Velocidad lineal.', 6, ['v = ωR.'], ['2 · 3 = 6 m/s.'], u='m/s'),
        num('Periodo de un movimiento de f = 50 Hz.', 0.02, ['T = 1/f.'], ['1/50 = 0,02 s.'], tol=0.0005, u='s'),
    ],
    9: [
        num('Fuerza neta de 20 N sobre 10 kg. Aceleración.', 2, ['a = F/m.'], ['2 m/s².'], u='m/s²'),
        num('Bloque de 5 kg en suelo horizontal, μ = 0,2. Fuerza de rozamiento (g = 9,8).', 9.8, ['Fᵣ = μN, N = mg.'], ['0,2 · 5 · 9,8 = 9,8 N.'], tol=0.01, u='N'),
        num('Un carro de 2 kg a 3 m/s choca con otro de 1 kg en reposo y quedan unidos. Velocidad final.', 2, ['Se conserva p.'], ['2 · 3 = 3 · v → v = 2 m/s.'], u='m/s'),
    ],
    10: [
        num('Coche de 1 000 kg a 20 m/s en una curva de 50 m. Fuerza centrípeta.', 8000, ['F = mv²/R.'], ['1 000 · 400 / 50 = 8 000 N.'], u='N'),
        num('Muelle de k = 500 N/m estirado 4 cm. Fuerza.', 20, ['F = kΔx (en metros).'], ['500 · 0,04 = 20 N.'], u='N'),
        num('Palanca: 100 N a 0,5 m del apoyo. ¿Qué fuerza equilibra a 2 m?', 25, ['F₁d₁ = F₂d₂.'], ['100 · 0,5 / 2 = 25 N.'], u='N'),
    ],
    11: [
        num('Fuerza de 50 N que forma 60° con un desplazamiento de 10 m. Trabajo.', 250, ['W = Fd cos α.'], ['50 · 10 · 0,5 = 250 J.'], u='J'),
        num('Velocidad al caer 5 m sin rozamiento (g = 9,8).', 9.9, ['mgh = ½mv².'], ['v = √(2 · 9,8 · 5) ≈ 9,9 m/s.'], tol=0.05, u='m/s'),
        num('Un motor hace 600 J en 2 s. Potencia.', 300, ['P = W/t.'], ['300 W.'], u='W'),
    ],
    12: [
        num('Calor para calentar 2 kg de agua 10 °C (c = 4 180 J/kg·K).', 83600, ['Q = mcΔT.'], ['2 · 4 180 · 10 = 83 600 J.'], u='J'),
        num('Un gas recibe 500 J de calor y hace 200 J de trabajo sobre el exterior. ΔU (J).', 300, ['ΔU = Q + W; el trabajo que sale es negativo.'], ['500 + (−200) = 300 J.'], u='J'),
        num('Mezclas 1 kg de agua a 80 °C con 1 kg a 20 °C. Temperatura final.', 50, ['Calor cedido = absorbido; masas iguales.'], ['(80 + 20)/2 = 50 °C.'], u='°C'),
    ],
}
