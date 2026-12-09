"""Saberes básicos y competencias específicas de Dibujo Técnico I (1.º de Bachillerato).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 243/2022 y Decreto 251/2022
de la Región de Murcia). Los códigos son una numeración interna de la guía; el texto oficial está en el BORM."""

SENTIDOS = [('A', 'Fundamentos geométricos'), ('B', 'Geometría proyectiva y sistemas de representación'), ('C', 'Normalización y documentación gráfica de proyectos'), ('D', 'Sistemas CAD')]

SABERES = {
    'A1': 'Trazados fundamentales en el plano: paralelas, perpendiculares, mediatriz, bisectriz, ángulos y lugares geométricos.',
    'A2': 'Proporcionalidad y semejanza: teorema de Tales, cuarta y media proporcional, escalas; triángulos, cuadriláteros y polígonos regulares.',
    'A3': 'Transformaciones geométricas en el plano: traslación, giro, simetría y homotecia.',
    'A4': 'Tangencias y enlaces; curvas técnicas (óvalos, ovoides, espirales) y cónicas como lugar geométrico.',
    'B1': 'Fundamentos de los sistemas de representación; sistema diédrico: punto, recta y plano; pertenencia e intersecciones básicas.',
    'B2': 'Sistema axonométrico: isometría y perspectiva caballera de sólidos.',
    'B3': 'Perspectiva cónica frontal: elementos y trazado de formas sencillas.',
    'C1': 'Normalización: formatos, líneas, vistas (sistema europeo), acotación y escalas; croquis.',
    'D1': 'Proceso de diseño y CAD: croquis, modelado y presentación de proyectos sencillos.',
}

COMPETENCIAS = [
    ('CE1', 'Interpretar elementos y conjuntos arquitectónicos e industriales analizando su estructura geométrica.'),
    ('CE2', 'Utilizar razonamientos inductivos y deductivos aplicando los fundamentos geométricos para resolver problemas.'),
    ('CE3', 'Representar formas en el plano con los sistemas de representación adecuados.'),
    ('CE4', 'Formalizar y definir diseños técnicos aplicando las normas UNE e ISO.'),
    ('CE5', 'Investigar, experimentar y representar digitalmente elementos y sistemas con programas CAD.'),
]

PARTES_CE = {
    'Ejemplos resueltos': ['CE1', 'CE2', 'CE3'],
    'Desarrollo a fondo y trucos': ['CE1', 'CE2', 'CE3', 'CE4'],
    'Simuladores': ['CE2', 'CE3', 'CE5'],
    'Para ir más allá y vídeos': ['CE1', 'CE4', 'CE5'],
}
