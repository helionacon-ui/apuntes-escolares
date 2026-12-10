"""Saberes básicos y competencias específicas de Matemáticas del primer ciclo de Primaria (1.º y 2.º).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 157/2022 y
Decreto 209/2022 de la Región de Murcia). Los códigos (A1, B2…) son una numeración interna
de esta guía para agrupar los saberes por sentidos; el texto oficial está en el BORM."""

SENTIDOS = [
    ('A', 'Sentido numérico'), ('B', 'Sentido de la medida'), ('C', 'Sentido espacial'),
    ('D', 'Sentido algebraico'), ('E', 'Sentido estocástico'), ('F', 'Sentido socioafectivo'),
]

SABERES = {
    'A1': 'Números naturales hasta el 999: contar, leer, escribir, centenas, decenas y unidades, comparar, ordenar, pares e impares y números ordinales.',
    'A2': 'Suma y resta: significado, cálculo mental, sumas y restas en columna con y sin llevadas, y comprobación.',
    'A3': 'Iniciación a la multiplicación como suma repetida (tablas del 2, 3, 4, 5 y 10), doble, mitad y reparto en partes iguales.',
    'A5': 'Educación financiera: monedas y billetes de euro, precios sencillos, pagar y recibir el cambio.',
    'B1': 'Longitud, masa y capacidad: comparar, medir con unidades no convencionales y con el metro, el centímetro, el kilo y el litro.',
    'B2': 'Medida del tiempo: días de la semana, meses, calendario, reloj (en punto, y cuarto, y media, menos cuarto).',
    'C1': 'Posición y orientación (delante, detrás, encima, debajo, derecha, izquierda); líneas rectas, curvas, abiertas y cerradas.',
    'C2': 'Figuras planas (círculo, triángulo, cuadrado, rectángulo) y cuerpos geométricos (cubo, esfera, cilindro, cono, prisma).',
    'D1': 'Series y patrones numéricos y de figuras; descubrir el número que falta.',
    'E1': 'Datos: preguntas sencillas, recuento, tablas, pictogramas y gráficos de barras.',
    'E2': 'Azar: sucesos seguros, posibles e imposibles en juegos.',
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
