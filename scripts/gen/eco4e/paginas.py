"""Páginas fijas de la guía de Economía y Emprendimiento (4.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Emprender', '01', ['Iniciativa, creatividad, resiliencia, equipo', 'Lluvia de ideas · SCAMPER · DAFO personal']),
    ('Escasez', '02', ['Coste de oportunidad = mejor alternativa', 'Familias, empresas y sector público · flujo circular']),
    ('Mercado', '03', ['Demanda baja con el precio · oferta sube', 'Precio cambia → movimiento · otra causa → desplazamiento']),
    ('Empresa', '04', ['Sectores primario, secundario, terciario', 'Autónomo (ilimitada) · SL desde 1 € · cooperativa: 1 socio, 1 voto']),
    ('PIB y empleo', '05', ['PIB per cápita = PIB / población', 'Tasa de paro = parados / activos · 100']),
    ('Dinero', '06', ['Pagar, contar, guardar', 'IPC · interés real ≈ nominal − inflación · BCE 2 %']),
    ('Impuestos', '07', ['Directos (IRPF) e indirectos (IVA 21 %)', 'Progresivo · Estado del bienestar']),
    ('Presupuesto', '08', ['Fijos y variables · necesidades y caprichos', 'Regla 50/30/20 · fondo de emergencia']),
    ('Finanzas', '09', ['C = C₀·(1 + i)ⁿ · TAE', 'Rentabilidad, riesgo, liquidez · nunca des claves']),
    ('Modelo de negocio', '10', ['Clientes → propuesta de valor', 'Lienzo de 9 bloques · DAFO del proyecto']),
    ('Plan económico', '11', ['Beneficio = ingresos − costes', 'Umbral = CF / (P − CVu) · financiación propia y ajena']),
    ('Validar y presentar', '12', ['Construir, medir, aprender', 'Externalidades · ODS · pitch de 3-5 minutos']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender Economía y Emprendimiento de 4.º de ESO desde cero: economía básica, finanzas personales y tu propio proyecto emprendedor.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
