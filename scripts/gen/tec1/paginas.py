"""Páginas fijas de la guía de Tecnología e Ingeniería I (1.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Proyectos', '01', ['Camino crítico: cadena más larga, holgura 0', 'Punto de equilibrio = costes fijos / (precio − coste variable)']),
    ('Documentación', '02', ['Europeo: planta debajo, perfil izquierdo a la derecha', 'Escala = dibujo / realidad · la cota es la medida real']),
    ('Materiales', '03', ['σ = F / S (N/mm² = MPa) · ε = ΔL / L₀', 'Hooke σ = E · ε · σ adm = Re / n']),
    ('Fabricación', '04', ['Conformar · mecanizar · unir · aditiva', 'Masa = volumen impreso × densidad (PLA 1,24 g/cm³)']),
    ('Transmisión', '05', ['n₁ · z₁ = n₂ · z₂ · n₁ · d₁ = n₂ · d₂ · i = n₂ / n₁', 'P = M · ω, ω = 2π n / 60 · η = P útil / P absorbida']),
    ('Transformación', '06', ['Cremallera: z · p por vuelta · husillo: paso × entradas', 'Biela-manivela: carrera = 2r']),
    ('Corriente continua', '07', ['V = I · R · serie R₁ + R₂ · paralelo R₁R₂ / (R₁ + R₂)', 'Kirchhoff: nudos ΣI = 0 · mallas Σε = ΣIR · P = V · I']),
    ('Máquinas CC', '08', ['V = E′ + Ri · I · arranque I = V / Ri', 'LED: R = (V − V LED) / I · transistor Ic = β · Ib']),
    ('Programación', '09', ['= asigna, == compara · % resto, // cociente', 'range(a, b) va de a a b − 1']),
    ('IoT y datos', '10', ['1 byte = 8 bits · t = tamaño / velocidad', 'Entropía ≈ L · log₂ N bits']),
    ('Automáticos', '11', ['Lazo cerrado: sensor + realimentación · error = consigna − medida', 'Histéresis: dos umbrales · A/D 10 bits: 0 a 1023']),
    ('Energía', '12', ['E (kWh) = P (kW) · t (h)', 'Pérdidas en la línea = I² · R → transporte a 400 y 220 kV']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender la Tecnología e Ingeniería I de 1.º de Bachillerato desde cero: proyectos, materiales, fabricación, mecanismos, electricidad, programación, control y energía.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
