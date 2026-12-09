from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Proteger', ['asegura la zona', 'para ti y la víctima'], AC), ('Avisar', ['112: qué, dónde,', 'cuántos'], C5), ('Socorrer', ['valora y actúa', 'sin agravar'], C6)],
               label='Conducta PAS', bw=124, gap=30, h=66, size=11.5)
    f2 = flujo([('¿Responde?', ['háblale y', 'tócale los hombros'], AC), ('¿Respira normal?', ['abre la vía aérea', 'mira, escucha, siente 10 s'], C3),
                ('No respira: 112', ['pide un DEA', 'altavoz del móvil'], C5), ('30 compresiones', ['centro del pecho', '5-6 cm, 100-120/min'], C4),
                ('2 insuflaciones', ['si sabes hacerlas;', 'si no, solo compresiones'], C2), ('DEA', ['enciéndelo y', 'sigue sus órdenes'], C6)],
               label='Soporte vital básico (adulto)', bw=104, gap=22, h=66, size=10.5, filas=2)
    return [('PAS', f1, 'Antes de ayudar, asegúrate de que no hay peligro para ti: un herido más no ayuda a nadie.'),
            ('Soporte vital básico', f2, 'Si una persona no responde y no respira con normalidad, llama al 112 y comprime el pecho fuerte y rápido hasta que llegue ayuda.')]


