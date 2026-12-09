"""Saberes básicos y competencias específicas de Física y Química (4.º de ESO).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 217/2022 y Decreto 235/2022
de la Región de Murcia). Los códigos son una numeración interna de la guía; el texto oficial está en el BORM."""

SENTIDOS = [('A', 'Las destrezas científicas básicas'), ('B', 'La materia'), ('C', 'La energía'), ('D', 'La interacción'), ('E', 'El cambio')]

SABERES = {
    'A1': 'Trabajo científico: magnitudes y unidades del SI, notación científica, errores de medida, laboratorio seguro y comunicación de resultados.',
    'B1': 'Modelos atómicos, configuración electrónica y sistema periódico.',
    'B2': 'Enlace químico, propiedades de las sustancias y formulación inorgánica según la IUPAC.',
    'B3': 'Cantidad de sustancia (mol), masa molar y concentración de disoluciones.',
    'B4': 'Compuestos del carbono: hidrocarburos y grupos funcionales sencillos; importancia biológica e industrial.',
    'C1': 'Energía mecánica, trabajo y potencia; conservación de la energía.',
    'C2': 'Calor y temperatura, transferencia de energía, fuentes de energía y sostenibilidad.',
    'D1': 'Cinemática: MRU, MRUA, caída libre y movimiento circular uniforme; gráficas.',
    'D2': 'Leyes de Newton, tipos de fuerzas y su efecto en el movimiento.',
    'D3': 'Gravitación universal y presión: hidrostática, atmosférica y principios de Pascal y Arquímedes.',
    'E1': 'Reacciones químicas: ajuste, conservación de la masa, energía y velocidad de reacción.',
    'E2': 'Estequiometría y reacciones de interés: ácido-base, combustión y su impacto ambiental.',
}

COMPETENCIAS = [
    ('CE1', 'Comprender y explicar fenómenos fisicoquímicos cotidianos con leyes y teorías.'),
    ('CE2', 'Aplicar el método científico: observar, plantear hipótesis, experimentar y analizar.'),
    ('CE3', 'Usar con soltura magnitudes, unidades, formulación y lenguaje científico.'),
    ('CE4', 'Utilizar herramientas digitales y fuentes de información de forma crítica.'),
    ('CE5', 'Trabajar en equipo y valorar la ciencia como construcción colectiva.'),
    ('CE6', 'Relacionar la física y la química con la tecnología, la salud y la sostenibilidad.'),
]

PARTES_CE = {
    'Ejemplos resueltos': ['CE1', 'CE3'],
    'Desarrollo a fondo y trucos': ['CE2', 'CE3'],
    'Simuladores': ['CE4', 'CE2'],
    'Para ir más allá y vídeos': ['CE6', 'CE5'],
}
