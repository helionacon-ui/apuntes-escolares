"""Páginas fijas de la guía de Valores Cívicos y Éticos (5.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Emociones', '01', ['Alegría, tristeza, miedo, enfado, asco, sorpresa', 'Para, respira, nombra, elige · empatía']),
    ('Valores', '02', ['Honestidad, respeto, responsabilidad, solidaridad', 'Dilema: qué pasa, opciones, consecuencias, decido']),
    ('Normas', '03', ['Casa, cole, leyes, juegos', 'Cada derecho va con un deber']),
    ('Digital', '04', ['Datos privados · contraseñas secretas', 'Ciberacoso: cuéntalo · bulos: no reenviar']),
    ('Derechos', '05', ['1948 Declaración Universal', '1989 Convención sobre los Derechos del Niño']),
    ('Democracia', '06', ['Constitución de 1978 · voto', 'Legislativo, ejecutivo, judicial']),
    ('Igualdad', '07', ['Sin estereotipos de género', 'Corresponsabilidad · 8 de marzo']),
    ('Diversidad', '08', ['Estereotipo → prejuicio → discriminación', 'Inclusión: que todos participen']),
    ('Convivencia', '09', ['Calmarse, escuchar, necesidades, acuerdo', 'Acoso: contarlo es proteger']),
    ('Justicia', '10', ['Igualdad = lo mismo · equidad = lo necesario', 'Solidaridad · bien común']),
    ('Planeta', '11', ['Cambio climático · Mar Menor', 'Reducir, reutilizar, reciclar']),
    ('Consumo', '12', ['¿Lo necesito o lo deseo?', 'Los animales sienten: nunca abandonar']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Educación en Valores Cívicos y Éticos de 5.º de Primaria: emociones, valores, normas, vida digital, derechos, democracia, igualdad, convivencia y cuidado del planeta.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
