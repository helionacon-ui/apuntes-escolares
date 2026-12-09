"""Saberes básicos y competencias específicas de Biología (2.º de Bachillerato).

Redactados con palabras propias a partir del currículo LOMLOE (Real Decreto 243/2022 y Decreto 251/2022
de la Región de Murcia). Los códigos son una numeración interna de la guía; el texto oficial está en el BORM."""

SENTIDOS = [('A', 'Las biomoléculas'), ('B', 'Genética molecular'), ('C', 'Biología celular'), ('D', 'Metabolismo'), ('E', 'Biotecnología'), ('F', 'Inmunología')]

SABERES = {
    'A1': 'Bioelementos y biomoléculas inorgánicas: propiedades del agua y funciones de las sales minerales; ósmosis y pH.',
    'A2': 'Glúcidos y lípidos: estructura, enlaces, clasificación y funciones.',
    'A3': 'Proteínas: aminoácidos, enlace peptídico, niveles estructurales, desnaturalización y funciones; enzimas y vitaminas.',
    'A4': 'Ácidos nucleicos: nucleótidos, estructura y funciones del ADN y de los distintos ARN.',
    'B1': 'Replicación del ADN, transcripción y traducción; el código genético y la regulación de la expresión génica.',
    'B2': 'Mutaciones, agentes mutagénicos y su relación con el cáncer y la evolución; genética mendeliana y herencia ligada al sexo.',
    'C1': 'La célula: modelos procariota y eucariota, membrana plasmática y transporte, orgánulos y sus funciones.',
    'C2': 'El ciclo celular: interfase, mitosis, citocinesis y meiosis; su importancia biológica.',
    'D1': 'Conceptos de metabolismo, ATP y enzimas; catabolismo: glucólisis, ciclo de Krebs, cadena respiratoria, fermentaciones y β-oxidación.',
    'D2': 'Anabolismo: fotosíntesis (fases luminosa y oscura), quimiosíntesis y factores que influyen en la fotosíntesis.',
    'E1': 'Microorganismos y biotecnología: bacterias, virus y hongos; ingeniería genética, PCR, CRISPR y aplicaciones en salud, agricultura e industria.',
    'F1': 'El sistema inmunitario: inmunidad innata y adaptativa, antígenos y anticuerpos, vacunas, alteraciones del sistema inmune y trasplantes.',
}

COMPETENCIAS = [
    ('CE1', 'Interpretar y transmitir información científica sobre biología con precisión, usando distintos formatos.'),
    ('CE2', 'Buscar, seleccionar y evaluar información de fuentes fiables para resolver dudas biológicas.'),
    ('CE3', 'Analizar trabajos de investigación y diseñar experimentos siguiendo el método científico.'),
    ('CE4', 'Resolver problemas de biología aplicando razonamientos lógicos y conocimientos de la materia.'),
    ('CE5', 'Analizar críticamente acciones relacionadas con la salud y la sostenibilidad.'),
    ('CE6', 'Explicar los fenómenos biológicos a partir de los procesos moleculares y celulares que los causan.'),
]

PARTES_CE = {
    'Ejemplos resueltos y examen tipo PAU': ['CE4', 'CE6', 'CE1'],
    'Desarrollo a fondo y trucos': ['CE6', 'CE1'],
    'Simuladores': ['CE3', 'CE4', 'CE6'],
    'Para ir más allá y vídeos': ['CE2', 'CE5'],
}
