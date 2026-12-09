from svgs import *
from ._fig import tabla


def figs():
    p = Plot(440, 230, (0, 100), (50, 210), pad=40)
    p.axes([0, 50, 100], [60, 100, 140, 180, 200], '% de la reserva cardiaca', 'pulsaciones/min')
    fcr, fcm = 65, 203
    for a, b, c, t in [(50, 60, C6, 'suave'), (60, 70, C3, 'aeróbica'), (70, 80, AC, 'aeróbica intensa'), (80, 90, C5, 'umbral'), (90, 100, C4, 'máxima')]:
        y1, y2 = fcr + a / 100 * (fcm - fcr), fcr + b / 100 * (fcm - fcr)
        p.rect(a, y1, b - a, y2 - y1, c, .35)
        p.label((a + b) / 2, y2 + 4, t, c, 10)
    p.seg(0, fcr, 100, fcm, FG, 2)
    f1 = p.render('Zonas de frecuencia cardiaca (ejemplo: 17 años, reposo 65)')
    rows = [('FC máxima estimada', '≈ 220 − edad (o 208 − 0,7 · edad)', AC), ('FC reposo', 'mídela al despertar, tumbado, 1 minuto', C2),
            ('Reserva', 'FC máx − FC reposo', C3), ('Karvonen', 'FC objetivo = FC reposo + % · reserva', C4),
            ('Tomar el pulso', 'radial o carotídeo, con dos dedos, 15 s × 4', C5), ('Aviso', 'son estimaciones: escucha también tus sensaciones', C6)]
    f2 = tabla(rows, x2=140, size=12, label='Cálculos básicos')
    return [('Zonas de entrenamiento', f1, 'La fórmula de Karvonen tiene en cuenta tu frecuencia de reposo, así que se adapta mejor a cada persona.'),
            ('Cómo calcularlas', f2, 'Las fórmulas de frecuencia máxima son medias de población: cada persona puede desviarse bastante.')]


