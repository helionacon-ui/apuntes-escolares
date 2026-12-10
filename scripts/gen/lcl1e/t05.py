from svgs import *
from ._fig import tabla, caja


def figs():
    b = ''
    capas = [('Titular', 'lo esencial en pocas palabras', AC, 500), ('Entradilla', 'qué, quién, cuándo, dónde, cómo, por qué', C2, 400), ('Cuerpo', 'detalles por orden de importancia', C3, 300), ('Datos menores', '', C5, 200)]
    y = 10
    for t, d, c, w in capas:
        x = (540 - w) / 2
        b += f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="6" fill="{c}" opacity=".15" stroke="{c}"/>' + txt(270, y + 18, t, c, 13.5, 'middle', True) + (txt(270, y + 33, d, FG, 11.5, 'middle') if d else '')
        y += 46
    f1 = svg(540, y + 4, b, 'La pirámide invertida')
    rows = [('Instrucciones', 'pasos numerados, imperativo', AC), ('Normas', 'deber, se prohíbe…', C2),
            ('Correo y mensajes', 'saludo, cuerpo, despedida', C3), ('Anuncio', 'eslogan, imagen, persuasión', C4), ('Noticia', 'hecho reciente, objetiva', C5),
            ('Opinión', 'columna, carta al director', C6)]
    f2 = tabla(rows, x2=140, size=12.5, label='Textos de la vida cotidiana y de los medios')
    return [('La noticia', f1, 'Si cortas el final de una noticia, lo importante sigue ahí.'),
            ('Textos de cada día', f2, 'Cada género tiene su forma: reconocerla ayuda a leer y a escribir.')]


