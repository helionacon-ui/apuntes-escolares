from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Texto', ['diálogos y', 'acotaciones'], AC), ('Director', ['interpreta', 'y ensaya'], C2), ('Actores', ['voz, gesto,', 'movimiento'], C3), ('Público', ['ve la', 'función'], C5)],
               label='Del texto a la representación', bw=104)
    rows = [('Tragedia', 'final desgraciado', AC), ('Comedia', 'humor, final feliz', C2), ('Drama', 'mezcla de ambas', C3),
            ('Entremés / paso', 'pieza breve y cómica', C4), ('Actos y escenas', 'escena: entra o sale alguien', C5),
            ('Aparte / monólogo', 'al público / solo', C6)]
    f2 = tabla(rows, x2=150, size=13, label='Subgéneros y partes')
    return [('El hecho teatral', f1, 'El teatro está completo cuando se representa ante el público.'),
            ('Subgéneros', f2, 'Las acotaciones van entre paréntesis y en cursiva.')]


T = dict(
    n=11, id='teatro', titulo='El teatro', bloque='Educación literaria', saberes=['C4', 'C1'],
    objetivo='Reconocer los rasgos del texto teatral (diálogo, acotaciones, actos y escenas), distinguir tragedia, comedia y drama, y leer, escribir y representar escenas breves.',
    flash=[
        'Texto teatral: diálogo + acotaciones.',
        'Acotaciones: indicaciones del autor sobre escena, gestos y movimientos.',
        'Partes: actos (o jornadas) y escenas.',
        'Tragedia, comedia y drama; piezas breves: entremés, sainete.',
        'Monólogo (habla solo) y aparte (habla al público).',
    ],
    cero=[
        'El teatro se escribe para ser visto.',
        'No hay narrador: los personajes hablan directamente.',
        'Leer teatro es imaginar la representación.',
    ],
    fondo=[
        ('El texto dramático', r'''<p>El teatro tiene dos partes: el <b>texto</b> escrito por el dramaturgo y la <b>representación</b>. En el texto aparecen el nombre del personaje, sus palabras (<b>diálogo</b>) y las <b>acotaciones</b> entre paréntesis, que indican el decorado, la luz, los gestos o el tono. Se organiza en <b>actos</b> (en el teatro clásico español, <b>jornadas</b>) y <b>escenas</b>.</p>'''),
        ('Subgéneros', r'''<p><b>Tragedia</b>: personajes elevados enfrentados a un destino fatal; acaba mal. <b>Comedia</b>: personajes corrientes en situaciones divertidas; acaba bien y critica costumbres. <b>Drama</b>: mezcla elementos de ambas. Piezas breves cómicas: <b>paso</b>, <b>entremés</b> y <b>sainete</b>. También hay teatro musical (ópera, zarzuela) y teatro de títeres.</p>'''),
        ('La representación', r'''<p>Intervienen el director, los actores, los escenógrafos, el vestuario, la iluminación y el sonido. En la Región hay salas con temporada estable, como el Teatro Romea de Murcia o el Teatro Circo de Cartagena, y muchos institutos tienen grupo de teatro. El teatro romano de Cartagena (siglo I a. C.) muestra que esta forma de arte es muy antigua.</p>
<div class="box"><b>Formato</b> PABLO.— (<i>Mirando por la ventana.</i>) Ya llueve otra vez.</div>'''),
    ],
    reel='l1e-t11-teatro', sim=('escena', 'Partes de una escena', 'Lee cada línea de la escena inventada y di si es diálogo, acotación, aparte o monólogo.'),
    ejemplos=[
        dict(t='Acotación', enun='Escribe una acotación para el inicio de una escena en la playa.',
             sol='<p>Lugar, hora, decorado y personajes.</p><p class="sol-ok">(Una playa al atardecer. Se oyen gaviotas. LUCÍA, sentada en una toalla, mira el móvil.)</p>'),
        dict(t='Subgénero', enun='Dos vecinos discuten por una gallina y todo acaba en risas. ¿Qué subgénero es?',
             sol='<p>Breve, cómico y costumbrista.</p><p class="sol-ok">Un entremés o un sainete (pieza breve cómica).</p>'),
        dict(t='Pasar a teatro', enun='Convierte en diálogo teatral: «Ana preguntó a su padre si podía ir al concierto, y él le dijo que sí, pero que volviera a las once».',
             sol='<p>Nombre, raya y acotación.</p><p class="sol-ok">ANA.— Papá, ¿puedo ir al concierto?<br>PADRE.— (<i>Sonriendo.</i>) Sí, pero a las once en casa.</p>'),
    ],
    test=[
        dict(q='Las acotaciones sirven para…', o=[
            ('indicar decorado, gestos y movimientos', True, 'Son instrucciones del autor.'),
            ('contar la historia como un narrador', False, 'En el teatro no hay narrador.'),
            ('rimar los versos', False, 'No.'),
            ('resumir la obra', False, 'No.')]),
        dict(q='La obra con final desgraciado y personajes nobles es…', o=[
            ('la tragedia', True, 'Destino fatal.'),
            ('la comedia', False, 'Acaba bien.'),
            ('el entremés', False, 'Cómico.'),
            ('el sainete', False, 'Cómico.')]),
        dict(q='Cuando un personaje habla para el público sin que los demás lo oigan, es…', o=[
            ('un aparte', True, 'Convención teatral.'),
            ('un diálogo', False, 'No.'),
            ('una acotación', False, 'No.'),
            ('un acto', False, 'No.')]),
        dict(q='Una nueva escena empieza cuando…', o=[
            ('entra o sale algún personaje', True, 'Cambian los personajes en escena.'),
            ('termina la obra', False, 'No.'),
            ('acaba un verso', False, 'No.'),
            ('cambia el narrador', False, 'No hay narrador.')]),
    ],
    trucos=['Paréntesis y cursiva = acotación.', 'Tragedia mal, comedia bien, drama mezcla.', 'Lee en voz alta: el teatro se oye.'],
    errores=['Buscar un narrador en el teatro.', 'Confundir acto y escena.', 'Escribir acotaciones sin paréntesis.'],
    videos=[('pSUdAr45OYI', 'El género dramático: lo que necesitas saber sobre el teatro', 'La Coma Criminal')],
    mas=r'''<p>Con dos o tres compañeros, escribid y representad una escena de tres minutos con acotaciones, un aparte y un final sorpresa.</p>''',
)
