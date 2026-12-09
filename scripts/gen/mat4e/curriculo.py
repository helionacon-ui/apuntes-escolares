"""Saberes básicos y competencias específicas de Matemáticas de 4.º de ESO (opciones A y B).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 217/2022 y
Decreto 235/2022 de la Región de Murcia). Los códigos (A1, B2…) son una numeración interna
de esta guía para agrupar los saberes por sentidos; el texto oficial está en el BORM."""

SENTIDOS = [
    ('A', 'Sentido numérico'), ('B', 'Sentido de la medida'), ('C', 'Sentido espacial'),
    ('D', 'Sentido algebraico'), ('E', 'Sentido estocástico'), ('F', 'Sentido socioafectivo'),
]

SABERES = {
    'A1': 'Números reales: racionales e irracionales, representación en la recta, intervalos, aproximaciones y errores, notación científica.',
    'A2': 'Potencias de exponente entero y fraccionario, radicales y logaritmos: propiedades y operaciones.',
    'A3': 'Proporcionalidad y porcentajes en contextos de consumo y finanzas: aumentos y disminuciones encadenados, interés simple y compuesto.',
    'B1': 'Semejanza, teorema de Tales y razones trigonométricas para medir distancias, alturas y ángulos de forma indirecta.',
    'B2': 'Tasa de variación media de una función como medida del cambio.',
    'C1': 'Geometría analítica en el plano: coordenadas, vectores, distancia entre puntos y ecuaciones de la recta.',
    'D1': 'Expresiones algebraicas: polinomios, factorización, regla de Ruffini y fracciones algebraicas sencillas.',
    'D2': 'Ecuaciones (de primer y segundo grado, bicuadradas, racionales e irracionales sencillas), sistemas e inecuaciones para modelizar situaciones.',
    'D3': 'Funciones: características (dominio, recorrido, monotonía, extremos, continuidad) y familias lineales, cuadráticas, de proporcionalidad inversa y exponenciales.',
    'D4': 'Pensamiento computacional: algoritmos y herramientas digitales (hojas de cálculo, calculadora gráfica) para resolver problemas.',
    'E1': 'Estadística unidimensional y bidimensional: tablas, gráficos, medidas de centralización y dispersión, nube de puntos y correlación.',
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
