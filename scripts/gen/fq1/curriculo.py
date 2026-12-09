"""Saberes básicos y competencias específicas de Física y Química (1.º de Bachillerato).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 243/2022 y Decreto 251/2022
de la Región de Murcia). Los códigos son una numeración interna de la guía; el texto oficial está en el BORM."""

SENTIDOS = [('A', 'Enlace químico y estructura de la materia'), ('B', 'Reacciones químicas'), ('C', 'Química orgánica'),
            ('D', 'Cinemática'), ('E', 'Estática y dinámica'), ('F', 'Energía')]

SABERES = {
    'A1': 'Teoría atómica: leyes fundamentales, cantidad de sustancia (mol), masa molar, fórmulas empíricas y moleculares.',
    'A2': 'Gases ideales y disoluciones: ecuación de estado, presiones parciales, concentración (g/L, % en masa, molaridad) y preparación de disoluciones.',
    'A3': 'Modelos atómicos, configuración electrónica y sistema periódico: propiedades periódicas.',
    'A4': 'Enlace químico (iónico, covalente, metálico) y fuerzas intermoleculares; propiedades de las sustancias; formulación inorgánica según la IUPAC.',
    'B1': 'Ecuaciones químicas ajustadas, estequiometría con reactivo limitante, pureza, rendimiento y disoluciones.',
    'B2': 'Tipos de reacciones y su importancia en la industria, la vida cotidiana y el medio ambiente.',
    'C1': 'Compuestos del carbono: grupos funcionales, formulación y nomenclatura IUPAC, isomería; importancia biológica e industrial.',
    'D1': 'Variables cinemáticas en notación vectorial: posición, velocidad y aceleración; componentes intrínsecas.',
    'D2': 'Movimientos rectilíneos (MRU, MRUA), composición de movimientos (tiro horizontal y oblicuo) y movimiento circular.',
    'E1': 'Leyes de Newton, fuerzas de rozamiento, tensiones, planos inclinados y dinámica del movimiento circular; momento lineal e impulso.',
    'E2': 'Fuerzas elásticas (ley de Hooke) y gravitación universal; estática: equilibrio de fuerzas y momentos.',
    'F1': 'Trabajo, potencia y energía: teorema de las fuerzas vivas, energía potencial y conservación de la energía mecánica.',
    'F2': 'Calor y temperatura: calor específico, cambios de estado, equilibrio térmico y primer principio de la termodinámica.',
}

COMPETENCIAS = [
    ('CE1', 'Comprender y explicar fenómenos fisicoquímicos cotidianos con las leyes y teorías adecuadas.'),
    ('CE2', 'Razonar con método científico: observar, plantear hipótesis, experimentar y analizar resultados.'),
    ('CE3', 'Manejar con soltura magnitudes, unidades, notación vectorial, formulación y lenguaje científico.'),
    ('CE4', 'Usar herramientas digitales y fuentes de información de forma crítica.'),
    ('CE5', 'Trabajar en equipo y valorar la ciencia como construcción colectiva.'),
    ('CE6', 'Relacionar la física y la química con la tecnología, la sociedad y la sostenibilidad.'),
]

PARTES_CE = {
    'Ejemplos resueltos': ['CE1', 'CE3'],
    'Desarrollo a fondo y trucos': ['CE2', 'CE3'],
    'Simuladores': ['CE4', 'CE2'],
    'Para ir más allá y vídeos': ['CE6', 'CE5'],
}
