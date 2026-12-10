from ej import *

E = {
    1: [
        num('Fuerza de 10 000 N sobre una sección de 50 mm². Tensión (MPa).', 200, ['1 MPa = 1 N/mm².'], ['10 000 / 50 = 200 MPa.'], u='MPa'),
        num('Una probeta de 200 mm se alarga 0,5 mm. Deformación unitaria.', 0.0025, ['ε = ΔL/L₀.'], ['0,5 / 200 = 0,0025.'], tol=0.00005),
        num('Átomos por celda en una red FCC.', 4, ['8 vértices · 1/8 + 6 caras · 1/2.'], ['1 + 3 = 4.']),
    ],
    2: [
        num('σ = 200 MPa produce ε = 0,001 en zona elástica. Módulo de Young (GPa).', 200, ['E = σ/ε.'], ['200 / 0,001 = 200 000 MPa = 200 GPa.'], u='GPa'),
        num('Vickers: F = 30 kp, diagonal media d = 0,5 mm. HV.', 222.48, ['HV = 1,854·F/d².'], ['1,854 · 30 / 0,25 = 222,5.'], tol=0.5),
        num('Charpy: m = 20 kg, h − h\' = 0,5 m, S = 0,8 cm². Resiliencia (J/cm²), g = 9,8.', 122.5, ['ρ = mg(h − h\')/S.'], ['20 · 9,8 · 0,5 = 98 J.', '98 / 0,8 = 122,5 J/cm².'], tol=0.1, u='J/cm²'),
    ],
    3: [
        num('Aleación C₀ = 40 %, C_L = 20 %, C_α = 60 %. Porcentaje de líquido.', 50, ['%L = (Cα − C₀)/(Cα − C_L)·100.'], ['(60 − 40)/(60 − 20) · 100 = 50 %.'], u='%'),
        num('% de carbono del punto eutectoide Fe-C.', 0.77, ['A 727 °C.'], ['0,77 % C (perlita).'], tol=0.005, u='%'),
        rel('Une cada tratamiento con su efecto.', [('temple', 'martensita, dura y frágil'), ('revenido', 'reduce la fragilidad tras el temple'), ('recocido', 'ablanda y elimina tensiones')], ['El revenido va después del temple.'], ['Temple, revenido y recocido.']),
    ],
    4: [
        num('Voladizo de 3 m con P = 2 kN en el extremo. Momento en el empotramiento (kN·m).', 6, ['M = P·L.'], ['2 · 3 = 6 kN·m.'], u='kN·m'),
        num('Viga biapoyada de 6 m con q = 4 kN/m. Flector máximo (kN·m).', 18, ['M máx = qL²/8.'], ['4 · 36 / 8 = 18 kN·m.'], u='kN·m'),
        num('Viga biapoyada con una carga de 10 kN en el centro. Reacción en cada apoyo (kN).', 5, ['Simetría.'], ['10 / 2 = 5 kN.'], u='kN'),
    ],
    5: [
        num('Rendimiento de Carnot entre 600 K y 300 K (%).', 50, ['η = 1 − T₂/T₁.'], ['1 − 0,5 = 0,5 = 50 %.'], u='%'),
        num('Proceso isobárico: p = 2·10⁵ Pa, ΔV = 0,01 m³. Trabajo (J).', 2000, ['W = pΔV.'], ['2·10⁵ · 0,01 = 2 000 J.'], u='J'),
        num('Una máquina absorbe 1 000 J y cede 600 J al foco frío. Rendimiento.', 0.4, ['η = 1 − Q₂/Q₁.'], ['1 − 0,6 = 0,4.'], tol=0.001),
    ],
    6: [
        num('Cilindro de D = 8 cm y carrera L = 9 cm. Cilindrada unitaria (cm³).', 452.4, ['Vu = πD²/4 · L.'], ['π · 64 / 4 · 9 ≈ 452,4 cm³.'], tol=0.5, u='cm³'),
        num('Vu = 450 cm³, Vc = 50 cm³. Relación de compresión.', 10, ['rc = (Vu + Vc)/Vc.'], ['500/50 = 10.']),
        num('Par de 150 N·m a 3 000 rpm. Potencia (kW).', 47.12, ['ω = 2πn/60.'], ['ω ≈ 314,16 rad/s.', 'P = 150 · 314,16 ≈ 47 124 W ≈ 47,1 kW.'], tol=0.1, u='kW'),
    ],
    7: [
        num('Un frigorífico extrae 300 J consumiendo 100 J. COP frigorífico.', 3, ['Q₂/W.'], ['300/100 = 3.']),
        num('Con esos datos, COP como bomba de calor.', 4, ['COP bomba = COP frig + 1.'], ['Q₁ = 400 J; 400/100 = 4.']),
        num('COP frigorífico ideal entre 300 K y 270 K.', 9, ['T₂/(T₁ − T₂).'], ['270/30 = 9.']),
    ],
    8: [
        num('Cilindro de D = 50 mm a 6 bar. Fuerza de avance (N).', 1178, ['F = p·πD²/4 con p en Pa.'], ['A = π · 0,05² / 4 ≈ 1,963·10⁻³ m².', '6·10⁵ · 1,963·10⁻³ ≈ 1 178 N.'], tol=3, u='N'),
        num('Prensa: 100 N sobre 10 cm². ¿Fuerza en el émbolo de 200 cm²?', 2000, ['Pascal: F₁/A₁ = F₂/A₂.'], ['100 · 200 / 10 = 2 000 N.'], u='N'),
        rel('Une cada válvula con su función lógica.', [('selectora', 'O'), ('de simultaneidad', 'Y')], ['Simultaneidad: las dos entradas.'], ['Selectora O; simultaneidad Y.']),
    ],
    9: [
        num('Tensión de pico 325,27 V. Valor eficaz.', 230, ['V = V₀/√2.'], ['325,27/1,414 ≈ 230 V.'], tol=0.5, u='V'),
        num('Reactancia de una bobina de 0,1 H a 50 Hz (Ω).', 31.42, ['X_L = 2πfL.'], ['2π · 50 · 0,1 ≈ 31,4 Ω.'], tol=0.05, u='Ω'),
        num('Circuito serie R = 30 Ω, X_L = 40 Ω. Impedancia.', 50, ['Z = √(R² + X²).'], ['√(900 + 1 600) = 50 Ω.'], u='Ω'),
    ],
    10: [
        num('1101₂ en decimal.', 13, ['8 + 4 + 0 + 1.'], ['13.']),
        num('1F₁₆ en decimal.', 31, ['1·16 + 15.'], ['31.']),
        opc('Por De Morgan, (a + b)‾ =', ['ā · b̄', 'ā + b̄', 'a · b'], 0, ['Cambia la operación y niega cada variable.'], ['ā · b̄.']),
    ],
    11: [
        num('Realimentación negativa con G = 10 y H = 1. Ganancia del lazo cerrado (3 decimales).', 0.909, ['M = G/(1 + GH).'], ['10/11 ≈ 0,909.'], tol=0.002),
        rel('¿Lazo abierto o cerrado?', [('tostadora con temporizador', 'abierto'), ('termostato de calefacción', 'cerrado'), ('lavadora de programa fijo', 'abierto'), ('control de crucero de un coche', 'cerrado')], ['¿Se mide la salida?'], ['Tostadora y lavadora: abierto; termostato y crucero: cerrado.']),
        num('M(0) = 0,9 con H = 1. Error ante escalón unitario.', 0.1, ['e = 1 − M(0).'], ['1 − 0,9 = 0,1.'], tol=0.001),
    ],
    12: [
        num('Cambiar luces ahorra 100 W durante 2 000 h/año a 0,15 €/kWh. Ahorro anual (€).', 30, ['kWh = 0,1 kW · 2 000 h.'], ['200 kWh · 0,15 = 30 €.'], u='€'),
        num('La inversión fue de 120 €. Años de amortización.', 4, ['Inversión / ahorro anual.'], ['120/30 = 4 años.'], u='años'),
        orden('Ordena la cadena de un sistema automático.', ['Sensores', 'Controlador (PLC)', 'Actuadores'], ['Medir, decidir, actuar.'], ['Sensores → controlador → actuadores.']),
    ],
}
