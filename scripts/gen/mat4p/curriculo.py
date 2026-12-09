"""Saberes básicos y competencias específicas de Matemáticas del segundo ciclo de Primaria (3.º y 4.º).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 157/2022 y
Decreto 209/2022 de la Región de Murcia). Los códigos (A1, B2…) son una numeración interna
de esta guía para agrupar los saberes por sentidos; el texto oficial está en el BORM."""

SENTIDOS = [
    ('A', 'Sentido numérico'), ('B', 'Sentido de la medida'), ('C', 'Sentido espacial'),
    ('D', 'Sentido algebraico'), ('E', 'Sentido estocástico'), ('F', 'Sentido socioafectivo'),
]

SABERES = {
    'A1': 'Números naturales hasta las centenas de millar: lectura, escritura, valor posicional, orden, redondeo y números ordinales.',
    'A2': 'Suma y resta: estrategias de cálculo mental y escrito, llevadas, estimación y comprobación.',
    'A3': 'Multiplicación y división: tablas, multiplicar por números de varias cifras, dividir entre una cifra, doble, mitad y reparto.',
    'A4': 'Fracciones sencillas (medios, tercios, cuartos, quintos, décimos) y decimales (décimas y centésimas) en contextos cotidianos.',
    'A5': 'Educación financiera: el euro, monedas y billetes, precios, pagar y calcular el cambio.',
    'B1': 'Longitud, masa y capacidad: unidades más usuales, instrumentos, estimación y cambios sencillos de unidad.',
    'B2': 'Medida del tiempo: reloj analógico y digital, calendario, duraciones.',
    'C1': 'Rectas, ángulos, polígonos, circunferencia y círculo; perímetro.',
    'C2': 'Cuerpos geométricos, simetría y orientación en planos y cuadrículas.',
    'D1': 'Patrones y series numéricas y geométricas; igualdades con un número desconocido.',
    'E1': 'Datos: recogida, tablas de frecuencias, pictogramas y gráficos de barras; moda.',
    'E2': 'Azar: sucesos seguros, posibles e imposibles.',
    'F1': 'Confianza, esfuerzo y aceptación del error como forma de aprender.',
    'F2': 'Trabajo en equipo, respeto e igualdad en la resolución de problemas.',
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
