"""Saberes básicos y competencias específicas de Tecnología e Ingeniería I (1.º de Bachillerato).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 243/2022 y Decreto 251/2022
de la Región de Murcia). Los códigos son una numeración interna de la guía; el texto oficial está en el BORM."""

SENTIDOS = [('A', 'Proyectos de investigación y desarrollo'), ('B', 'Materiales y fabricación'), ('C', 'Sistemas mecánicos'),
            ('D', 'Sistemas eléctricos y electrónicos'), ('E', 'Sistemas informáticos. Programación'), ('F', 'Sistemas automáticos'),
            ('G', 'Tecnología sostenible')]

SABERES = {
    'A1': 'Metodología de proyectos: fases, planificación (diagramas de Gantt y PERT), trabajo en equipo y emprendimiento.',
    'A2': 'Expresión gráfica y documentación técnica: bocetos, croquis, vistas, normalización y diseño asistido por ordenador.',
    'B1': 'Materiales técnicos: estructura, propiedades, ensayos y criterios de selección.',
    'B2': 'Técnicas de fabricación: conformación, mecanizado, unión y fabricación aditiva; seguridad e impacto ambiental.',
    'C1': 'Mecanismos de transmisión y transformación de movimiento; soportes y uniones; cálculo de relaciones de transmisión, par y potencia.',
    'D1': 'Circuitos de corriente continua: ley de Ohm, leyes de Kirchhoff, potencia y energía; montaje y simulación.',
    'D2': 'Máquinas eléctricas de corriente continua y componentes electrónicos básicos.',
    'E1': 'Fundamentos de la programación textual: algoritmos, variables, estructuras de control, funciones y depuración.',
    'E2': 'Tecnologías emergentes: internet de las cosas, datos y ciberseguridad.',
    'F1': 'Sistemas automáticos: lazo abierto y cerrado, sensores, actuadores, microcontroladores y robótica.',
    'G1': 'Sistemas y mercados energéticos, consumo responsable, suministros domésticos y eficiencia.',
}

COMPETENCIAS = [
    ('CE1', 'Coordinar y desarrollar proyectos de investigación con actitud crítica y emprendedora.'),
    ('CE2', 'Seleccionar materiales y técnicas de fabricación con criterios técnicos y de sostenibilidad.'),
    ('CE3', 'Analizar, diseñar y calcular sistemas mecánicos, eléctricos y electrónicos.'),
    ('CE4', 'Programar y automatizar sistemas aprovechando las tecnologías emergentes.'),
    ('CE5', 'Analizar el uso de la energía y proponer soluciones sostenibles.'),
]

PARTES_CE = {
    'Ejemplos resueltos': ['CE1', 'CE2', 'CE3', 'CE5'],
    'Desarrollo a fondo y trucos': ['CE1', 'CE2', 'CE3', 'CE4', 'CE5'],
    'Simuladores': ['CE3', 'CE4', 'CE5'],
    'Para ir más allá y vídeos': ['CE1', 'CE2', 'CE4', 'CE5'],
}
