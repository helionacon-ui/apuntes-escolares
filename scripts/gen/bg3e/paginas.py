"""Páginas fijas de la guía de Biología y Geología (3.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Método', '01', ['Pregunta → hipótesis → experimento → datos → conclusión', 'Variable independiente (eje X), dependiente, controladas · grupo control']),
    ('Organización', '02', ['Célula → tejido → órgano → aparato → organismo', 'Tejidos: epitelial, conectivo, muscular, nervioso']),
    ('Alimentación', '03', ['Hidratos 4 · proteínas 4 · grasas 9 kcal/g', 'Plato: ½ verduras, ¼ cereales, ¼ proteínas']),
    ('Digestivo', '04', ['Boca → esófago → estómago → intestinos', 'Bilis (hígado) emulsiona · absorción en vellosidades']),
    ('Circulación', '05', ['Alveolos: O₂ ⇄ CO₂ · 4 cavidades', 'Arterias salen · venas vuelven · doble y completa']),
    ('Excreción', '06', ['Riñón → uréter → vejiga → uretra', 'Nefrona: filtración, reabsorción, secreción']),
    ('Nervioso', '07', ['Estímulo → receptor → centro → efector', 'Reflejo: médula · cerebelo: equilibrio']),
    ('Hormonas y locomotor', '08', ['Insulina baja la glucosa · hipófisis manda', 'Tendón músculo-hueso · ligamento hueso-hueso']),
    ('Reproducción', '09', ['Gametos 23 · cigoto 46 · trompa', 'Preservativo: también previene ITS']),
    ('Salud', '10', ['Antibióticos solo contra bacterias', 'Vacuna = memoria · inmunidad de grupo 1 − 1/R₀']),
    ('Relieve y riesgos', '11', ['Meteorización, erosión, transporte, sedimentación', 'Riesgo = peligrosidad × exposición × vulnerabilidad']),
    ('Ecología', '12', ['Productores, consumidores, descomponedores · regla del 10 %', 'Mar Menor: nitratos → algas → sin oxígeno']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Biología y Geología de 3.º de ESO: el cuerpo humano y sus funciones, alimentación, salud y enfermedad, relieve y ecosistemas.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
