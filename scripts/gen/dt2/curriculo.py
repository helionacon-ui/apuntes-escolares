"""Saberes básicos y competencias específicas de Dibujo Técnico II (2.º de Bachillerato).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 243/2022 y Decreto 251/2022
de la Región de Murcia). Los códigos son una numeración interna de la guía; el texto oficial está en el BORM."""

SENTIDOS = [('A', 'Fundamentos geométricos'), ('B', 'Geometría proyectiva y sistemas de representación'), ('C', 'Normalización y documentación gráfica de proyectos'), ('D', 'Sistemas CAD')]

SABERES = {
    'A1': 'Potencia de un punto respecto a una circunferencia, eje radical y centro radical.',
    'A2': 'Tangencias resueltas por potencia e inversión: problemas de Apolonio.',
    'A3': 'Transformaciones geométricas: inversión, homología y afinidad.',
    'A4': 'Curvas cónicas: elipse, hipérbola y parábola; definición, elementos, trazado y tangentes.',
    'B1': 'Sistema diédrico: abatimientos, giros y cambios de plano; verdaderas magnitudes.',
    'B2': 'Sistema diédrico: intersecciones, paralelismo, perpendicularidad y distancias.',
    'B3': 'Poliedros regulares en diédrico; secciones planas y verdadera magnitud de la sección.',
    'B4': 'Superficies radiadas y de revolución (cono, cilindro, esfera): representación y secciones.',
    'B5': 'Sistema axonométrico ortogonal y oblicuo: escalas, coeficientes de reducción y perspectivas.',
    'B6': 'Perspectiva cónica: elementos, métodos de las visuales y de los puntos de fuga.',
    'C1': 'Normalización: vistas, cortes y secciones, acotación y escalas; croquis.',
    'D1': 'Introducción al diseño asistido por ordenador (CAD) en 2D y 3D.',
}

COMPETENCIAS = [
    ('CE1', 'Interpretar elementos y conjuntos arquitectónicos e industriales analizando su estructura geométrica.'),
    ('CE2', 'Utilizar razonamientos inductivos y deductivos aplicando los fundamentos geométricos para resolver problemas.'),
    ('CE3', 'Representar formas en el plano con los sistemas de representación adecuados.'),
    ('CE4', 'Formalizar y definir diseños técnicos aplicando las normas UNE e ISO.'),
    ('CE5', 'Investigar, experimentar y representar digitalmente elementos y sistemas con programas CAD.'),
]

PARTES_CE = {
    'Ejemplos resueltos y examen tipo PAU': ['CE2', 'CE3', 'CE4'],
    'Desarrollo a fondo y trucos': ['CE1', 'CE2'],
    'Simuladores': ['CE2', 'CE3', 'CE5'],
    'Para ir más allá y vídeos': ['CE1', 'CE5'],
}
