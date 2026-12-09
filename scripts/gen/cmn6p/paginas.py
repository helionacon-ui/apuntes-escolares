"""Páginas fijas de la guía de Conocimiento del Medio (6.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Investigar', '01', ['Pregunta → hipótesis → experimento → datos → conclusión', 'Una sola variable · grupo de control']),
    ('Seres vivos', '02', ['Nutrición, relación, reproducción · célula', 'Reinos: animales, plantas, hongos, protoctistas, bacterias']),
    ('Nutrición', '03', ['Digestivo, respiratorio, circulatorio, excretor', 'Arterias salen del corazón · venas vuelven']),
    ('Relación y salud', '04', ['Sentidos → nervios → cerebro → músculos', 'Plato: ½ verduras y fruta, ¼ cereales, ¼ proteínas']),
    ('Ecosistemas', '05', ['Productor → consumidores · descomponedores', 'Mar Menor, Sierra Espuña, Calblanque']),
    ('Materia', '06', ['Sólido, líquido, gas · fusión, evaporación', 'Filtrar, imantar, evaporar, decantar, tamizar']),
    ('Energía', '07', ['Renovables: solar, eólica, hidráulica, biomasa', 'Luz: opaco, translúcido, transparente · sonido: vibración']),
    ('Electricidad', '08', ['Serie: un camino · paralelo: varios', 'Conductores (metales) · aislantes · imanes']),
    ('Tecnología', '09', ['Algoritmo · bucle · condicional · depurar', 'Contraseñas seguras · datos privados']),
    ('Planeta', '10', ['Rotación 24 h · traslación 365 días', 'Cambio climático · 17 ODS · 3 R']),
    ('Historia', '11', ['711 · 1266 · 1492 · 1700 · 1812', '1931 · 1936-39 · 1978 · 1982']),
    ('Sociedad', '12', ['Constitución 1978 · 3 poderes · 17 CC. AA.', 'Sectores primario, secundario, terciario']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para el Conocimiento del Medio de 6.º de Primaria: ciencia, cuerpo humano, ecosistemas, materia y energía, tecnología, planeta, historia y sociedad, con ejemplos de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
