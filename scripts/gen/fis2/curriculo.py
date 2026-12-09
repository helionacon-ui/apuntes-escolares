"""Saberes básicos y competencias específicas de Física (2.º de Bachillerato).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 243/2022 y Decreto 251/2022
de la Región de Murcia). Los códigos son una numeración interna de la guía; el texto oficial está en el BORM."""

SENTIDOS = [('A', 'Campo gravitatorio'), ('B', 'Campo electromagnético'), ('C', 'Vibraciones y ondas'),
            ('D', 'Física relativista, cuántica, nuclear y de partículas')]

SABERES = {
    'A1': 'Determinación, mediante cálculo vectorial, del campo gravitatorio producido por un sistema de masas; efectos sobre otras masas.',
    'A2': 'Momento angular de un objeto en un campo gravitatorio: conservación y aplicación a órbitas (leyes de Kepler).',
    'A3': 'Energía mecánica de un objeto sometido a un campo gravitatorio: potencial, energía potencial, conservación; velocidad de escape.',
    'A4': 'Satélites y cuerpos celestes: velocidad orbital, periodo, energía de órbita; aplicaciones (GPS, telescopios, misiones espaciales).',
    'B1': 'Campo eléctrico creado por cargas puntuales: intensidad, potencial, energía potencial y movimiento de cargas; ley de Gauss en casos sencillos.',
    'B2': 'Campo magnético creado por corrientes (hilo, espira, solenoide); fuerza de Lorentz sobre cargas y corrientes.',
    'B3': 'Flujo magnético, inducción electromagnética: leyes de Faraday y Lenz; generadores y transformadores.',
    'B4': 'Comparación entre campos conservativos y no conservativos; analogías y diferencias entre campo gravitatorio, eléctrico y magnético.',
    'C1': 'Movimiento armónico simple: ecuaciones, energía, oscilador masa-muelle y péndulo.',
    'C2': 'Ondas: clasificación, magnitudes, ecuación de una onda armónica; energía e intensidad; sonido y nivel de intensidad.',
    'C3': 'Fenómenos ondulatorios: reflexión, refracción, difracción, interferencias, ondas estacionarias y efecto Doppler.',
    'C4': 'Naturaleza de la luz: ondas electromagnéticas, espectro, índice de refracción, ley de Snell, reflexión total.',
    'C5': 'Óptica geométrica: espejos y lentes delgadas, formación de imágenes, el ojo humano y sus defectos; instrumentos ópticos.',
    'D1': 'Principios de la relatividad especial: dilatación del tiempo, contracción de la longitud, equivalencia masa-energía.',
    'D2': 'Física cuántica: cuantización de la energía, efecto fotoeléctrico, dualidad onda-corpúsculo (De Broglie), principio de incertidumbre.',
    'D3': 'Física nuclear: núcleo, energía de enlace y defecto de masa, radiactividad, ley de desintegración, fisión y fusión; aplicaciones médicas y energéticas.',
    'D4': 'Física de partículas: modelo estándar, partículas elementales e interacciones fundamentales.',
}

COMPETENCIAS = [
    ('CE1', 'Aplicar las leyes y teorías de la física para explicar fenómenos naturales y tecnológicos.'),
    ('CE2', 'Adoptar los modelos, teorías y leyes aceptados como base de estudio de los sistemas físicos.'),
    ('CE3', 'Utilizar el lenguaje de la física (magnitudes, unidades, vectores, ecuaciones) con precisión.'),
    ('CE4', 'Utilizar herramientas digitales y fuentes de información variadas de forma crítica.'),
    ('CE5', 'Aplicar técnicas de trabajo propias de la ciencia: observación, hipótesis, experimentación y análisis.'),
    ('CE6', 'Reconocer la física como ciencia en construcción ligada a la tecnología, la sociedad y el medio ambiente.'),
]

PARTES_CE = {
    'Ejemplos resueltos y PAU': ['CE1', 'CE3'],
    'Desarrollo a fondo y trucos': ['CE2', 'CE3'],
    'Simuladores': ['CE4', 'CE5'],
    'Para ir más allá y vídeos': ['CE6', 'CE4'],
}
