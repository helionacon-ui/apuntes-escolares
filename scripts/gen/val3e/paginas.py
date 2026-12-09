"""Páginas fijas de la guía de Educación en Valores Cívicos y Éticos (3.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Ética', '01', ['Moral: normas · ética: reflexión sobre ellas', 'Dignidad, libertad, responsabilidad · hechos → valores → opciones']),
    ('Emociones', '02', ['Alegría, tristeza, miedo, ira, asco, sorpresa', 'Asertivo: digo lo que pienso respetando · celos ≠ amor']),
    ('Teorías', '03', ['Heteronomía → autonomía · normas morales, jurídicas, sociales', 'Aristóteles virtud · Kant deber · utilitarismo consecuencias']),
    ('Digital', '04', ['Huella digital · permiso para fotos ajenas', 'Ciberacoso: pruebas y contarlo · 017 · comprobar antes de compartir']),
    ('Derechos humanos', '05', ['1789 · 1948 Declaración Universal · 1989 Derechos del Niño', 'Universales, inalienables, indivisibles · 3 generaciones']),
    ('Democracia', '06', ['Separación de poderes · Estado de derecho', 'Constitución 1978 · Estatuto de Murcia 1982']),
    ('Igualdad', '07', ['Voto femenino 1931 · art. 14', 'Brecha salarial · techo de cristal · corresponsabilidad · 016']),
    ('Diversidad', '08', ['Estereotipo → prejuicio → discriminación', 'Inclusión · interculturalidad · aporofobia']),
    ('Convivencia', '09', ['Negociar: gano-ganas · mediación neutral', 'Acoso: repetido + desequilibrio + intención · 116 111']),
    ('Justicia', '10', ['Igualdad vs. equidad · Estado del bienestar', 'Directos (IRPF) e indirectos (IVA) · progresividad']),
    ('Clima', '11', ['CO₂ · mitigación y adaptación · París 2015', 'Antropo-, bio-, ecocentrismo · Mar Menor, Ley 19/2022']),
    ('Consumo', '12', ['Reducir > reutilizar > reparar > reciclar', '17 ODS (2015) · animales, seres sintientes']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para pensar y practicar los valores cívicos y éticos en 3.º de ESO: conocerse, convivir en democracia y cuidar el planeta.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
