"""Saberes básicos y competencias específicas de Matemáticas del tercer ciclo de Primaria (5.º y 6.º).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 157/2022 y
Decreto 209/2022 de la Región de Murcia). Los códigos (A1, B2…) son una numeración interna
de esta guía para agrupar los saberes por sentidos; el texto oficial está en el BORM."""

SENTIDOS = [
    ('A', 'Sentido numérico'), ('B', 'Sentido de la medida'), ('C', 'Sentido espacial'),
    ('D', 'Sentido algebraico'), ('E', 'Sentido estocástico'), ('F', 'Sentido socioafectivo'),
]

SABERES = {
    'A1': 'Números naturales grandes, valor posicional, redondeo, números romanos y números negativos en situaciones de la vida diaria.',
    'A2': 'Operaciones con números naturales: estrategias de cálculo mental y escrito, estimación, propiedades, jerarquía y potencias (cuadrados y cubos).',
    'A3': 'Relaciones entre números: múltiplos, divisores, criterios de divisibilidad y números primos y compuestos.',
    'A4': 'Fracciones y decimales: significado, equivalencia, comparación, operaciones sencillas y relación entre ambos.',
    'A5': 'Porcentajes, proporcionalidad y educación financiera: descuentos, precios, presupuestos y consumo responsable.',
    'B1': 'Magnitudes y unidades del Sistema Métrico Decimal (longitud, masa, capacidad y superficie): medida, estimación y conversión.',
    'B2': 'Medida del tiempo y de los ángulos: sistema sexagesimal, instrumentos de medida y cálculos sencillos.',
    'C1': 'Figuras planas: polígonos, triángulos, cuadriláteros, circunferencia y círculo; perímetros y áreas.',
    'C2': 'Cuerpos geométricos, volumen, coordenadas cartesianas y movimientos en el plano (traslaciones, giros y simetrías).',
    'D1': 'Patrones, igualdades y relaciones: completar series, buscar el número desconocido y expresar reglas con palabras y símbolos.',
    'D2': 'Pensamiento computacional: seguir y crear algoritmos sencillos para resolver problemas.',
    'E1': 'Datos: recogida, tablas, gráficos (barras, líneas y sectores), media, moda, mediana y rango.',
    'E2': 'Azar y probabilidad: sucesos seguros, posibles e imposibles, y comparación de probabilidades con fracciones.',
    'F1': 'Creencias, actitudes y emociones: confianza, esfuerzo y aceptación del error como forma de aprender.',
    'F2': 'Trabajo en equipo, respeto e igualdad: escuchar, cooperar y valorar las aportaciones de todas las personas a las matemáticas.',
}

COMPETENCIAS = [
    ('CE1', 'Comprender preguntas y problemas de la vida cotidiana y representarlos.'),
    ('CE2', 'Resolver problemas con distintas estrategias y comprobar si la solución tiene sentido.'),
    ('CE3', 'Explorar, hacer preguntas y comprobar ideas matemáticas sencillas.'),
    ('CE4', 'Usar el pensamiento computacional: pasos ordenados, patrones y herramientas digitales.'),
    ('CE5', 'Relacionar las ideas matemáticas entre sí.'),
    ('CE6', 'Descubrir las matemáticas en otras áreas y en el entorno.'),
    ('CE7', 'Representar información con dibujos, tablas, gráficos y símbolos.'),
    ('CE8', 'Explicar con palabras y con lenguaje matemático cómo se ha resuelto algo.'),
    ('CE9', 'Gestionar las emociones, confiar en uno mismo y trabajar en equipo.'),
]

PARTES_CE = {
    'Ejemplos resueltos': ['CE1', 'CE2', 'CE6'],
    'Desarrollo a fondo y trucos': ['CE3', 'CE5', 'CE8'],
    'Simuladores': ['CE4', 'CE7'],
    'Reels con «inténtalo tú», test y retos en grupo': ['CE9'],
}