T = dict(
    n=3, id='resistencia', titulo='Resistencia y control de la frecuencia cardiaca', bloque='Vida activa y saludable', saberes=['A2', 'B1'],
    objetivo='Diferenciar la resistencia aeróbica y anaeróbica, tomar el pulso correctamente, calcular zonas de entrenamiento con la fórmula de Karvonen y aplicar métodos continuos y fraccionados para mejorar la resistencia.',
    flash=[
        'Resistencia aeróbica: esfuerzos largos de intensidad baja o media con oxígeno suficiente.',
        'Anaeróbica: esfuerzos cortos e intensos, con deuda de oxígeno.',
        'FC máx estimada ≈ 220 − edad; FC objetivo = FC reposo + % · (FC máx − FC reposo).',
        'Zona aeróbica saludable: aproximadamente 60-80 % de la reserva.',
        'Métodos: carrera continua, fartlek, interválico.',
    ],
    cero=[
        'El corazón late más rápido cuanto más intenso es el ejercicio.',
        'Midiendo las pulsaciones sabes si vas suave o fuerte.',
        'Con entrenamiento, el corazón se vuelve más eficiente.',
    ],
    fondo=[
        ('Aeróbica y anaeróbica', r'''<p>En la <b>resistencia aeróbica</b>, el organismo obtiene energía con oxígeno suficiente: esfuerzos de varios minutos u horas a intensidad baja o media (correr suave, nadar, ir en bici). En la <b>anaeróbica</b>, el esfuerzo es tan intenso que el oxígeno no basta y se usa energía de reacciones rápidas: esfuerzos cortos (un sprint, una serie de 400 m) que producen fatiga pronto. Con el entrenamiento aeróbico el corazón bombea más sangre en cada latido, por lo que la <b>frecuencia de reposo</b> suele bajar.</p>'''),
        ('La frecuencia cardiaca', r'''<p>Se toma en la <b>muñeca</b> (pulso radial) o en el <b>cuello</b> (carotídeo, sin presionar fuerte), con los dedos índice y corazón, nunca con el pulgar. Cuenta 15 segundos y multiplica por 4. La <b>frecuencia máxima</b> se estima con fórmulas como <b>220 − edad</b> o <b>208 − 0,7 · edad</b>; son aproximaciones con un margen de error amplio. La <b>reserva</b> es la diferencia entre la máxima y la de reposo. Con la <b>fórmula de Karvonen</b>: FC objetivo = FC reposo + porcentaje × reserva.</p>
<div class="box trap"><b>Cuidado</b> No uses el pulgar para tomar el pulso: tiene su propio latido y puede confundirte.</div>'''),
        ('Zonas de intensidad', r'''<p>Como orientación: 50-60 % de la reserva, zona <b>suave</b> (calentamiento, recuperación); 60-70 %, <b>aeróbica</b> (mejora de la base); 70-80 %, <b>aeróbica intensa</b>; 80-90 %, <b>umbral</b> (ritmos de competición); más del 90 %, <b>máxima</b>, solo en esfuerzos cortos. Para la salud, la mayor parte del entrenamiento aeróbico se hace entre el 60 y el 80 %. Si notas mareo, dolor en el pecho o falta de aire anormal, <b>para</b> y avisa.</p>'''),
        ('Métodos de entrenamiento', r'''<p><b>Continuos</b>: carrera continua a ritmo constante (por ejemplo, 20-40 min en zona aeróbica) o <b>fartlek</b> («juego de velocidad»: cambios de ritmo libres según el terreno). <b>Fraccionados</b>: <b>interválico</b> (series con pausas incompletas, como 6 × 400 m con 1 min de recuperación) y <b>repeticiones</b> (pausas completas). Para empezar, lo más seguro es el continuo suave y aumentar poco a poco el tiempo.</p>'''),
    ],
    reel='ef1e-t3-resistencia', sim=('zonas', 'Calculadora de zonas', 'Introduce tu edad y tu frecuencia de reposo y obtén tus zonas de entrenamiento con la fórmula de Karvonen.'),
    ejemplos=[
        dict(t='Karvonen', enun=r'''<p>Pablo tiene 17 años y una FC de reposo de 65. Calcula su FC objetivo al 70 % con la fórmula 220 − edad.</p>''',
             sol=r'''<p>FC máx ≈ 220 − 17 = <b>203</b>. Reserva = 203 − 65 = <b>138</b>. FC objetivo = 65 + 0,70 · 138 = 65 + 96,6 ≈ <b>162 pulsaciones/min</b>.</p>'''),
        dict(t='Tomar el pulso', enun=r'''<p>Tras una serie cuentas 38 pulsaciones en 15 s. ¿Cuál es tu frecuencia? ¿En qué zona estabas si tu reserva es 138 y tu reposo 65?</p>''',
             sol=r'''<p>FC = 38 · 4 = <b>152</b>. Porcentaje de reserva = (152 − 65) / 138 ≈ 0,63 → <b>63 %</b>: zona aeróbica.</p>'''),
        dict(t='Elegir método', enun=r'''<p>Ana quiere poder correr 30 min seguidos y ahora aguanta 10. ¿Qué método le recomiendas?</p>''',
             sol=r'''<p>Un método <b>continuo</b> suave combinado con caminar: por ejemplo, alternar 5 min corriendo y 1 min andando, e ir alargando los tramos de carrera cada semana. Así progresa sin fatiga excesiva (principios de progresión y continuidad).</p>'''),
    ],
    test=[
        dict(q='La FC máxima estimada de alguien de 16 años con la fórmula clásica es…', o=[
            ('204', True, '220 − 16.'),
            ('236', False, 'Has sumado.'),
            ('180', False, 'No.'),
            ('160', False, 'No.')]),
        dict(q='La fórmula de Karvonen usa…', o=[
            ('La FC de reposo y la reserva cardiaca', True, 'FC reposo + % · reserva.'),
            ('Solo la edad', False, 'No.'),
            ('El peso', False, 'No.'),
            ('La altura', False, 'No.')]),
        dict(q='El pulso no debe tomarse con…', o=[
            ('El pulgar', True, 'Tiene latido propio.'),
            ('El índice y el corazón', False, 'Son los adecuados.'),
            ('El reloj', False, 'Un pulsómetro también sirve.'),
            ('15 s × 4', False, 'Es un método válido.')]),
        dict(q='El fartlek es un método…', o=[
            ('Continuo con cambios de ritmo', True, '«Juego de velocidad».'),
            ('De fuerza máxima', False, 'No.'),
            ('De flexibilidad', False, 'No.'),
            ('De relajación', False, 'No.')]),
    ],
    trucos=['Pulso: 15 s × 4.', 'Karvonen: reposo + % × (máx − reposo).', 'La mayor parte del tiempo, entre el 60 y el 80 %.'],
    errores=['Calcular el porcentaje directamente sobre la FC máxima y llamarlo Karvonen.', 'Tomar el pulso con el pulgar.', 'Pensar que la fórmula de la FC máxima es exacta.'],
    videos=[('ul-vHph2sYw', 'Método Karvonen: zonas de entrenamiento', 'YO SOY EL PROFE DE EDUCACIÓN FÍSICA')],
    mas=r'''<p>Mide tu frecuencia de reposo durante una semana al despertar y apunta la media. Repite dentro de dos meses de entrenamiento aeróbico regular y compara.</p>''',
)
