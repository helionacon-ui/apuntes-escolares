"""Páginas fijas de la guía de Economía (1.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Escasez', '01', ['Coste de oportunidad: la mejor alternativa sacrificada', 'FPP: dentro ineficiente, sobre eficiente, fuera inalcanzable']),
    ('Decisiones', '02', ['Seguir mientras beneficio marginal ≥ coste marginal', 'Sesgos: anclaje, coste hundido, rebaño, presente, aversión a la pérdida']),
    ('Producción', '03', ['CT = CF + CV · CMe = CT / q · CMg = ΔCT / Δq', 'Umbral q* = CF / (p − CVu) · productividad = producción / factor']),
    ('Mercado', '04', ['Equilibrio: Qd = Qo', 'Precio máximo → escasez · precio mínimo → excedentes']),
    ('Elasticidad', '05', ['E = %ΔQ / %Δp · |E| > 1 elástica', 'Inelástica: subir precio sube el ingreso · renta y cruzada']),
    ('Fallos', '06', ['Competencia perfecta · monopolística · oligopolio · monopolio', 'Externalidad negativa → de más · bien público: no excluible, no rival']),
    ('PIB', '07', ['PIB = C + I + G + X − M', 'Real = nominal / deflactor × 100 · per cápita = PIB / población']),
    ('Trabajo', '08', ['Activos = ocupados + parados', 'Paro = parados / activos · actividad y empleo sobre 16 o más']),
    ('Dinero', '09', ['Inflación = ΔIPC / IPC · objetivo BCE 2 %', 'Interés real ≈ nominal − inflación']),
    ('Sector público', '10', ['Directos (IRPF) · indirectos (IVA 21/10/4 %)', 'Tipo medio = impuesto / renta · déficit → deuda']),
    ('Economía abierta', '11', ['Ventaja comparativa: menor coste de oportunidad', 'Euro apreciado: exportaciones más caras fuera']),
    ('Finanzas', '12', ['Cₙ = C (1 + i)ⁿ · regla del 72', 'Cuota = C · i / (1 − (1 + i)⁻ⁿ) · compara por TAE']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender la Economía de 1.º de Bachillerato desde cero: decisiones, mercados, macroeconomía, políticas económicas, economía abierta y finanzas personales.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
