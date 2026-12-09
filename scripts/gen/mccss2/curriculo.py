"""Saberes básicos y competencias específicas de Matemáticas Aplicadas a las Ciencias Sociales II.

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 243/2022 y Decreto 251/2022
de la Región de Murcia). Los códigos son una numeración interna de la guía; el texto oficial está en el BORM."""

SENTIDOS = [('A', 'Sentido numérico'), ('B', 'Sentido de la medida'), ('D', 'Sentido algebraico'),
            ('E', 'Sentido estocástico'), ('F', 'Sentido socioafectivo')]

SABERES = {
    'A1': 'Operaciones con matrices (suma, producto por un número, producto): significado y propiedades en contextos sociales y económicos.',
    'A2': 'Conjuntos de matrices: propiedades, matriz traspuesta, matriz inversa y ecuaciones matriciales.',
    'B1': 'La integral definida como área bajo una curva; técnicas elementales de cálculo de primitivas y cálculo de áreas.',
    'B2': 'La derivada como razón de cambio (tasa de variación, coste y beneficio marginal); problemas de optimización.',
    'B3': 'Límite, continuidad y derivabilidad para estudiar y representar funciones que modelizan situaciones sociales y económicas.',
    'B4': 'La probabilidad como medida de la incertidumbre de los fenómenos aleatorios.',
    'D1': 'Patrones y generalización.',
    'D2': 'Modelización de situaciones mediante sistemas de ecuaciones lineales.',
    'D3': 'Resolución de sistemas de ecuaciones e inecuaciones lineales (método de Gauss), a mano y con herramientas digitales.',
    'D4': 'Programación lineal: modelización de problemas reales y resolución gráfica y con herramientas digitales.',
    'D5': 'Funciones: representación, análisis e interpretación (coste, ingreso, beneficio, oferta y demanda).',
    'D6': 'Pensamiento computacional: algoritmos para operar con matrices y resolver sistemas.',
    'E1': 'Probabilidad condicionada e independencia; diagramas de árbol y tablas de contingencia; probabilidad total y teorema de Bayes.',
    'E2': 'Distribuciones binomial y normal: modelización y cálculo de probabilidades.',
    'E3': 'Muestreo: población y muestra, técnicas de muestreo y representatividad; sesgos.',
    'E4': 'Distribución de la media muestral y de la proporción muestral; teorema central del límite.',
    'E5': 'Estimación por intervalos de confianza de la media y de la proporción; relación entre confianza, error y tamaño de la muestra.',
    'E6': 'Lectura crítica de estudios estadísticos y encuestas de los medios (ficha técnica, margen de error).',
    'F1': 'Creencias, actitudes y emociones: perseverancia y gestión del error al hacer matemáticas.',
    'F2': 'Trabajo en equipo y toma de decisiones.',
    'F3': 'Inclusión, respeto y diversidad; aportación de las matemáticas a la sociedad y a la historia.',
}

COMPETENCIAS = [
    ('CE1', 'Modelizar y resolver problemas de las ciencias sociales con distintas estrategias y herramientas.'),
    ('CE2', 'Comprobar la validez de las soluciones y su coherencia con el contexto.'),
    ('CE3', 'Formular conjeturas y problemas, y comprobarlos o refutarlos.'),
    ('CE4', 'Usar el pensamiento computacional: descomponer, reconocer patrones y crear algoritmos.'),
    ('CE5', 'Establecer conexiones entre las distintas ideas matemáticas.'),
    ('CE6', 'Descubrir y aplicar las matemáticas en la economía, la sociedad y la vida diaria.'),
    ('CE7', 'Representar información con tablas, gráficas, símbolos y programas.'),
    ('CE8', 'Comunicar ideas matemáticas con el lenguaje y la notación adecuados.'),
    ('CE9', 'Desarrollar destrezas personales y sociales: gestionar emociones, perseverar y colaborar.'),
]

PARTES_CE = {
    'Ejemplos resueltos y PAU': ['CE1', 'CE2', 'CE6'],
    'Desarrollo a fondo y trucos': ['CE3', 'CE5', 'CE8'],
    'Simuladores': ['CE4', 'CE7'],
    'Reels con «inténtalo tú», test y retos en grupo': ['CE9'],
}
