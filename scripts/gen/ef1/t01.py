from svgs import *
from ._fig import tabla, rejilla


def figs():
    cab = ['5-17 años', 'Adultos (18-64)']
    filas = [('Aeróbica', ['media de 60 min/día', '150-300 min/semana']),
             ('Vigorosa y fuerza', ['3 días/semana', 'fuerza: 2 días/semana']),
             ('Sedentarismo', ['limitar pantallas', 'romper el tiempo sentado'])]
    f1 = rejilla(cab, filas, w0=110, cw=180, rh=34, size=10.5, label='Recomendaciones de la OMS (2020)')
    rows = [('Moderada', 'puedes hablar pero no cantar: caminar rápido, bici suave', C3), ('Vigorosa', 'te cuesta hablar: correr, nadar rápido, partido', C5),
            ('Fuerza', 'músculos contra resistencia: autocargas, gomas, saltos', C2), ('Sedentaria', 'sentado o tumbado despierto: pantallas, clase, coche', MU),
            ('Prueba del habla', 'forma sencilla de estimar la intensidad', AC), ('Algo es mejor que nada', 'cada minuto activo suma', C6)]
    f2 = tabla(rows, x2=190, size=12, label='Intensidades')
    return [('Cuánta actividad física', f1, 'A los 16-17 años sigue vigente la recomendación juvenil: una media de 60 minutos diarios.'),
            ('Intensidad', f2, 'La prueba del habla ayuda a distinguir intensidades sin aparatos.')]


