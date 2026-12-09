"""Saberes básicos y competencias específicas de Matemáticas de 1.º de ESO.

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 217/2022 y
Decreto 235/2022 de la Región de Murcia). Los códigos (A1, B2…) son una numeración interna
de esta guía para agrupar los saberes por sentidos; el texto oficial está en el BORM."""

SENTIDOS = [
    ('A', 'Sentido numérico'), ('B', 'Sentido de la medida'), ('C', 'Sentido espacial'),
    ('D', 'Sentido algebraico'), ('E', 'Sentido estocástico'), ('F', 'Sentido socioafectivo'),
]

SABERES = {
    'A1': 'Números enteros, divisibilidad (múltiplos, divisores, m.c.m. y m.c.d.), fracciones y decimales con la jerarquía de operaciones.',
    'A2': 'Potencias de exponente natural y entero, raíces cuadradas y notación científica.',
    'A3': 'Proporcionalidad directa e inversa, repartos proporcionales y porcentajes en contextos cotidianos.',
    'B1': 'Geometría plana: ángulos, rectas notables y polígonos; teorema de Pitágoras, teorema de Tales, semejanza y escalas, perímetros y áreas.',
    'C1': 'Cuerpos geométricos: elementos, desarrollos planos, áreas y volúmenes; movimientos en el plano.',
    'D1': 'Lenguaje algebraico: expresiones, monomios y polinomios, operaciones e identidades notables.',
    'D2': 'Ecuaciones de primer grado (y primeras de segundo grado) para resolver problemas.',
    'D3': 'Funciones: concepto, tablas, gráficas y expresiones; función lineal y afín, pendiente y ordenada.',
    'D4': 'Pensamiento computacional: algoritmos y herramientas digitales (hojas de cálculo, calculadora) para resolver problemas.',
    'E1': 'Estadística unidimensional: población y muestra, tablas, gráficos, medidas de centralización y dispersión.',
    'E2': 'Probabilidad: experimentos aleatorios, regla de Laplace y diagramas de árbol sencillos.',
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
