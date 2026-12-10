from svgs import *
from ._fig import tabla, rejilla


def figs():
    cab = ['Qué es', 'Ejemplo']
    filas = [('F · Frecuencia', ['veces por semana', '4 días']), ('I · Intensidad', ['nivel de esfuerzo (FC, RPE)', '60-75 % reserva; RPE 5-6']),
             ('T · Tiempo', ['duración de la sesión', '40 min']), ('T · Tipo', ['actividad elegida', 'carrera + circuito de fuerza'])]
    f1 = rejilla(cab, filas, w0=110, cw=150, rh=26, size=11.5, label='El modelo FITT')
    rows = [('0-1', 'reposo, muy muy fácil', MU), ('2-3', 'fácil: puedes hablar sin problema', C6), ('4-6', 'moderado: hablas con frases cortas', C3),
            ('7-8', 'intenso: apenas unas palabras', C5), ('9-10', 'máximo: no puedes mantenerlo', C4), ('Uso', 'puntúa la sesión al terminar y anótala', AC)]
    f2 = tabla(rows, x2=80, size=12, label='Escala de esfuerzo percibido (0-10)')
    return [('FITT', f1, 'Con cuatro variables se describe cualquier programa de actividad física.'),
            ('Esfuerzo percibido', f2, 'La escala subjetiva de 0 a 10 es sencilla y se relaciona bien con la frecuencia cardiaca.')]


