"""Saberes básicos y competencias específicas de Matemáticas de 3.º de ESO.

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 217/2022 y
Decreto 235/2022 de la Región de Murcia). Los códigos (A1, B2…) son una numeración interna
de esta guía para agrupar los saberes por sentidos; el texto oficial está en el BORM."""

SENTIDOS = [
    ('A', 'Sentido numérico'), ('B', 'Sentido de la medida'), ('C', 'Sentido espacial'),
    ('D', 'Sentido algebraico'), ('E', 'Sentido estocástico'), ('F', 'Sentido socioafectivo'),
]

SABERES = {
    'A1': 'Números racionales: fracciones y decimales, operaciones con jerarquía, fracción generatriz; números irracionales y aproximaciones.',
    'A2': 'Potencias de exponente entero, raíces y notación científica: propiedades, operaciones y uso con calculadora.',
    'A3': 'Proporcionalidad y porcentajes en contextos de consumo: aumentos y disminuciones, porcentajes encadenados e interés.',
    'B1': 'Geometría plana: teoremas de Pitágoras y de Tales, semejanza y escalas, perímetros y áreas de figuras planas.',
    'B2': 'Tasa de variación media de una función como medida del cambio.',
    'C1': 'Movimientos en el plano (traslaciones, giros y simetrías) y cuerpos geométricos: áreas y volúmenes.',
    'D1': 'Patrones y expresiones algebraicas: sucesiones y progresiones, polinomios, identidades notables y regla de Ruffini.',
    'D2': 'Ecuaciones de primer y segundo grado y sistemas de dos ecuaciones lineales para modelizar situaciones.',
    'D3': 'Funciones: características (dominio, monotonía, extremos, continuidad) y familias lineales, cuadráticas y de proporcionalidad inversa.',
    'D4': 'Pensamiento computacional: algoritmos y herramientas digitales (hojas de cálculo, calculadora gráfica) para resolver problemas.',
    'E1': 'Estadística unidimensional: población y muestra, tablas, gráficos, medidas de centralización, posición y dispersión.',
    'E2': 'Probabilidad: experimentos aleatorios, regla de Laplace, diagramas de árbol y tablas de contingencia; técnicas de recuento.',
    'F1': 'Creencias, actitudes y emociones: perseverancia, aceptación del error y autoconfianza.',
    'F2': 'Trabajo en equipo, toma de decisiones e inclusión: respeto, comunicación y valoración de la aportación de las matemáticas a la sociedad.',
}

COMPETENCIAS = [
    ('CE1', 'Interpretar, modelizar y resolver problemas de la vida cotidiana con distintas estrategias.'),
    ('CE2', 'Analizar las soluciones de un problema y comprobar si son correctas y razonables.'),
    ('CE3', 'Formular y comprobar conjeturas sencillas.'),
    ('CE4', 'Utilizar el pensamiento computacional para modelizar y resolver problemas.'),
    ('CE5', 'Reconocer y relacionar las distintas ideas matemáticas.'),
    ('CE6', 'Identificar las matemáticas en otras materias y en la vida real.'),
    ('CE7', 'Representar conceptos, procedimientos e información de distintas formas.'),
    ('CE8', 'Comunicar ideas matemáticas con el lenguaje adecuado.'),
    ('CE9', 'Gestionar las emociones, perseverar y colaborar al hacer matemáticas.'),
]

PARTES_CE = {
    'Ejemplos resueltos': ['CE1', 'CE2', 'CE6'],
    'Desarrollo a fondo y trucos': ['CE3', 'CE5', 'CE8'],
    'Simuladores': ['CE4', 'CE7'],
    'Reels con «inténtalo tú», test y retos en grupo': ['CE9'],
}
