"""Saberes básicos y competencias específicas de Matemáticas Aplicadas a las Ciencias Sociales I (1º Bachillerato).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 243/2022 y
Decreto 251/2022 de la Región de Murcia). Los códigos (A1, B2…) son una numeración interna
de esta guía para agrupar los saberes por sentidos; el texto oficial está en el BORM."""

SENTIDOS = [
    ('A', 'Sentido numérico'), ('B', 'Sentido de la medida'), ('C', 'Sentido algebraico'),
    ('D', 'Sentido estocástico'), ('E', 'Sentido socioafectivo'),
]

SABERES = {
    'A1': 'Números reales: aproximaciones, errores, notación científica y porcentajes en contextos sociales y económicos.',
    'A2': 'Matemática financiera: interés simple y compuesto, TAE, anualidades de capitalización y amortización, préstamos e inflación.',
    'B1': 'Límites de funciones: interpretación, cálculo y asíntotas; continuidad y tipos de discontinuidad en fenómenos sociales.',
    'B2': 'La derivada como tasa de variación instantánea: cálculo, recta tangente, monotonía y extremos en problemas de economía.',
    'C1': 'Polinomios y fracciones algebraicas: operaciones, factorización (Ruffini) y simplificación.',
    'C2': 'Ecuaciones (polinómicas, racionales, irracionales, exponenciales y logarítmicas) y sistemas lineales (Gauss) para modelizar situaciones.',
    'C3': 'Inecuaciones y sistemas de inecuaciones con una y dos incógnitas: resolución algebraica y gráfica.',
    'C4': 'Funciones elementales y a trozos: propiedades, gráficas e interpretación en contextos sociales; interpolación lineal.',
    'C5': 'Pensamiento computacional: hojas de cálculo y programas para resolver problemas y simular situaciones.',
    'D1': 'Estadística unidimensional: organización de datos, gráficos, medidas de centralización, posición y dispersión.',
    'D2': 'Estadística bidimensional: nube de puntos, covarianza, correlación, regresión lineal y predicciones.',
    'D3': 'Probabilidad: experimentos aleatorios, regla de Laplace, probabilidad condicionada, total y teorema de Bayes.',
    'D4': 'Variables aleatorias: distribución binomial y normal; cálculo de probabilidades con tablas y tecnología.',
    'D5': 'Análisis crítico de la información estadística de los medios.',
    'E1': 'Creencias, actitudes y emociones: perseverancia, flexibilidad y gestión del error al hacer matemáticas.',
    'E2': 'Trabajo en equipo y toma de decisiones: estrategias de colaboración y reparto de tareas.',
    'E3': 'Inclusión, respeto y diversidad, y valoración de la aportación de las matemáticas a la sociedad.',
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
    'Ejemplos resueltos': ['CE1', 'CE2', 'CE6'],
    'Desarrollo a fondo y trucos': ['CE3', 'CE5', 'CE8'],
    'Simuladores': ['CE4', 'CE7'],
    'Reels con «inténtalo tú», test y retos en grupo': ['CE9'],
}
