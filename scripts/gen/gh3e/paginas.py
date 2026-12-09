"""Páginas fijas de la guía de Geografía e Historia (3.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Población', '01', ['Natalidad, mortalidad, crecimiento natural (‰)', 'Pirámide progresiva / regresiva · envejecimiento']),
    ('Migraciones', '02', ['Emigración e inmigración · saldo migratorio', 'Causas: económicas, políticas, ambientales']),
    ('Ciudades', '03', ['Casco antiguo · ensanche · periferia', 'Plano irregular, ortogonal, radiocéntrico']),
    ('Economía', '04', ['Sectores primario, secundario, terciario', 'Economía de mercado, planificada, mixta']),
    ('Agricultura e industria', '05', ['Regadío murciano · trasvase Tajo-Segura · Mar Menor', 'Energías renovables y no renovables']),
    ('Servicios', '06', ['Comercio, transporte, turismo', 'Globalización · IDH · ODS']),
    ('Renacimiento', '07', ['Humanismo · imprenta (h. 1450) · antropocentrismo', 'Quattrocento Florencia · Cinquecento Roma']),
    ('Descubrimientos', '08', ['1492 Colón · 1494 Tordesillas · 1498 Gama · 1522 Elcano', 'Mayas, aztecas, incas · virreinatos']),
    ('Reformas', '09', ['1517 Lutero · Calvino · 1534 anglicanismo', 'Trento 1545-1563 · jesuitas']),
    ('Monarquía Hispánica', '10', ['1469 boda RR. CC. · 1492 Granada', 'Carlos I 1516 · Felipe II 1556 · Lepanto 1571 · 1588']),
    ('Siglo XVII', '11', ['Crisis · Treinta Años · Westfalia 1648', 'Luis XIV absoluto · Inglaterra 1689 · Newton']),
    ('Barroco', '12', ['Movimiento, emoción, claroscuro · Velázquez', 'Murcia: fachada de Bort · Salzillo']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender la Geografía e Historia de 3.º de ESO desde cero: población, ciudades y economía, y la Edad Moderna, del Renacimiento al Barroco.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
