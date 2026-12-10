"""Páginas fijas de la guía de Conocimiento del Medio (3.º de Primaria)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Investigar', '01', ['Pregunta → predicción → experimento → conclusión', 'Cambia una sola cosa · lupa, termómetro, balanza']),
    ('Animales', '02', ['Vertebrados: mamíferos, aves, peces, reptiles, anfibios', 'Invertebrados: insectos (6 patas), arácnidos (8)…']),
    ('Plantas', '03', ['Raíz, tallo, hojas, flor, fruto', 'Fotosíntesis: luz + agua + aire → alimento + oxígeno']),
    ('Ecosistemas', '04', ['Productores → consumidores → descomponedores', 'Mar Menor, Sierra Espuña, huerta, Calblanque']),
    ('Sentidos y movimiento', '05', ['Vista, oído, olfato, gusto, tacto · cerebro', 'Huesos, músculos, articulaciones']),
    ('Salud', '06', ['½ verdura y fruta · ¼ cereales · ¼ proteínas · agua', 'Dormir ~10 h · ejercicio · higiene']),
    ('Materia y energía', '07', ['Sólido, líquido, gas · propiedades de materiales', 'Renovables: Sol, viento, agua · ahorrar']),
    ('Fuerzas y máquinas', '08', ['Mover, frenar, deformar · gravedad · imanes', 'Palanca, polea, rueda, plano inclinado']),
    ('Tecnología', '09', ['Algoritmo = pasos ordenados · depurar', 'Internet con un adulto · sin datos personales']),
    ('La Tierra', '10', ['Rotación: día y noche · traslación: año', 'Ciclo del agua · termómetro, pluviómetro, veleta']),
    ('Mi región', '11', ['Paisaje natural / humanizado · río Segura', 'Ayuntamiento · 45 municipios · capital Murcia']),
    ('Historia', '12', ['Paleolítico, Neolítico, Metales · escritura', 'Íberos, Qart Hadasht, Carthago Nova']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para el Conocimiento del Medio de 3.º de Primaria: animales, plantas y ecosistemas, el cuerpo y la salud, materia, energía y máquinas, tecnología, la Tierra, la Región y la Prehistoria y la Edad Antigua, con ejemplos de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