T = dict(
    n=8, id='auxilios', titulo='Prevención de lesiones y primeros auxilios', bloque='Organización de la actividad', saberes=['B2'],
    objetivo='Aplicar medidas de prevención de lesiones en la actividad física, actuar ante lesiones deportivas frecuentes y realizar correctamente la conducta PAS, la posición lateral de seguridad y la secuencia de soporte vital básico con desfibrilador.',
    flash=[
        'PAS: Proteger, Avisar (112), Socorrer.',
        'No responde y no respira con normalidad: 112, compresiones y DEA.',
        'Compresiones: centro del pecho, 5-6 cm, 100-120 por minuto; 30:2 si sabes ventilar.',
        'Respira pero no responde: posición lateral de seguridad.',
        'Esguinces y golpes: reposo relativo, frío envuelto, compresión suave, elevación; y consulta.',
    ],
    cero=[
        'Saber qué hacer en una emergencia puede salvar una vida.',
        'Lo primero es no ponerse en peligro y llamar al 112.',
        'Hacer compresiones torácicas es fácil de aprender y muy eficaz.',
    ],
    fondo=[
        ('Prevenir lesiones', r'''<p>Muchas lesiones se evitan con un buen <b>calentamiento</b>, una <b>progresión</b> adecuada de la carga, <b>técnica</b> correcta, material y calzado apropiados, <b>descanso</b> suficiente e hidratación. Respeta las normas del juego y las instalaciones (porterías ancladas, suelo seco). Ante un <b>dolor agudo</b>, para: entrenar con dolor suele agravar el problema.</p>'''),
        ('Lesiones frecuentes', r'''<p><b>Esguince</b> (lesión de un ligamento, típica en el tobillo), <b>contusión</b> (golpe), <b>calambre</b> (contracción involuntaria; se alivia estirando suavemente el músculo), <b>herida</b> (lavar con agua y jabón, cubrir), <b>hemorragia nasal</b> (cabeza ligeramente hacia delante y presionar la nariz). Para golpes y torceduras, la pauta clásica es: <b>reposo relativo</b>, <b>frío</b> local envuelto en un paño (nunca hielo directo) durante periodos cortos, <b>compresión</b> suave y <b>elevación</b>; y que lo valore un profesional sanitario si hay mucho dolor, deformidad o no se puede apoyar.</p>'''),
        ('PAS y llamada al 112', r'''<p><b>Proteger</b>: asegura la zona (tráfico, agua, electricidad) antes de acercarte. <b>Avisar</b>: llama al <b>112</b> (gratuito, en toda la Unión Europea) y explica con calma qué ha pasado, dónde estás exactamente, cuántas víctimas hay y su estado; no cuelgues hasta que te lo digan. <b>Socorrer</b>: valora si la persona <b>responde</b> y si <b>respira</b> con normalidad, y actúa sin agravar las lesiones (no muevas a quien haya podido lesionarse el cuello o la espalda, salvo peligro).</p>'''),
        ('Soporte vital básico y DEA', r'''<p>Si la persona <b>no responde y no respira con normalidad</b> (o solo hace boqueadas), está en parada cardiaca: llama al <b>112</b> (con el altavoz del móvil), pide que traigan un <b>desfibrilador</b> (DEA) y empieza las <b>compresiones torácicas</b>: talón de una mano en el centro del pecho, la otra encima, brazos rectos, hundiendo <b>5-6 cm</b> a un ritmo de <b>100-120 por minuto</b> y dejando que el pecho vuelva arriba. Si sabes hacerlo, alterna <b>30 compresiones y 2 insuflaciones</b>; si no, haz solo compresiones sin parar. En cuanto llegue el DEA, enciéndelo y sigue sus instrucciones de voz: es seguro y está pensado para cualquier persona. Si la persona <b>respira</b> pero no responde, colócala en <b>posición lateral de seguridad</b> y vigila su respiración.</p>
<div class="box trap"><b>Cuidado</b> Esta guía no sustituye a un curso práctico. Pregunta en tu centro o en tu ayuntamiento por formación en RCP: se aprende en pocas horas.</div>'''),
    ],
    reel='ef1e-t8-auxilios', sim=('rcp', 'Ritmo y secuencia de RCP', 'Primero ordena los pasos del soporte vital básico. Después, sigue el pulso visual a 110 por minuto para interiorizar el ritmo de las compresiones.'),
    ejemplos=[
        dict(t='Llamada al 112', enun=r'''<p>Un compañero se desploma en la pista del polideportivo y no responde. Escribe lo que dirías al 112.</p>''',
             sol=r'''<p>«Estoy en el polideportivo [nombre y calle] de [municipio]. Un chico de unos 17 años se ha desplomado, <b>no responde y no respira con normalidad</b>. Vamos a empezar la reanimación. Hay un desfibrilador en conserjería.» Y seguir las instrucciones del operador sin colgar.</p>'''),
        dict(t='Ritmo', enun=r'''<p>¿Cuántas compresiones haces en 2 minutos a 110 por minuto? ¿Y cuánto tiempo tardas en hacer 30?</p>''',
             sol=r'''<p>En 2 min: <b>220</b> compresiones. 30 compresiones a 110/min: 30 / 110 · 60 ≈ <b>16 s</b>. Por eso un ciclo 30:2 dura unos 20-25 s.</p>'''),
        dict(t='Esguince', enun=r'''<p>Una compañera se tuerce el tobillo y no puede apoyarlo. ¿Qué haces?</p>''',
             sol=r'''<p>Que deje la actividad y no apoye; <b>frío</b> envuelto en un paño durante periodos cortos, <b>elevar</b> el pie y una <b>compresión</b> suave. Como no puede apoyar, debe valorarla un profesional sanitario; avisa al profesor y a la familia.</p>'''),
    ],
    test=[
        dict(q='PAS significa…', o=[
            ('Proteger, Avisar, Socorrer', True, 'En ese orden.'),
            ('Parar, Ayudar, Salir', False, 'No.'),
            ('Pulso, Aire, Sangre', False, 'No.'),
            ('Preguntar, Andar, Sentar', False, 'No.')]),
        dict(q='Las compresiones torácicas en un adulto se hacen a…', o=[
            ('100-120 por minuto, 5-6 cm', True, 'Fuerte y rápido.'),
            ('60 por minuto, 1 cm', False, 'Insuficiente.'),
            ('200 por minuto', False, 'Demasiado rápido.'),
            ('Solo cuando hay pulso', False, 'No.')]),
        dict(q='Si una persona no responde pero respira con normalidad…', o=[
            ('Posición lateral de seguridad y vigilar', True, 'Y llamar al 112.'),
            ('Compresiones', False, 'Solo si no respira con normalidad.'),
            ('Darle agua', False, 'Nunca a alguien inconsciente.'),
            ('Dejarla sola', False, 'No.')]),
        dict(q='El DEA…', o=[
            ('Da instrucciones de voz y puede usarlo cualquiera', True, 'Es seguro.'),
            ('Solo lo pueden usar médicos', False, 'No.'),
            ('Se usa en personas conscientes', False, 'No.'),
            ('Sustituye a la llamada al 112', False, 'No.')]),
    ],
    trucos=['No responde + no respira normal = 112 + compresiones + DEA.', 'Ritmo de canción de unos 110 pulsaciones por minuto.', 'El hielo, siempre envuelto.'],
    errores=['Retrasar la llamada al 112.', 'Confundir boqueadas con respiración normal.', 'Poner hielo directamente sobre la piel.'],
    videos=[('WY_P5naFGlo', 'Reanimación cardiopulmonar básica: guía paso a paso', 'Clínica Universidad de Navarra'), ('urkGw3sg2WU', 'El Summa-112 te enseña a hacer una reanimación cardiopulmonar', 'Comunidad de Madrid'), ('EtdYprHNfWA', 'Jóvenes Seguros. Conducta PAS', 'Fundación Mapfre')],
    mas=r'''<p>Localiza dónde están los desfibriladores de tu instituto y de tu polideportivo y explica a tu familia cómo actuar ante una parada cardiaca.</p>''',
)
