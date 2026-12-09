"""Páginas fijas de la guía de Física y Química (2.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Medida', '01', ['SI: m, kg, s, K, A · factores de conversión', 'Ea = |medido − verdadero| · Er = Ea / verdadero']),
    ('Materia y gases', '02', ['d = m / V · fusión, vaporización, sublimación', 'P·V = cte · V/T = cte · T(K) = t + 273']),
    ('Mezclas', '03', ['Sustancia pura (elemento o compuesto) · mezcla homogénea o heterogénea', 'c = m soluto / V disolución (g/L) · filtrar, decantar, destilar']),
    ('Átomo', '04', ['Z = protones · A = protones + neutrones · isótopos', 'Grupos (columnas) y periodos (filas) · metales y no metales']),
    ('Reacciones', '05', ['Reactivos → productos · Lavoisier: la masa se conserva', 'Velocidad: T, concentración, superficie, catalizador']),
    ('Movimiento', '06', ['v = Δx / Δt · km/h ÷ 3,6 = m/s', 'MRU: x = x₀ + v·t · MRUA: v = v₀ + a·t']),
    ('Fuerzas', '07', ['F = k · Δl · P = m · g', 'Resultante: sumar, restar o Pitágoras']),
    ('Energía', '08', ['Ec = ½mv² · Ep = mgh · se conserva', 'Q = m·c·ΔT · conducción, convección, radiación']),
    ('Luz', '09', ['c ≈ 300 000 km/s · reflexión: i = r', 'Refracción: cambia de dirección al cambiar de medio']),
    ('Sonido', '10', ['v ≈ 340 m/s en el aire · necesita un medio', 'Tono (frecuencia, Hz) · intensidad (dB) · timbre']),
    ('Electricidad', '11', ['V = I · R · P = V · I · E = P · t', 'Serie R₁ + R₂ · paralelo 1/R = 1/R₁ + 1/R₂']),
    ('Ácidos y combustión', '12', ['pH < 7 ácido · 7 neutro · > 7 básico', 'Combustible + O₂ → CO₂ + H₂O']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Física y Química de 2.º de ESO: medida, materia, mezclas y disoluciones, átomo, reacciones, movimiento, fuerzas, energía, luz, sonido y electricidad.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
