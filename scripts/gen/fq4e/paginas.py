"""Páginas fijas de la guía de Física y Química (4.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Átomo', '01', ['Z = protones · A = protones + neutrones · isótopos', 'Moeller: 1s 2s 2p 3s 3p 4s 3d · grupo y periodo']),
    ('Enlace', '02', ['Iónico (metal + no metal) · covalente (no metales) · metálico', 'CO₂ dióxido de carbono · NaOH hidróxido de sodio · H₂SO₄']),
    ('Mol', '03', ['n = m / M · 1 mol = 6,022 · 10²³', 'g/L · % en masa · M = n / V(L)']),
    ('Carbono', '04', ['met, et, prop, but, pent · -ano, -eno, -ino', '-OH alcohol · -COOH ácido · C=O cetona']),
    ('Reacciones', '05', ['Ajustar con coeficientes · Lavoisier', 'Velocidad: T, concentración, superficie, catalizador']),
    ('Estequiometría', '06', ['g → mol → proporción → mol → g', 'Limitante: menor (moles ÷ coeficiente)']),
    ('Ácidos y combustión', '07', ['pH < 7 ácido · 7 neutro · > 7 básico', 'Ácido + base → sal + agua · combustible + O₂ → CO₂ + H₂O']),
    ('MRU y MRUA', '08', ['x = x₀ + v·t · v = v₀ + a·t', 'x = x₀ + v₀·t + ½·a·t² · km/h ÷ 3,6 = m/s']),
    ('Circular y gravedad', '09', ['ω = 2π/T · v = ω·r · a = v²/r', 'F = G·M·m/d² · P = m·g · caída libre a = g']),
    ('Newton', '10', ['Inercia · F = m·a · acción-reacción', 'Fr = μ·N']),
    ('Presión', '11', ['p = F/S · p = d·g·h · 1 atm = 101 300 Pa', 'Pascal: F₁/S₁ = F₂/S₂ · Arquímedes: E = d·V·g']),
    ('Energía', '12', ['W = F·d · P = W/t · Ec = ½mv² · Ep = mgh', 'Q = m·c·ΔT · conducción, convección, radiación']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender la Física y Química de 4.º de ESO desde cero: del átomo y las reacciones al movimiento, las fuerzas y la energía.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