T = dict(
    n=6, id='programa', titulo='Planificar tu programa de actividad física', bloque='Organización de la actividad', saberes=['B1', 'A1'],
    objetivo='Diseñar, aplicar y evaluar un programa personal de actividad física con el modelo FITT, objetivos SMART y la escala de esfuerzo percibido, ajustándolo a las propias necesidades y a las recomendaciones de salud.',
    flash=[
        'FITT: Frecuencia, Intensidad, Tiempo y Tipo.',
        'Objetivos SMART: específicos, medibles, alcanzables, relevantes y con plazo.',
        'Escala de esfuerzo percibido (RPE) de 0 a 10.',
        'Evaluación inicial → plan → registro → revisión.',
        'Incluir resistencia, fuerza, flexibilidad y días de descanso.',
    ],
    cero=[
        'Un plan te ayuda a ser constante y a ver tu progreso.',
        'Empieza por algo que te guste y que puedas mantener.',
        'Apuntar lo que haces es la mejor forma de mejorar.',
    ],
    fondo=[
        ('Evaluación inicial y objetivos', r'''<p>Antes de planificar, conoce tu punto de partida: cuánta actividad haces, cómo te encuentras en pruebas sencillas (por ejemplo, minutos de carrera continua, planchas, flexibilidad de piernas) y qué te gusta. Después fija <b>objetivos SMART</b>: <b>específicos</b> («correr 30 min seguidos», no «ponerme en forma»), <b>medibles</b>, <b>alcanzables</b>, <b>relevantes</b> para ti y con un <b>plazo</b> («en 8 semanas»).</p>'''),
        ('El modelo FITT', r'''<p>Para cada tipo de actividad, decide la <b>Frecuencia</b> (días por semana), la <b>Intensidad</b> (zona de frecuencia cardiaca o esfuerzo percibido), el <b>Tiempo</b> (duración de cada sesión) y el <b>Tipo</b> (correr, nadar, bailar, circuito de fuerza…). Un programa completo combina actividad <b>aeróbica</b> casi todos los días, <b>fuerza</b> al menos 3 días, <b>flexibilidad</b> y <b>descanso</b>. Ajusta una variable cada vez cuando quieras progresar.</p>'''),
        ('Controlar la intensidad', r'''<p>La <b>escala de esfuerzo percibido</b> (RPE, en inglés) va de 0 (reposo) a 10 (máximo). Al terminar cada sesión, puntúa lo duro que ha sido. Multiplicar la RPE por los minutos da una <b>carga de la sesión</b> (por ejemplo, 6 × 40 = 240 unidades), útil para comparar semanas y evitar subidas bruscas. Se puede combinar con la frecuencia cardiaca del tema 3.</p>
<div class="box trap"><b>Cuidado</b> Un programa que no te gusta no durará. Elige actividades que disfrutes y que encajen en tu horario real.</div>'''),
        ('Registrar y revisar', r'''<p>Lleva un <b>diario</b> (en papel o en una hoja de cálculo propia, sin necesidad de apps que pidan cuenta) con fecha, actividad, duración, RPE y sensaciones. Cada 2-4 semanas revisa: ¿se cumple el plan?, ¿mejoran las pruebas?, ¿hay cansancio excesivo? Ajusta en consecuencia. Integra actividades cotidianas (ir andando o en bici) y aprovecha instalaciones y espacios públicos de tu municipio.</p>'''),
    ],
    reel='ef1e-t6-programa', sim=('fitt', 'Planificador FITT', 'Define días, minutos, intensidad y días de fuerza de tu plan: el simulador calcula la carga semanal y comprueba si cumples las recomendaciones.'),
    ejemplos=[
        dict(t='Objetivo SMART', enun=r'''<p>Transforma en SMART: «quiero estar más en forma».</p>''',
             sol=r'''<p>«<b>Correr 30 minutos seguidos a ritmo cómodo (RPE 5) dentro de 8 semanas, entrenando 3 días por semana</b>». Es específico, medible, alcanzable, relevante y con plazo.</p>'''),
        dict(t='Carga de sesión', enun=r'''<p>Lunes: 40 min, RPE 6. Miércoles: 30 min, RPE 7. Sábado: 60 min, RPE 4. Calcula la carga semanal.</p>''',
             sol=r'''<p>40·6 + 30·7 + 60·4 = 240 + 210 + 240 = <b>690 unidades</b>. La semana siguiente, para progresar con prudencia, no conviene subir mucho más de un 10 %: unas 760.</p>'''),
        dict(t='Revisar un plan', enun=r'''<p>El plan de Hugo: 6 días de fútbol de 90 min a tope, sin fuerza ni descanso. ¿Qué cambiarías?</p>''',
             sol=r'''<p>Incluir al menos <b>1-2 días de descanso</b> o actividad suave, variar intensidades (no todo a tope), añadir <b>fuerza</b> y <b>flexibilidad</b> 2-3 días (también previenen lesiones) y vigilar las señales de fatiga.</p>'''),
    ],
    test=[
        dict(q='En FITT, la «I» significa…', o=[
            ('Intensidad', True, 'Nivel de esfuerzo.'),
            ('Individualidad', False, 'Es un principio, no parte de FITT.'),
            ('Intervalo', False, 'No.'),
            ('Inicio', False, 'No.')]),
        dict(q='Un objetivo SMART debe ser…', o=[
            ('Específico, medible, alcanzable, relevante y con plazo', True, 'Las cinco letras.'),
            ('Muy ambicioso y sin fecha', False, 'No.'),
            ('Igual para todos', False, 'No.'),
            ('Secreto', False, 'No.')]),
        dict(q='Carga de una sesión de 50 min con RPE 6…', o=[
            ('300', True, '50 × 6.'),
            ('56', False, 'Has sumado.'),
            ('8,3', False, 'Has dividido.'),
            ('600', False, 'No.')]),
        dict(q='Un programa completo incluye…', o=[
            ('Aeróbico, fuerza, flexibilidad y descanso', True, 'Equilibrado.'),
            ('Solo carrera', False, 'Incompleto.'),
            ('Solo fuerza', False, 'Incompleto.'),
            ('Entrenar todos los días al máximo', False, 'Riesgo de sobrecarga.')]),
    ],
    trucos=['Escribe tu plan en una tabla FITT.', 'RPE × minutos = carga.', 'Revisa cada 2-4 semanas.'],
    errores=['Objetivos vagos.', 'No registrar las sesiones.', 'Planes que no caben en tu horario.'],
    videos=[('5uPNITUDMgg', 'Principios del entrenamiento deportivo para escolares', 'EJERCICIO FÍSICO Y SALUD')],
    mas=r'''<p>Diseña tu programa de 8 semanas con FITT, regístralo en una hoja de cálculo propia y presenta al final una gráfica de tu carga semanal y de tus pruebas inicial y final.</p>''',
)
