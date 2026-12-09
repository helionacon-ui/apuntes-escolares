"""Páginas fijas de la guía de Geografía e Historia (1.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Mapas', '01', ['Latitud N/S desde el Ecuador · longitud E/O desde Greenwich', 'Escala 1:50 000 → 1 cm = 500 m']),
    ('Relieve', '02', ['Fuerzas internas (placas) y externas (erosión)', 'Cabo, golfo, península, laguna costera']),
    ('Clima', '03', ['Tiempo = hoy · clima = media de 30 años', 'Climograma: barras lluvia, línea temperatura']),
    ('Paisajes', '04', ['Zona cálida · templada · fría', 'Mediterráneo: verano seco, encina, palmito']),
    ('España y Murcia', '05', ['Meseta · Pirineos · Béticas · 3 vertientes', 'Segura · Revolcadores · Mar Menor']),
    ('Paleolítico', '06', ['Piedra tallada · nómadas · fuego · arte rupestre', 'Sima de las Palomas · Cueva de los Aviones']),
    ('Neolítico y Metales', '07', ['Agricultura · sedentarismo · piedra pulida', 'Cobre → bronce → hierro · El Argar (La Bastida)']),
    ('Mesopotamia y Egipto', '08', ['Escritura hacia 3200 a. C. · cuneiforme · jeroglíficos', 'Zigurat · faraón · pirámides · Nilo']),
    ('Grecia', '09', ['Polis · Atenas democracia · Esparta', 'Alejandro Magno · helenismo']),
    ('Roma', '10', ['753 a. C. · 509 a. C. República · 27 a. C. Augusto', '313 Milán · 380 oficial · 476 fin']),
    ('Hispania', '11', ['Íberos (El Cigarralejo) · 227 a. C. Qart Hadasht', '209 a. C. Carthago Nova · teatro romano']),
    ('Legado', '12', ['Dórico · jónico · corintio', 'Arco, bóveda, hormigón · latín y derecho']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Geografía e Historia de 1.º de ESO: el medio físico (mapas, relieve, clima, España y Murcia) y la historia de la Prehistoria a Roma, con Carthago Nova.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
