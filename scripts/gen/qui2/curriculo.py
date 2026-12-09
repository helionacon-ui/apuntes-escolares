"""Saberes básicos y competencias específicas de Química (2.º de Bachillerato).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 243/2022 y Decreto 251/2022
de la Región de Murcia). Los códigos son una numeración interna de la guía; el texto oficial está en el BORM."""

SENTIDOS = [('A', 'Enlace químico y estructura de la materia'), ('B', 'Reacciones químicas'), ('C', 'Química orgánica')]

SABERES = {
    'A1': 'Espectros atómicos y modelo de Bohr; limitaciones. Modelo mecanocuántico: orbitales y números cuánticos.',
    'A2': 'Configuraciones electrónicas: principio de Aufbau, exclusión de Pauli y regla de Hund; electrones de valencia.',
    'A3': 'Tabla periódica: posición de los elementos a partir de su configuración; propiedades periódicas (radio, energía de ionización, afinidad electrónica, electronegatividad).',
    'A4': 'Enlace iónico: energía de red, ciclo de Born-Haber y propiedades de los compuestos iónicos.',
    'A5': 'Enlace covalente: estructuras de Lewis, TRPECV, hibridación, polaridad; enlace metálico.',
    'A6': 'Fuerzas intermoleculares (dispersión, dipolo-dipolo, puentes de hidrógeno) y propiedades físicas de las sustancias.',
    'B1': 'Termoquímica: primer principio, entalpía de reacción, de formación y de enlace; ley de Hess.',
    'B2': 'Segundo principio: entropía y energía libre de Gibbs; espontaneidad y temperatura.',
    'B3': 'Cinética química: velocidad de reacción, ecuación de velocidad, orden, teoría de colisiones, energía de activación y catálisis.',
    'B4': 'Equilibrio químico: constantes Kc y Kp, cociente de reacción, grado de disociación y principio de Le Chatelier.',
    'B5': 'Equilibrios heterogéneos de solubilidad: solubilidad, producto de solubilidad, precipitación y efecto del ion común.',
    'B6': 'Ácidos y bases: teoría de Brønsted-Lowry, pH, fuerza de ácidos y bases (Ka, Kb), hidrólisis, disoluciones reguladoras y valoraciones.',
    'B7': 'Reacciones redox: número de oxidación, ajuste por el método del ion-electrón y valoraciones redox.',
    'B8': 'Electroquímica: pilas galvánicas, potenciales estándar, espontaneidad; electrólisis y leyes de Faraday; corrosión.',
    'C1': 'Formulación y nomenclatura de compuestos orgánicos con varios grupos funcionales.',
    'C2': 'Isomería estructural y espacial (geométrica y óptica).',
    'C3': 'Reactividad orgánica: sustitución, adición, eliminación, condensación y redox; polímeros y su impacto.',
}

COMPETENCIAS = [
    ('CE1', 'Comprender y explicar fenómenos químicos con los modelos, leyes y teorías de la química.'),
    ('CE2', 'Adoptar los modelos y leyes de la química como base del estudio de las propiedades de la materia.'),
    ('CE3', 'Utilizar el lenguaje químico (formulación, unidades, ecuaciones) con corrección.'),
    ('CE4', 'Utilizar herramientas digitales y fuentes de información de forma crítica.'),
    ('CE5', 'Aplicar las técnicas propias del trabajo científico en el laboratorio y en la resolución de problemas.'),
    ('CE6', 'Reconocer la química como ciencia ligada a la sociedad, la salud y el medio ambiente.'),
]

PARTES_CE = {
    'Ejemplos resueltos y problemas tipo PAU': ['CE1', 'CE3'],
    'Desarrollo a fondo y trucos': ['CE2', 'CE3'],
    'Simuladores': ['CE4', 'CE5'],
    'Para ir más allá y vídeos': ['CE6', 'CE4'],
}
