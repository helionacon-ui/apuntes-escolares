"""Páginas fijas de la guía de Biología, Geología y Ciencias Ambientales (1.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Método', '01', ['Hipótesis contrastable · variable independiente / dependiente / controladas', 'Grupo control, réplicas · correlación ≠ causalidad']),
    ('Ecosistemas', '02', ['Productores → consumidores → descomponedores · regla del 10 %', 'Ciclos C, N, P · eutrofización']),
    ('Sostenibilidad', '03', ['CO₂ > 420 ppm · invernadero ≠ ozono', 'Biodiversidad, invasoras, economía circular, huella']),
    ('Historia de la Tierra', '04', ['4540 Ma · superposición · fósil guía', 'C-14: semivida 5730 años · Paleo / Meso / Cenozoico']),
    ('Interior', '05', ['P (sólidos y líquidos) · S (solo sólidos)', 'Moho · Gutenberg 2900 km · Lehmann 5150 km · litosfera ≠ corteza']),
    ('Tectónica', '06', ['Wegener 1912 · pruebas · placas litosféricas', 'Divergente · convergente (subducción, colisión) · transformante']),
    ('Rocas', '07', ['Mineral: natural, inorgánico, cristalino · Mohs', 'Magmáticas · sedimentarias · metamórficas · ciclo de las rocas']),
    ('Riesgos', '08', ['Riesgo = P × E × V · magnitud ≠ intensidad', 'Lorca 2011 (5,1) · DANAs · medidas estructurales y no estructurales']),
    ('Nutrición animal', '09', ['Tejidos: epitelial, conjuntivo, muscular, nervioso', 'Respiración traqueal/branquial/pulmonar · amoniaco/urea/úrico']),
    ('Relación animal', '10', ['Receptor → coordinación → efector · sinapsis · hormonas', 'Asexual / sexual · desarrollo directo / metamorfosis']),
    ('Plantas', '11', ['Xilema (savia bruta) · floema (elaborada) · estomas', 'Fotosíntesis · auxinas, giberelinas, etileno, ABA · doble fecundación']),
    ('Microorganismos', '12', ['Bacterias (procariotas) · protoctistas · hongos', 'Virus (lítico / lisogénico) · viroides · priones · antibióticos']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender la Biología, Geología y Ciencias Ambientales de 1.º de Bachillerato desde cero: ecología, geología, fisiología animal y vegetal y microorganismos.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
