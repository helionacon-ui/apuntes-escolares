"""Páginas fijas de la guía de Geografía e Historia (2.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Fin de Roma', '01', ['476 fin de Roma · visigodos en Toledo', '589 Recaredo católico · 711 Guadalete · 713 Teodomiro']),
    ('Bizancio y carolingios', '02', ['Justiniano: derecho romano, Santa Sofía · 1453 fin', 'Carlomagno 800 · condados y marcas · Cisma 1054']),
    ('Islam', '03', ['622 Hégira · Corán · cinco pilares', 'Omeyas Damasco · abasíes Bagdad']),
    ('Al-Ándalus', '04', ['756 emirato · 929 califato · 1031 taifas · 1492', 'Murcia 825 · Ibn Mardanish · Ibn Arabi']),
    ('Feudalismo', '05', ['Vasallaje: fidelidad ↔ protección y feudo', 'Estamentos: nobleza, clero / campesinos']),
    ('Reinos cristianos', '06', ['722 Covadonga · 1085 Toledo · 1212 Navas', '1137 Corona de Aragón · 1230 Castilla y León']),
    ('Reino de Murcia', '07', ['1243 Alcaraz · 1244 Almizra · 1266', 'Alfonso X · mudéjares · frontera con Granada']),
    ('Ciudades', '08', ['Burguesía · gremios: aprendiz, oficial, maestro', 'Feria de Murcia 1266 · Hansa y Mediterráneo']),
    ('Iglesia y cultura', '09', ['Monasterios · universidades (Salamanca 1218)', 'Camino de Santiago · Escuela de Traductores']),
    ('Románico', '10', ['Medio punto · bóveda de cañón · muros gruesos', 'Frómista · Santiago · Taüll']),
    ('Gótico', '11', ['Apuntado · crucería · arbotantes · vidrieras', 'Catedral de Murcia 1394 · capilla de los Vélez']),
    ('Crisis', '12', ['1348 peste negra · Cien Años 1337-1453', '1453 Constantinopla · 1469 boda RR. CC.']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Geografía e Historia de 2.º de ESO: la Edad Media, del fin de Roma a 1492, con al-Ándalus, el reino de Murcia y el arte románico y gótico.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
