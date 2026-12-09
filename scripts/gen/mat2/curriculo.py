"""Saberes básicos y competencias específicas de Matemáticas II (2º Bachillerato).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 243/2022 y
Decreto 251/2022 de la Región de Murcia). Los códigos (A1, B2…) son una numeración interna
de esta guía para agrupar los saberes por sentidos; el texto oficial está en el BORM."""

SENTIDOS = [
    ('A', 'Sentido numérico'), ('B', 'Sentido de la medida'), ('C', 'Sentido espacial'),
    ('D', 'Sentido algebraico'), ('E', 'Sentido estocástico'), ('F', 'Sentido socioafectivo'),
]

SABERES = {
    'A1': 'Operaciones con vectores y matrices (suma, producto por un número, producto): significado, propiedades y estrategias de cálculo, a mano en casos sencillos y con herramientas digitales en los complejos.',
    'A2': 'Conjuntos de vectores y matrices: estructura y propiedades.',
    'B1': 'Medida de longitudes, superficies y volúmenes en coordenadas cartesianas.',
    'B2': 'La integral definida como área bajo una curva.',
    'B3': 'Técnicas elementales de cálculo de primitivas y su aplicación al cálculo de áreas.',
    'B4': 'La probabilidad como medida de la incertidumbre de los fenómenos aleatorios.',
    'B5': 'Límite, continuidad y derivada: conceptos y cálculo.',
    'B6': 'Aplicación del límite, la continuidad y la derivabilidad al estudio y representación de funciones que modelizan situaciones.',
    'B7': 'La derivada como razón de cambio: problemas de optimización en contextos diversos.',
    'C1': 'Objetos geométricos en el espacio: propiedades y atributos (vectores, productos escalar, vectorial y mixto).',
    'C2': 'Resolución de problemas sobre objetos geométricos del espacio en coordenadas cartesianas.',
    'C3': 'Ecuaciones de rectas y planos en el espacio.',
    'C4': 'Posiciones relativas de puntos, rectas y planos.',
    'C5': 'Problemas métricos: distancias y ángulos.',
    'C6': 'Visualización y modelización geométrica (proyecciones, simétricos) de situaciones reales.',
    'C7': 'Herramientas de geometría dinámica, conjeturas y demostraciones geométricas.',
    'D1': 'Patrones: generalización y expresión algebraica.',
    'D2': 'Modelos matemáticos: identificar la clase de función que describe una relación entre magnitudes.',
    'D3': 'Sistemas de ecuaciones lineales para modelizar situaciones en distintos contextos.',
    'D4': 'Resolución de sistemas de ecuaciones (método de Gauss y otros), a mano y con herramientas digitales.',
    'D5': 'Uso de matrices y determinantes para estudiar y resolver sistemas (teorema de Rouché-Frobenius, regla de Cramer).',
    'D6': 'Funciones: representación, análisis e interpretación, también con herramientas digitales; propiedades de las distintas clases de funciones.',
    'D7': 'Pensamiento computacional: análisis algorítmico de operaciones con matrices, determinantes y sistemas; resolución de problemas con los programas adecuados.',
    'E1': 'Probabilidad en experimentos compuestos: condicionada, independencia, diagramas de árbol y tablas de contingencia.',
    'E2': 'Teoremas de la probabilidad total y de Bayes, e interpretación de Bayes para actualizar probabilidades y decidir con incertidumbre.',
    'E3': 'Variables aleatorias discretas y continuas y sus parámetros (media y desviación típica).',
    'E4': 'Modelización con las distribuciones binomial y normal y cálculo de probabilidades, también con herramientas tecnológicas.',
    'F1': 'Creencias, actitudes y emociones: perseverancia, flexibilidad y gestión del error al hacer matemáticas.',
    'F2': 'Trabajo en equipo y toma de decisiones: estrategias de colaboración y reparto de tareas.',
    'F3': 'Inclusión, respeto y diversidad: comunicación eficaz y valoración de la aportación de las matemáticas y de quienes las crearon a lo largo de la historia.',
}

COMPETENCIAS = [
    ('CE1', 'Modelizar y resolver problemas de la vida cotidiana y de la ciencia con distintas estrategias y herramientas.'),
    ('CE2', 'Comprobar la validez de las soluciones y su coherencia con el contexto.'),
    ('CE3', 'Formular conjeturas y problemas, y comprobarlos o refutarlos.'),
    ('CE4', 'Usar el pensamiento computacional: descomponer, reconocer patrones, abstraer y crear algoritmos.'),
    ('CE5', 'Establecer conexiones entre las distintas ideas matemáticas.'),
    ('CE6', 'Descubrir y aplicar las matemáticas en otras materias y en la vida real.'),
    ('CE7', 'Representar conceptos, procedimientos e información con distintas formas (gráficas, tablas, símbolos, programas).'),
    ('CE8', 'Comunicar ideas matemáticas con el lenguaje y la notación adecuados, oralmente y por escrito.'),
    ('CE9', 'Desarrollar destrezas personales y sociales: gestionar emociones, perseverar y colaborar.'),
]

# competencias que trabaja cada parte común de un tema (para la tabla de cobertura)
PARTES_CE = {
    'Ejemplos resueltos y PAU': ['CE1', 'CE2', 'CE6'],
    'Desarrollo a fondo y trucos': ['CE3', 'CE5', 'CE8'],
    'Simuladores': ['CE4', 'CE7'],
    'Reels con «inténtalo tú», test y retos en grupo': ['CE9'],
}