T = dict(
    n=5, id='textos-medios', titulo='Textos de la vida cotidiana y de los medios', bloque='Comunicación', saberes=['B4', 'B1', 'B5'],
    objetivo='Reconocer y escribir textos instructivos, normativos, correos y mensajes, distinguir información y opinión en los medios y redactar una noticia con su estructura de pirámide invertida.',
    flash=[
        'Instrucciones: pasos ordenados, imperativo o infinitivo.',
        'Noticia: hecho reciente, objetivo; titular, entradilla y cuerpo.',
        'Las 6 preguntas: qué, quién, cuándo, dónde, cómo y por qué.',
        'Información (noticia, reportaje) ≠ opinión (editorial, columna).',
        'Publicidad: quiere convencer para que compres o hagas algo.',
    ],
    cero=[
        'Leemos textos útiles a diario: recetas, normas, avisos, mensajes.',
        'En los medios conviene separar lo que pasó de lo que alguien opina.',
        'Antes de compartir algo, comprueba la fuente.',
    ],
    fondo=[
        ('Textos instructivos y normativos', r'''<p>Dicen cómo hacer algo (recetas, manuales, instrucciones de un juego) o qué normas seguir (reglamentos, normas del centro). Rasgos: pasos <b>numerados</b> y ordenados, verbos en <b>imperativo</b> (<i>mezcla</i>) o <b>infinitivo</b> (<i>mezclar</i>), frases cortas, a veces dibujos. Las normas usan <i>deber, estar prohibido, se ruega</i>.</p>'''),
        ('La noticia', r'''<p>Informa de un <b>hecho reciente</b> de interés con <b>objetividad</b>. Estructura de <b>pirámide invertida</b>: <b>titular</b> (breve, atractivo), <b>entradilla</b> (resume respondiendo a <i>qué, quién, cuándo, dónde, cómo y por qué</i>) y <b>cuerpo</b> (amplía, de lo más a lo menos importante). Se escribe en tercera persona y suele citar fuentes.</p>
<div class="box"><b>Ejemplo de titular y entradilla</b> «Voluntarios retiran 300 kilos de plástico de la playa de El Gorguel. Un grupo de 80 estudiantes de Cartagena limpió ayer la cala dentro de una campaña escolar de cuidado del litoral.» (noticia inventada para el ejemplo)</div>'''),
        ('Opinión, publicidad y bulos', r'''<p>Los géneros de <b>opinión</b> (editorial, columna, carta al director) defienden un punto de vista y van firmados (menos el editorial). La <b>publicidad</b> quiere persuadir: eslóganes, imágenes, famosos, promesas. Un <b>bulo</b> imita a una noticia pero es falso: desconfía de titulares exagerados, sin fecha ni fuente, que piden que reenvíes el mensaje.</p>
<div class="box trap"><b>Cuidado</b> Un mensaje de WhatsApp a un profesor no se escribe igual que a un amigo: adecúa el registro.</div>'''),
    ],
    reel='l1e-t5-medios', sim=('noticia', 'Redacción de noticias', 'Elige las respuestas a las seis preguntas y mira cómo se construyen el titular y la entradilla.'),
    ejemplos=[
        dict(t='Instrucciones', enun='Escribe en cuatro pasos cómo preparar un vaso de leche con cacao.',
             sol='<p>Pasos numerados e imperativo.</p><p class="sol-ok">1. Coge un vaso. 2. Llénalo de leche. 3. Añade dos cucharadas de cacao. 4. Remueve hasta que se disuelva.</p>'),
        dict(t='Información u opinión', enun='¿Información u opinión? a) «El AVE llegó a Murcia en diciembre de 2022». b) «El AVE es lo mejor que le ha pasado a la ciudad».',
             sol='<p>Hechos comprobables frente a valoraciones.</p><p class="sol-ok">a) Información (dato comprobable). b) Opinión (valoración personal).</p>'),
        dict(t='Entradilla', enun='Ordena en una entradilla: el viernes / el instituto / una feria de ciencia / en Lorca / con 40 experimentos.',
             sol='<p>Qué, quién, cuándo, dónde, cómo.</p><p class="sol-ok">Un instituto de Lorca organizó el viernes una feria de ciencia con 40 experimentos.</p>'),
    ],
    test=[
        dict(q='La parte de la noticia que resume lo esencial tras el titular es…', o=[
            ('la entradilla', True, 'Responde a las preguntas básicas.'),
            ('el cuerpo', False, 'Amplía los datos.'),
            ('el pie de foto', False, 'Explica la imagen.'),
            ('el eslogan', False, 'Es de la publicidad.')]),
        dict(q='En las instrucciones de una receta predominan…', o=[
            ('el imperativo o el infinitivo', True, 'Ordenan los pasos.'),
            ('los adjetivos valorativos', False, 'No.'),
            ('el pretérito imperfecto', False, 'No.'),
            ('las metáforas', False, 'No.')]),
        dict(q='¿Cuál es un género de opinión?', o=[
            ('la columna', True, 'Firmada y subjetiva.'),
            ('la noticia', False, 'Informa.'),
            ('el parte meteorológico', False, 'Informa.'),
            ('la crónica deportiva', False, 'Mezcla, pero sobre todo informa.')]),
        dict(q='Señal típica de un bulo:', o=[
            ('pide reenviarlo y no cita fuente', True, 'Desconfía.'),
            ('lleva fecha y autor', False, 'Eso da fiabilidad.'),
            ('enlaza a un organismo oficial', False, 'Eso da fiabilidad.'),
            ('aparece en varios medios serios', False, 'Eso da fiabilidad.')]),
    ],
    trucos=['Pirámide invertida: lo importante, arriba.', '6 preguntas: qué, quién, cuándo, dónde, cómo, por qué.', 'Antes de reenviar: ¿quién lo dice?, ¿cuándo?, ¿dónde más aparece?'],
    errores=['Mezclar opinión en una noticia.', 'Instrucciones desordenadas.', 'Escribir a un profesor como a un amigo.'],
    videos=[('YmfuXQMMZg4', 'Texto periodístico: la noticia', 'logue1980')],
    mas=r'''<p>Escribe una noticia (unas 150 palabras) sobre algo que haya pasado en tu centro: titular, entradilla y cuerpo. Después, escribe una breve columna de opinión sobre el mismo hecho y compara los dos textos.</p>''',
)
