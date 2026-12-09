"""Saberes básicos y competencias específicas de Tecnología e Ingeniería II (2.º de Bachillerato).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 243/2022 y Decreto 251/2022
de la Región de Murcia). Los códigos son una numeración interna de la guía; el texto oficial está en el BORM."""

SENTIDOS = [('A', 'Proyectos de investigación y desarrollo'), ('B', 'Materiales y fabricación'), ('C', 'Sistemas mecánicos'),
            ('D', 'Sistemas eléctricos y electrónicos'), ('E', 'Sistemas informáticos emergentes'), ('F', 'Sistemas automáticos'),
            ('G', 'Tecnología sostenible')]

SABERES = {
    'A1': 'Metodología de proyectos: diseño, cálculo, normalización y documentación técnica.',
    'B1': 'Estructura y propiedades de los materiales; ensayos de tracción, dureza y resiliencia.',
    'B2': 'Diagramas de equilibrio de fases, aleaciones y tratamientos térmicos.',
    'C1': 'Estructuras: cargas, reacciones, esfuerzos cortantes y momentos flectores en vigas.',
    'C2': 'Máquinas térmicas: principios de la termodinámica, ciclo de Carnot, motores de combustión, máquinas frigoríficas y bombas de calor.',
    'C3': 'Neumática e hidráulica: componentes, circuitos y cálculos.',
    'D1': 'Circuitos de corriente alterna: impedancia, potencias y factor de potencia.',
    'D2': 'Electrónica digital: álgebra de Boole, puertas lógicas, simplificación y circuitos combinacionales.',
    'E1': 'Sistemas informáticos emergentes: inteligencia artificial, internet de las cosas y datos.',
    'F1': 'Sistemas de control en lazo abierto y cerrado; función de transferencia y estabilidad; control programado.',
    'G1': 'Eficiencia energética, ciclo de vida de los productos y sostenibilidad.',
}

COMPETENCIAS = [
    ('CE1', 'Coordinar y desarrollar proyectos de investigación con actitud crítica y emprendedora.'),
    ('CE2', 'Seleccionar materiales y procesos de fabricación con criterios técnicos y de sostenibilidad.'),
    ('CE3', 'Analizar y calcular sistemas mecánicos, eléctricos, electrónicos y automáticos.'),
    ('CE4', 'Programar y automatizar sistemas, integrando tecnologías emergentes.'),
    ('CE5', 'Evaluar el impacto de la tecnología en la sociedad y el medio ambiente.'),
]

PARTES_CE = {
    'Ejemplos resueltos y examen tipo PAU': ['CE2', 'CE3'],
    'Desarrollo a fondo y trucos': ['CE2', 'CE3'],
    'Simuladores': ['CE3', 'CE4'],
    'Para ir más allá y vídeos': ['CE1', 'CE5'],
}
