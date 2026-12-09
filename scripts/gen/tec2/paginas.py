"""Páginas fijas de la guía de Tecnología e Ingeniería II (2.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('Materiales', '01', ['σ = F/S (N/mm² = MPa) · ε = ΔL/L₀ · σ = E·ε · ΔL = F·L/(S·E)',
                          'σ_adm = σ_e/n · acero E ≈ 210 GPa · aluminio ≈ 70 GPa · cobre ≈ 115 GPa']),
    ('Ensayos', '02', ['Brinell HB = 2F/[πD(D − √(D² − d²))] · Vickers HV = 1,854·F/d² · K = F/D²',
                       'Charpy: E = m·g·(h₀ − h₁) · ρ = E/S (J/cm²) · fatiga: curva de Wöhler']),
    ('Fases', '03', ['Palanca: %L = (C_α − C₀)/(C_α − C_L) · %α = (C₀ − C_L)/(C_α − C_L)',
                     'Fe-C: eutectoide 0,77 % C, 727 °C · temple, revenido, recocido, normalizado']),
    ('Estructuras', '04', ['ΣFx = 0 · ΣFy = 0 · ΣM = 0 · M máx donde V = 0',
                           'Biapoyada: P centro M = PL/4 · q repartida M = qL²/8 · voladizo M = PL']),
    ('Termodinámica', '05', ['Q₁ = W + Q₂ · η = W/Q₁ · Carnot η = 1 − T₂/T₁ (K) · Q = m·Pc',
                             'Ciclo Otto ideal η = 1 − 1/rc^(γ−1) · γ aire = 1,4']),
    ('Motores', '06', ['Vu = π·D²/4·L · VT = z·Vu · rc = (Vu + Vc)/Vc · P = M·ω · ω = 2πn/60',
                       '1 CV = 736 W · 4T: z·n/2 explosiones/min · 2T: z·n · consumo específico g/kWh']),
    ('Frío', '07', ['COP_f = Q₂/W · COP_bc = Q₁/W = COP_f + 1 · Q₁ = Q₂ + W',
                    'Ideal: COP_f = T₂/(T₁ − T₂) · COP_bc = T₁/(T₁ − T₂) · compresor, condensador, válvula, evaporador']),
    ('Neumática', '08', ['F = p·S · 1 bar = 0,1 N/mm² · retroceso S = π(D² − d²)/4',
                         'Aire libre = V·(p + p_atm)/p_atm · Pascal F₁/S₁ = F₂/S₂ · 3/2, 5/2, O (selectora), Y']),
    ('Alterna', '09', ['X_L = ωL · X_C = 1/(ωC) · Z = √(R² + X²) · I = V/Z · cos φ = R/Z',
                       'P = VI·cos φ (W) · Q = VI·sen φ (var) · S = VI (VA) · f₀ = 1/(2π√(LC))']),
    ('Digital', '10', ['a + a·b = a · a + ā·b = a + b · De Morgan: (a·b)̄ = ā + b̄, (a + b)̄ = ā·b̄',
                       'Karnaugh: grupos de 1, 2, 4, 8 · 2ⁿ casillas eliminan n variables · NAND universal']),
    ('Control', '11', ['M = G/(1 + G·H) · serie G₁·G₂ · paralelo G₁ + G₂',
                       'Estable: polos con parte real negativa · valor final = lím s·F(s) · error = 1 − M(0)']),
    ('Automatización', '12', ['Sensor → controlador (PLC, placa) → actuador · histéresis: dos umbrales',
                              'E = P·t · ahorro = ΔE·precio · amortización = inversión/ahorro anual']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar la Tecnología e Ingeniería II de 2.º de Bachillerato desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos + 2 exámenes tipo PAU', '✔ Test en cada tema']))
