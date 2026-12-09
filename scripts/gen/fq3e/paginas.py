"""Páginas fijas de la guía de Física y Química (3.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Medida', '01', ['SI: m, kg, s, K, A, mol · factores de conversión', 'Ea = |medido − verdadero| · Er = Ea / verdadero']),
    ('Materia y gases', '02', ['d = m / V · fusión, vaporización, sublimación', 'P·V = cte · V/T = cte · P/T = cte · T(K) = t + 273']),
    ('Mol', '03', ['n = m / M · 1 mol = 6,022 · 10²³', 'g/L · % en masa · M = n / V(L)']),
    ('Átomo', '04', ['Z = protones · A = protones + neutrones · isótopos', 'Moeller: 1s 2s 2p 3s 3p 4s 3d · grupo y periodo']),
    ('Enlace', '05', ['Iónico (metal + no metal) · covalente (no metales) · metálico', 'CO₂ dióxido de carbono · NaOH hidróxido de sodio · H₂SO₄']),
    ('Reacciones', '06', ['Ajustar con coeficientes · Lavoisier', 'Velocidad: T, concentración, superficie, catalizador']),
    ('Ácidos y combustión', '07', ['pH < 7 ácido · 7 neutro · > 7 básico', 'Ácido + base → sal + agua · combustible + O₂ → CO₂ + H₂O']),
    ('MRU y MRUA', '08', ['x = x₀ + v·t · v = v₀ + a·t', 'x = x₀ + v₀·t + ½·a·t² · km/h ÷ 3,6 = m/s']),
    ('Fuerzas', '09', ['F = k · Δl · P = m · g', 'Resultante: sumar, restar o Pitágoras']),
    ('Electricidad', '10', ['V = I · R · P = V · I · E = P · t', 'Serie R₁ + R₂ · paralelo 1/R = 1/R₁ + 1/R₂']),
    ('Circular y gravedad', '11', ['ω = 2π/T · v = ω·r · a = v²/r', 'F = G·M·m/d² · P = m·g · caída libre a = g']),
    ('Energía', '12', ['W = F·d · P = W/t · Ec = ½mv² · Ep = mgh', 'Q = m·c·ΔT · conducción, convección, radiación']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Física y Química de 3.º de ESO: medida, materia y gases, disoluciones, átomo, enlace y formulación, reacciones, movimiento, fuerzas, electricidad, gravedad y energía.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
