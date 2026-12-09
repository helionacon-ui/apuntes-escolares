"""Saberes básicos y competencias específicas de Matemáticas I (1º Bachillerato).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 243/2022 y
Decreto 251/2022 de la Región de Murcia). Los códigos (A1, B2…) son una numeración interna
de esta guía para agrupar los saberes por sentidos; el texto oficial está en el BORM."""

SENTIDOS = [
    ('A', 'Sentido numérico'), ('B', 'Sentido de la medida'), ('C', 'Sentido espacial'),
    ('D', 'Sentido algebraico'), ('E', 'Sentido estocástico'), ('F', 'Sentido socioafectivo'),
]

SABERES = {
    'A1': 'Números reales: representación en la recta, intervalos, valor absoluto, radicales, notación científica y logaritmos; estrategias de cálculo con y sin calculadora.',
    'A2': 'Números complejos: forma binómica y polar, representación y operaciones; necesidad de ampliar los reales.',
    'A3': 'Vectores en el plano: operaciones, producto escalar, módulo y ángulo.',
    'B1': 'Medida en triángulos y polígonos: razones trigonométricas, teoremas del seno y del coseno, resolución de triángulos y cálculo de áreas.',
    'B2': 'Límites de funciones: idea intuitiva, cálculo, indeterminaciones sencillas y asíntotas.',
    'B3': 'La derivada como tasa de variación instantánea: significado, cálculo y aplicación a la recta tangente, la monotonía y los extremos.',
    'C1': 'Objetos geométricos del plano: rectas en sus distintas formas, posiciones relativas, distancias y ángulos.',
    'C2': 'Lugares geométricos y cónicas: circunferencia, elipse, hipérbola y parábola.',
    'C3': 'Herramientas de geometría dinámica para conjeturar y comprobar propiedades.',
    'D1': 'Ecuaciones, inecuaciones y sistemas (polinómicos, racionales, irracionales, exponenciales y logarítmicos) para modelizar situaciones.',
    'D2': 'Funciones elementales (polinómicas, racionales, irracionales, exponenciales, logarítmicas, trigonométricas y a trozos): propiedades, gráficas y transformaciones.',
    'D3': 'Continuidad de funciones y tipos de discontinuidad.',
    'D4': 'Fórmulas e identidades trigonométricas y ecuaciones trigonométricas.',
    'D5': 'Pensamiento computacional: algoritmos, hojas de cálculo y programas para resolver problemas.',
    'E1': 'Estadística bidimensional: tablas, nubes de puntos, covarianza, correlación y rectas de regresión; predicciones y su fiabilidad.',
    'E2': 'Organización y análisis crítico de datos reales con herramientas digitales.',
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
    'Ejemplos resueltos': ['CE1', 'CE2', 'CE6'],
    'Desarrollo a fondo y trucos': ['CE3', 'CE5', 'CE8'],
    'Simuladores': ['CE4', 'CE7'],
    'Reels con «inténtalo tú», test y retos en grupo': ['CE9'],
}
