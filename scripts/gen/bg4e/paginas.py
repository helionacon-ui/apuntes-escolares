"""Páginas fijas de la guía de Biología y Geología (4.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Método', '01', ['Pregunta → hipótesis → experimento → datos → conclusión', 'Variable independiente (eje X), dependiente, controladas · grupo control']),
    ('Célula', '02', ['Procariota (sin núcleo) · eucariota animal y vegetal', 'Mitocondria: energía · cloroplasto: fotosíntesis · ósmosis: se mueve el agua']),
    ('División', '03', ['Interfase (S: copia el ADN) · profase, metafase, anafase, telofase', 'Mitosis: 2 células 2n · meiosis: 4 células n · humanos 46 / 23']),
    ('ADN', '04', ['A-T, G-C · en ARN, A-U', 'Transcripción (núcleo) · traducción (ribosoma) · codón = 3 bases']),
    ('Mendel', '05', ['Aa × Aa → 3:1 · AaBb × AaBb → 9:3:3:1', 'Cruzamiento prueba con aa']),
    ('Herencia humana', '06', ['XX / XY · daltonismo y hemofilia ligados al X', 'AB0: A y B codominantes · mutaciones · PCR, CRISPR']),
    ('Evolución', '07', ['Lamarck (uso y herencia de lo adquirido) frente a Darwin (selección)', 'Pruebas: fósiles, homología, embriones, ADN']),
    ('Tiempo geológico', '08', ['Superposición · intersección · fósiles guía', 'Paleozoico 541 · Mesozoico 252 · Cenozoico 66 Ma']),
    ('Interior', '09', ['Ondas P (todo) y S (solo sólidos)', 'Corteza · Moho · manto · Gutenberg · núcleo']),
    ('Placas', '10', ['Wegener, Pangea · bordes divergente, convergente, transformante', 'África-Eurasia: Béticas · Lorca 2011']),
    ('Relieve y riesgos', '11', ['Meteorización, erosión, transporte, sedimentación', 'Riesgo = peligrosidad × exposición × vulnerabilidad']),
    ('Ecología', '12', ['Productores, consumidores, descomponedores · regla del 10 %', 'Mar Menor: nitratos → algas → sin oxígeno']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender la Biología y Geología de 4.º de ESO desde cero: de la célula y la genética a la tectónica y la ecología.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
