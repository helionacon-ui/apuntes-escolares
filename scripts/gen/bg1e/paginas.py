"""Páginas fijas de la guía de Biología y Geología (1.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Método', '01', ['Pregunta → hipótesis → experimento → datos → conclusión', 'Variable independiente (eje X), dependiente, controladas · grupo control']),
    ('Universo', '02', ['Rotación 24 h: día/noche · traslación 365 d: año', 'Eje 23,5° → estaciones · 8 planetas · año luz = distancia']),
    ('Geosfera', '03', ['Mineral: sólido, natural, inorgánico, cristalino', 'Mohs 1-10 · rocas magmáticas, sedimentarias, metamórficas']),
    ('Aire y agua', '04', ['N₂ 78 %, O₂ 21 % · ozono en la estratosfera', '97 % agua salada · ciclo del agua']),
    ('Célula', '05', ['Nutrición, relación, reproducción', 'Procariota / eucariota · vegetal: pared, cloroplastos, vacuola']),
    ('Clasificación', '06', ['Reino, filo, clase, orden, familia, género, especie', 'Moneras, protoctistas, hongos, plantas, animales']),
    ('Microorganismos', '07', ['Bacterias, protozoos, algas, hongos', 'Virus: no son células · antibióticos solo contra bacterias']),
    ('Plantas', '08', ['Fotosíntesis: agua + CO₂ + luz → glucosa + O₂', 'Musgos, helechos · gimnospermas, angiospermas']),
    ('Invertebrados', '09', ['Poríferos, cnidarios, gusanos, moluscos, equinodermos', 'Artrópodos: insectos 6, arácnidos 8, crustáceos 10']),
    ('Vertebrados', '10', ['Peces, anfibios, reptiles, aves, mamíferos', 'Aves y mamíferos: temperatura constante']),
    ('Relieve y riesgos', '11', ['Meteorización, erosión, transporte, sedimentación', 'Riesgo = peligrosidad × exposición × vulnerabilidad']),
    ('Ecología', '12', ['Productores, consumidores, descomponedores · regla del 10 %', 'Mar Menor: nitratos → algas → sin oxígeno']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Biología y Geología de 1.º de ESO: el universo, minerales y rocas, atmósfera e hidrosfera, la célula, la clasificación y la biodiversidad (microorganismos, plantas y animales), el relieve y los ecosistemas.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
