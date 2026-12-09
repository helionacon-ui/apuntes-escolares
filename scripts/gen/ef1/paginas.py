"""Páginas fijas de la guía de Educación Física (1.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Salud', '01', ['OMS 5-17 años: media de 60 min/día moderada-vigorosa; fuerza 3 días', 'Adultos: 150-300 min/semana · limitar el tiempo sentado']),
    ('Entrenamiento', '02', ['Sobrecarga, progresión, continuidad, especificidad, individualidad, recuperación', 'Supercompensación: esfuerzo → fatiga → recuperación → mejora']),
    ('Resistencia', '03', ['FC máx ≈ 220 − edad · reserva = máx − reposo', 'Karvonen: reposo + % · reserva · pulso 15 s × 4']),
    ('Fuerza', '04', ['Concéntrica, excéntrica, isométrica', 'Técnica: espalda neutra, rodillas alineadas, espirar en el esfuerzo']),
    ('Calentamiento', '05', ['General → específico · suave → intenso · 10-15 min', 'Dinámicos antes; estáticos 20-30 s después · sin rebotes']),
    ('Programa', '06', ['FITT: frecuencia, intensidad, tiempo, tipo · objetivos SMART', 'Carga = RPE (0-10) × minutos · subir poco a poco']),
    ('Nutrición', '07', ['Plato: ½ verduras y frutas, ¼ cereales integrales, ¼ proteínas, agua', 'Hidratación antes, durante y después · 8-10 h de sueño']),
    ('Primeros auxilios', '08', ['PAS · 112 · no responde y no respira: compresiones + DEA', '5-6 cm, 100-120/min, 30:2 · PLS si respira']),
    ('Táctica', '09', ['Ataque: conservar, avanzar, marcar · desmarque, apoyo, amplitud', 'Defensa: recuperar, frenar, proteger · marcaje, ayudas, repliegue']),
    ('Expresión', '10', ['Cuerpo, espacio, tiempo, energía, relación', 'Contar en ochos · unísono, canon, espejo · acrosport seguro']),
    ('Medio natural', '11', ['1:25 000 → 1 cm = 250 m · curvas juntas = pendiente', 'Plan, tiempo, agua, aviso · no dejar rastro']),
    ('Sociedad', '12', ['Juego limpio, igualdad, inclusión', 'Respirar 4-6 · dopaje y violencia fuera · ocio activo']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Educación Física de 1.º de Bachillerato: salud, entrenamiento, frecuencia cardiaca, fuerza, calentamiento, planificación, nutrición, primeros auxilios, táctica, expresión corporal, medio natural y deporte en la sociedad.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