T = dict(
    n=1, id='salud', titulo='Actividad física y salud: cuánto, cómo y por qué', bloque='Vida activa y saludable', saberes=['A1'],
    objetivo='Conocer las recomendaciones de actividad física de la OMS, distinguir intensidades y comportamientos sedentarios, valorar los beneficios físicos, mentales y sociales del ejercicio y analizar los propios hábitos con espíritu crítico.',
    flash=[
        'OMS (2020), de 5 a 17 años: media de 60 min al día de actividad moderada a vigorosa.',
        'Al menos 3 días por semana, actividades vigorosas y de fuerza muscular y ósea.',
        'Adultos: 150-300 min semanales moderados o 75-150 vigorosos, más fuerza 2 días.',
        'Sedentarismo: estar mucho tiempo sentado, aunque se haga deporte, también perjudica.',
        'Beneficios: corazón, huesos, músculos, sueño, estado de ánimo, concentración.',
    ],
    cero=[
        'Moverse es una de las mejores cosas que puedes hacer por tu salud.',
        'No hace falta ser deportista: caminar, bailar o ir en bici cuenta.',
        'Lo importante es la regularidad y disfrutarlo.',
    ],
    fondo=[
        ('Salud en tres dimensiones', r'''<p>La salud no es solo la ausencia de enfermedad: incluye el bienestar <b>físico</b>, <b>mental</b> y <b>social</b>. La actividad física regular mejora la capacidad del corazón y los pulmones, fortalece huesos y músculos, ayuda a mantener un peso saludable y reduce el riesgo de enfermedades crónicas en la edad adulta. También mejora el <b>sueño</b>, la <b>concentración</b> y el <b>estado de ánimo</b>, reduce la ansiedad y favorece las relaciones sociales cuando se practica en grupo.</p>'''),
        ('Las recomendaciones de la OMS', r'''<p>La Organización Mundial de la Salud publicó en 2020 sus directrices. Para niños y adolescentes de <b>5 a 17 años</b>: una <b>media de 60 minutos diarios</b> de actividad física <b>moderada a vigorosa</b>, sobre todo aeróbica, e incorporar actividades <b>vigorosas</b> y de <b>fortalecimiento muscular y óseo</b> al menos <b>3 días por semana</b>. Para adultos de 18 a 64 años: <b>150 a 300 minutos</b> semanales de actividad moderada, o 75 a 150 de vigorosa (o una combinación), más ejercicios de fuerza al menos 2 días. En todas las edades, se recomienda <b>limitar el tiempo sedentario</b>, especialmente frente a pantallas.</p>
<div class="box trap"><b>Cuidado</b> Hacer una hora de deporte no compensa estar sentado el resto del día: hay que interrumpir los periodos largos sentado con pausas activas.</div>'''),
        ('Intensidad y sedentarismo', r'''<p>La <b>intensidad</b> puede estimarse con la <b>prueba del habla</b>: en actividad moderada puedes hablar, pero no cantar; en vigorosa apenas puedes decir unas palabras seguidas. También se usa la frecuencia cardiaca y la escala de esfuerzo percibido (temas 3 y 6). El <b>comportamiento sedentario</b> es cualquier actividad despierto, sentado o tumbado, con muy poco gasto de energía: clases, deberes, transporte en coche, pantallas. Un adolescente puede ser activo (hace deporte) y a la vez muy sedentario (pasa diez horas sentado).</p>'''),
        ('Analizar tus hábitos', r'''<p>Para mejorar, empieza por <b>medir</b>: anota durante una semana cuántos minutos haces de actividad moderada y vigorosa y cuántas horas pasas sentado. Busca oportunidades fáciles: ir andando o en bici al instituto, subir escaleras, quedar para pasear o jugar, hacer pausas activas al estudiar. En Cartagena y Murcia hay paseos marítimos, vías verdes y carriles bici que facilitan moverse a diario.</p>'''),
    ],
    reel='ef1-t1-salud', sim=('minutos', 'Mi semana activa', 'Introduce tus minutos de actividad y tus horas sentado de cada día y compáralos con las recomendaciones de la OMS.'),
    ejemplos=[
        dict(t='¿Cumple la recomendación?', enun=r'''<p>Lucía, de 16 años, hace 1 h de baloncesto martes y jueves, va andando 20 min al instituto (ida y vuelta, 5 días) y el sábado sale 90 min en bici. ¿Cumple la media de 60 min diarios?</p>''',
             sol=r'''<p>Semana: 2·60 + 5·20 + 90 = 120 + 100 + 90 = <b>310 min</b>. Media diaria: 310 / 7 ≈ <b>44 min</b>. No llega a 60. Le faltan unos 110 min a la semana: por ejemplo, un día más de deporte y algo más de bici o paseo.</p>'''),
        dict(t='Moderada o vigorosa', enun=r'''<p>Clasifica: subir una cuesta en bici sin poder hablar; pasear al perro charlando; partido de fútbol; bailar con ritmo rápido.</p>''',
             sol=r'''<p>Subir la cuesta: <b>vigorosa</b>. Pasear charlando: <b>ligera o moderada</b> según el ritmo. Partido de fútbol: <b>vigorosa</b> en muchos momentos. Baile rápido: <b>moderada a vigorosa</b>. Aplica la prueba del habla.</p>'''),
        dict(t='Pausas activas', enun=r'''<p>Diseña una rutina de pausa activa de 3 minutos para cada hora de estudio.</p>''',
             sol=r'''<p>Respuesta abierta. Por ejemplo: 30 s de movilidad de cuello y hombros, 30 s de sentadillas suaves, 30 s de subir y bajar un escalón, 30 s de estiramientos de piernas, 1 min caminando por la casa y bebiendo agua. Lo importante es <b>levantarse</b> y activar grandes grupos musculares.</p>'''),
    ],
    test=[
        dict(q='La OMS recomienda a los jóvenes de 5-17 años…', o=[
            ('Una media de 60 min diarios de actividad moderada a vigorosa', True, 'Directrices de 2020.'),
            ('30 min a la semana', False, 'Muy por debajo.'),
            ('Solo deporte de competición', False, 'Cualquier actividad cuenta.'),
            ('150 min al día', False, 'No.')]),
        dict(q='Según la prueba del habla, en actividad vigorosa…', o=[
            ('Apenas puedes decir unas palabras seguidas', True, 'Respiración muy agitada.'),
            ('Puedes cantar', False, 'Eso es ligera.'),
            ('Hablas con normalidad', False, 'Eso es ligera o moderada.'),
            ('No respiras', False, 'No.')]),
        dict(q='Una persona que entrena 1 h y pasa 10 h sentada es…', o=[
            ('Activa pero muy sedentaria', True, 'Son dos dimensiones distintas.'),
            ('Totalmente saludable', False, 'El tiempo sentado también cuenta.'),
            ('Inactiva', False, 'Hace actividad.'),
            ('Deportista profesional', False, 'No.')]),
        dict(q='Los ejercicios de fuerza en jóvenes se recomiendan…', o=[
            ('Al menos 3 días por semana', True, 'Músculos y huesos.'),
            ('Nunca', False, 'Son beneficiosos con buena técnica.'),
            ('Solo a partir de los 18', False, 'No.'),
            ('Una vez al mes', False, 'No.')]),
    ],
    trucos=['Cuenta minutos, no solo días de deporte.', 'Prueba del habla: hablar sí, cantar no = moderada.', 'Cada 60 min sentado, 3 min en pie.'],
    errores=['Pensar que solo cuenta el deporte reglado.', 'Creer que el deporte compensa todo el tiempo sentado.', 'Confundir actividad física con ejercicio de alta intensidad.'],
    videos=[('xyPYJ0K9e2Y', 'Ejercicio físico para niños: beneficios del deporte', 'Smile and Learn - Español')],
    mas=r'''<p>Lleva un registro de tu actividad durante dos semanas y plantéate un objetivo realista (por ejemplo, +15 min diarios). Comprueba cómo cambian tu sueño y tu ánimo.</p>''',
)
