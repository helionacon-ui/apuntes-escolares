"""Páginas fijas de la guía de Empresa y Diseño de Modelos de Negocio (2.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('La empresa', '01', ['Valor añadido = ventas − compras externas · Knight: riesgo · Schumpeter: innovación · Galbraith: tecnoestructura',
                          'Autónomo y C. B.: resp. ilimitada · S. L.: desde 1 € · S. A.: 60 000 € (25 % desembolsado) · cooperativa: 1 socio, 1 voto']),
    ('Entorno y estrategia', '02', ['PESTEL · Porter: rivalidad, nuevos competidores, sustitutivos, proveedores, clientes',
                                    'DAFO: D y F internas, A y O externas · costes, diferenciación, enfoque · RSC: voluntaria, más allá de la ley']),
    ('Crecimiento', '03', ['Interno (inversión propia) / externo: fusión pura, absorción, adquisición, cooperación (joint venture, franquicia)',
                           'Vertical (atrás: proveedor; delante: cliente) · horizontal · Ansoff: penetración, mercados, productos, diversificación']),
    ('Innovación', '04', ['Incremental · radical · disruptiva · I+D+i · design thinking: empatizar, definir, idear, prototipar, testear',
                          'Lean Startup: crear (PMV) → medir → aprender → pivotar · pitch: problema, solución, cliente, ventaja, petición']),
    ('Canvas', '05', ['Cliente: segmentos, propuesta de valor, canales, relaciones, ingresos',
                      'Eficiencia: recursos, actividades, socios, costes · patrones: freemium, suscripción, plataforma, cebo y anzuelo']),
    ('Valor y mercado', '06', ['Perfil: trabajos, frustraciones, alegrías ↔ productos, aliviadores, creadores de alegrías',
                               'Cuota = ventas / mercado × 100 · mercado = clientes × frecuencia × precio · segmentación geo, demo, psico, conductual']),
    ('Marketing', '07', ['4 P · ciclo de vida: introducción, crecimiento, madurez, declive',
                         'p = c(1 + m) sobre coste · p = c / (1 − m) sobre precio · descremado / penetración · canal directo, corto, largo']),
    ('Personas', '08', ['Planificar, organizar, dirigir, controlar · lineal, funcional, staff, divisional, matricial, en red',
                        'Neto = bruto − retenciones · coste laboral = bruto + SS empresa · Maslow, Herzberg, McGregor']),
    ('Producción', '09', ['Productividad = Q / factor · variación = (P₁ − P₀)/P₀ · global = ∑pQ / ∑coste factores',
                          'Q* = CF / (p − cv) · B = (p − cv)Q − CF · producir o comprar: Q = CF / (pc − cv)']),
    ('Inversión y financiación', '10', ['VAN = −D + ∑Qₜ/(1+k)ᵗ > 0 · TIR: VAN = 0, aceptar si TIR > k · payback: fracción × 12 = meses',
                                        'Propia interna (reservas, amortizaciones) / externa (capital) · ajena largo (préstamo, leasing) / corto (proveedores, factoring)']),
    ('Patrimonio', '11', ['A = PN + P · ANC, AC (existencias, realizable, disponible) · PN · PNC · PC',
                          'Amortización = (V₀ − VR) / n · BAII − intereses = BAI − impuesto = BN']),
    ('Análisis', '12', ['FM = AC − PC · liquidez AC/PC · tesorería (R+D)/PC · garantía A/P · endeudamiento P/(PN+P)',
                        'RE = BAII/A · RF = BN/PN · apalancamiento positivo si RE > coste de la deuda']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar Empresa y Diseño de Modelos de Negocio de 2.º de Bachillerato desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos + 2 exámenes tipo PAU', '✔ Test en cada tema']))
