from ej import *

E = {
    1: [
        num('¿Cuántas corcheas caben en un compás de <b>3/4</b>?', 6, ['3 negras; cada negra = 2 corcheas.'], ['3 · 2 = 6 corcheas.']),
        num('Un metrónomo marca <b>120 ppm</b>. ¿Cuántos segundos dura cada pulso?', 0.5, ['60 s / 120.'], ['60 / 120 = 0,5 s.'], u='s'),
        opc('El compás 6/8 es…', ['compuesto (el pulso se divide en 3)', 'simple', 'irregular'], 0, ['Dos pulsos de negra con puntillo.'], ['Compuesto.']),
    ],
    2: [
        orden('Ordena los intervalos de la escala mayor.', ['T', 'T', 's', 'T', 'T', 'T', 's'], ['Do-Re-Mi-Fa: entre Mi y Fa hay semitono.'], ['T T s T T T s.']),
        opc('El acorde Do-Mi-Sol es…', ['mayor', 'menor', 'disminuido'], 0, ['Do-Mi: 4 semitonos.'], ['Tercera mayor (4 semitonos): acorde mayor.']),
        rel('Une cada grado.', [('I', 'tónica'), ('IV', 'subdominante'), ('V', 'dominante')], ['La dominante tiende a volver a la tónica.'], ['I tónica, IV subdominante, V dominante.']),
    ],
    3: [
        rel('Une cada forma.', [('AB', 'binaria'), ('ABA', 'ternaria'), ('ABACA', 'rondó')], ['El rondó vuelve siempre a A.'], ['AB binaria, ABA ternaria, ABACA rondó.']),
        rel('Une cada textura.', [('una sola melodía sin acompañamiento', 'monodía'), ('melodía con acordes debajo', 'melodía acompañada'), ('varias melodías independientes a la vez', 'contrapunto')], ['Contrapunto: voces independientes.'], ['Monodía, melodía acompañada y contrapunto.']),
        opc('Un motivo que se repite una y otra vez es un…', ['ostinato', 'puente', 'coda'], 0, ['Obstinado.'], ['Ostinato.']),
    ],
    4: [
        rel('Une cada instrumento con su familia.', [('oboe', 'viento madera'), ('trompa', 'viento metal'), ('violonchelo', 'cuerda'), ('sintetizador', 'electrófono')], ['El oboe tiene caña.'], ['Oboe: madera.', 'Trompa: metal.', 'Violonchelo: cuerda.', 'Sintetizador: electrófono.']),
        opc('Distinguimos una flauta de un violín tocando la misma nota por su…', ['timbre', 'altura', 'duración'], 0, ['Armónicos.'], ['Timbre.']),
        orden('Ordena las voces de más aguda a más grave.', ['soprano', 'contralto', 'tenor', 'bajo'], ['Femeninas primero.'], ['Soprano, contralto, tenor, bajo.']),
    ],
    5: [
        rel('Une cada cualidad con su magnitud física.', [('altura', 'frecuencia (Hz)'), ('intensidad', 'amplitud (dB)')], ['Agudo = más hercios.'], ['Altura ↔ frecuencia.', 'Intensidad ↔ amplitud.']),
        num('Dos altavoces iguales a <b>80 dB</b> cada uno suenan juntos. ¿Cuántos dB?', 83, ['Dos fuentes iguales suman 3 dB.'], ['80 + 3 = 83 dB.'], u='dB'),
        opc('El sonido no se propaga…', ['en el vacío', 'en el agua', 'en el aire'], 0, ['Necesita un medio.'], ['En el vacío no hay medio.']),
    ],
    6: [
        num('Un minuto de audio calidad CD: 44 100 muestras/s × 16 bits × 2 canales. ¿Cuántos <b>bytes por segundo</b>?', 176400, ['16 bits = 2 bytes.'], ['44 100 · 2 bytes · 2 canales = 176 400 B/s.'], u='B/s'),
        rel('Une cada formato.', [('MP3', 'comprimido con pérdida'), ('FLAC', 'comprimido sin pérdida'), ('WAV', 'sin comprimir'), ('MIDI', 'instrucciones, no sonido')], ['MIDI no guarda audio.'], ['MP3, FLAC, WAV y MIDI.']),
        opc('Un DAW es…', ['un programa para grabar y mezclar por pistas', 'un micrófono', 'un estilo musical'], 0, ['Digital Audio Workstation.'], ['Estación de audio digital.']),
    ],
    7: [
        num('¿Cuántos compases tiene un blues clásico?', 12, ['Blues de…'], ['12 compases.']),
        orden('Ordena la evolución del jazz.', ['Nueva Orleans', 'swing', 'bebop', 'jazz modal', 'fusión'], ['Empieza a principios del XX.'], ['Nueva Orleans → swing → bebop → modal → fusión.']),
        opc('El corazón del jazz es…', ['la improvisación', 'la partitura fija', 'el coro'], 0, ['Se inventa en el momento.'], ['Improvisación.']),
    ],
    8: [
        rel('Une cada década con un estilo.', [('años 50', 'rock and roll'), ('años 70', 'punk y disco'), ('años 80', 'videoclip y sintetizadores'), ('siglo XXI', 'trap y streaming')], ['El rock and roll mezcla blues y country.'], ['50: rock and roll.', '70: punk y disco.', '80: videoclip.', 'XXI: trap.']),
        opc('El hip hop nació en…', ['el Bronx (Nueva York) en los años 70', 'Liverpool en los 60', 'Viena en el XVIII'], 0, ['Barrios de Nueva York.'], ['El Bronx, años 70.']),
        opc('El rock and roll nace de…', ['blues y country', 'ópera y zarzuela', 'flamenco y jota'], 0, ['Raíces estadounidenses.'], ['Blues y country.']),
    ],
    9: [
        num('¿En qué año el flamenco fue declarado Patrimonio Inmaterial de la Humanidad?', 2010, ['Hace unos 15 años.'], ['2010.']),
        rel('Une cada cante con su origen.', [('taranta, cartagenera, minera', 'cantes de las minas (La Unión)'), ('soleá y bulería', 'palos con compás de 12')], ['La Unión: Festival del Cante de las Minas.'], ['Cantes mineros y palos de 12.']),
        opc('En el compás de 12 de la soleá, los acentos caen en…', ['3, 6, 8, 10 y 12', '1, 5 y 9', 'todos los tiempos'], 0, ['Cinco acentos.'], ['3, 6, 8, 10, 12.']),
    ],
    10: [
        rel('Une cada manifestación.', [('auroros', 'salves al amanecer'), ('cuadrillas', 'Fiesta de Barranda'), ('parranda', 'baile en pareja')], ['Barranda está en Caravaca.'], ['Auroros, cuadrillas y parranda.']),
        opc('La música tradicional se transmite sobre todo…', ['oralmente', 'por partituras impresas', 'por la radio'], 0, ['De generación en generación.'], ['Oralmente.']),
        opc('El flamenco de La Unión y Cartagena se llama…', ['cantes de las minas', 'jota aragonesa', 'muiñeira'], 0, ['Mineros.'], ['Cantes de las minas.']),
    ],
    11: [
        rel('¿Diegética o extradiegética?', [('un personaje toca el piano en la escena', 'diegética'), ('violines de fondo en una escena de amor', 'extradiegética'), ('suena la radio del coche del protagonista', 'diegética')], ['Diegética: los personajes la oyen.'], ['Piano y radio: diegética.', 'Violines de fondo: extradiegética.']),
        opc('Un tema musical asociado a un personaje es un…', ['leitmotiv', 'jingle', 'ostinato'], 0, ['Motivo conductor.'], ['Leitmotiv.']),
        opc('La música de videojuegos suele ser…', ['adaptativa y en bucle', 'siempre en directo', 'sin ritmo'], 0, ['Cambia según la acción.'], ['Adaptativa y en bucle.']),
    ],
    12: [
        opc('Para improvisar en grupo sin «desafinar», una buena escala es…', ['la pentatónica', 'la cromática', 'ninguna'], 0, ['Cinco notas.'], ['Pentatónica: casi cualquier combinación suena bien.']),
        opc('Usar una canción comercial en tu vídeo de YouTube requiere…', ['permiso o licencia', 'nada si es corta', 'citar el título'], 0, ['Derechos de autor.'], ['Permiso o licencia (o música libre de derechos).']),
        vf('Profesiones de la música…', [('técnico de sonido', True), ('productor', True), ('docente de música', True), ('dentista', False)], ['Muchas salidas.'], ['Sonido, producción, docencia, interpretación, composición.']),
    ],
}
