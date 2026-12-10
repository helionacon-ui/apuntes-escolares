from ej import *

E = {
    1: [
        rel('Une cada obra de la Región con su arte.', [('los pasos de Salzillo', 'escultura'), ('el Teatro Romano de Cartagena', 'arquitectura'), ('la fachada de la Catedral de Murcia', 'arquitectura barroca')],
            ['Salzillo hizo figuras de madera.'], ['Salzillo: escultura en madera.', 'Teatro Romano: arquitectura romana.', 'Catedral: fachada barroca.']),
        opc('El patrimonio artístico es…', ['la herencia artística que debemos cuidar', 'un museo cualquiera', 'el dinero de los artistas'], 0, ['Lo heredamos de quienes vivieron antes.'], ['La herencia que cuidamos para el futuro.']),
        orden('Ordena los pasos para comentar una obra.', ['Mirar', 'Describir', 'Sentir', 'Opinar'], ['Opinar va al final.'], ['Mirar, describir, sentir y opinar.']),
    ],
    2: [
        rel('Une cada composición.', [('simétrica', 'las dos mitades son iguales'), ('asimétrica', 'las mitades son distintas pero equilibradas'), ('regla de los tercios', 'lo importante en las líneas que dividen en tres')],
            ['Simetría = espejo.'], ['Simétrica: espejo.', 'Asimétrica: distinta pero equilibrada.', 'Tercios: líneas a un tercio.']),
        opc('Una hoja y una nube son formas…', ['orgánicas', 'geométricas', 'rectas'], 0, ['Vienen de la naturaleza.'], ['Orgánicas: libres, de la naturaleza.']),
        opc('Una textura que se ve pero no se toca (dibujada) es…', ['visual', 'táctil', 'sonora'], 0, ['Solo con la vista.'], ['Textura visual.']),
    ],
    3: [
        rel('Une cada color con su complementario.', [('azul', 'naranja'), ('rojo', 'verde'), ('amarillo', 'violeta')], ['Están opuestos en el círculo cromático.'], ['Azul ↔ naranja.', 'Rojo ↔ verde.', 'Amarillo ↔ violeta.']),
        vf('¿Es un color secundario?', [('verde', True), ('azul', False), ('naranja', True), ('violeta', True)], ['Se obtienen mezclando dos primarios.'], ['Verde, naranja y violeta: secundarios.', 'Azul: primario.']),
        opc('Para pintar un cuadro tranquilo y frío usarías…', ['azules y verdes', 'rojos y naranjas', 'solo negro'], 0, ['Fríos: el mar, el hielo.'], ['Azules y verdes transmiten calma y frío.']),
    ],
    4: [
        rel('Une cada técnica.', [('acuarela', 'húmeda y transparente'), ('témpera', 'húmeda y opaca'), ('pastel', 'seca'), ('papel maché', 'volumen')], ['Transparente: se ve el papel debajo.'], ['Acuarela: transparente.', 'Témpera: opaca.', 'Pastel: seca.', 'Papel maché: volumen.']),
        opc('Tallar una figura en un jabón es una técnica de…', ['volumen', 'dibujo', 'collage'], 0, ['Tiene tres dimensiones.'], ['Volumen (tallar).']),
        opc('Crear arte con botellas y cartones usados…', ['cuida el planeta y es creativo', 'no es arte', 'está prohibido'], 0, ['Reutilizar.'], ['El arte reciclado cuida el planeta.']),
    ],
    5: [
        rel('Une cada plano o ángulo.', [('plano detalle', 'una parte pequeña, como unos ojos'), ('picado', 'cámara desde arriba'), ('contrapicado', 'cámara desde abajo'), ('plano general', 'todo el paisaje')],
            ['Picado: miras hacia abajo.'], ['Detalle: una parte.', 'Picado: desde arriba (hace pequeño).', 'Contrapicado: desde abajo (hace grande).', 'General: todo.']),
        opc('Para que un personaje parezca poderoso, la cámara se pone…', ['en contrapicado', 'en picado', 'muy lejos'], 0, ['Desde abajo se ve más grande.'], ['El contrapicado engrandece.']),
        opc('¿Puedo publicar en internet una foto de un compañero?', ['Solo con su permiso', 'Sí, siempre', 'Sí, si sale guapo'], 0, ['Privacidad.'], ['Solo con permiso (y el de su familia).']),
    ],
    6: [
        orden('Ordena las fases de una producción audiovisual.', ['Idea', 'Guion', 'Storyboard', 'Rodaje', 'Montaje'], ['El montaje junta las tomas al final.'], ['Idea → guion → storyboard → rodaje → montaje.']),
        num('Un corto de stop motion dura <b>10 segundos</b> a <b>12 fotos por segundo</b>. ¿Cuántas fotos hay que hacer?', 120, ['Multiplica segundos × fotos por segundo.'], ['10 × 12 = 120 fotos.'], u='fotos'),
        opc('Cada imagen fija de una película se llama…', ['fotograma', 'viñeta', 'escena'], 0, ['Unas 24 por segundo.'], ['Fotograma.']),
    ],
    7: [
        opc('El sonido es…', ['una vibración que viaja por el aire', 'una luz', 'un color'], 0, ['Toca tu garganta al hablar.'], ['Una vibración que viaja por el aire (u otro medio).']),
        rel('Une cada palabra musical.', [('forte', 'fuerte'), ('piano', 'suave'), ('agudo', 'sonido alto, fino'), ('grave', 'sonido bajo, gordo')], ['Piano en italiano es «suave».'], ['forte: fuerte.', 'piano: suave.', 'agudo: fino.', 'grave: gordo.']),
        opc('Escuchar música muy alta con cascos mucho tiempo…', ['puede dañar el oído', 'mejora el oído', 'no pasa nada'], 0, ['El oído se cuida.'], ['Puede dañar el oído: volumen moderado.']),
    ],
    8: [
        num('¿Cuántas corcheas caben en una blanca?', 4, ['Blanca 2 tiempos; corchea ½.'], ['2 : ½ = 4 corcheas.']),
        num('Suma los tiempos: <b>negra + blanca + corchea + corchea</b>.', 4, ['Negra 1, blanca 2, corchea ½.'], ['1 + 2 + ½ + ½ = 4 tiempos.']),
        opc('En clave de sol, la nota de la segunda línea es…', ['Sol', 'Do', 'Mi'], 0, ['La clave le da su nombre.'], ['Sol.']),
    ],
    9: [
        rel('Une cada compás con su música.', [('2/4', 'marcha'), ('3/4', 'vals o parranda'), ('4/4', 'la mayoría de canciones')], ['El vals se cuenta 1-2-3.'], ['2/4: marcha.', '3/4: vals.', '4/4: canciones.']),
        opc('La diferencia entre pulso y ritmo es que…', ['el pulso es regular y el ritmo combina sonidos largos y cortos', 'son lo mismo', 'el ritmo nunca cambia'], 0, ['El pulso es como un reloj.'], ['Pulso: regular. Ritmo: largos y cortos.']),
        orden('Ordena el tempo de más lento a más rápido.', ['lento', 'andante', 'allegro'], ['Andante = a paso de andar.'], ['Lento → andante → allegro.']),
    ],
    10: [
        rel('Une cada voz.', [('soprano', 'mujer, aguda'), ('contralto', 'mujer, grave'), ('tenor', 'hombre, aguda'), ('bajo', 'hombre, grave')], ['Soprano es la más aguda.'], ['Soprano: mujer aguda.', 'Contralto: mujer grave.', 'Tenor: hombre agudo.', 'Bajo: hombre grave.']),
        rel('Une cada instrumento con su familia.', [('violín', 'cuerda frotada'), ('guitarra', 'cuerda pulsada'), ('clarinete', 'viento madera'), ('trompeta', 'viento metal')], ['Frotada: con arco.'], ['Violín: frotada.', 'Guitarra: pulsada.', 'Clarinete: viento madera.', 'Trompeta: viento metal.']),
        opc('Una rondalla toca sobre todo…', ['guitarras, laúdes y bandurrias', 'trompetas', 'tambores'], 0, ['Instrumentos de cuerda pulsada.'], ['Cuerda pulsada: guitarra, laúd, bandurria.']),
    ],
    11: [
        rel('Une cada tradición.', [('auroros', 'cantos religiosos al amanecer'), ('Cante de las Minas', 'La Unión'), ('trovo', 'versos improvisados'), ('Bando de la Huerta', 'traje huertano')], ['Aurora = amanecer.'], ['Auroros: amanecer.', 'Cante de las Minas: La Unión.', 'Trovo: improvisación.', 'Bando: huertano.']),
        vf('Instrumentos del folclore murciano…', [('laúd', True), ('bandurria', True), ('castañuelas', True), ('sintetizador', False)], ['Instrumentos tradicionales.'], ['Laúd, bandurria y castañuelas: tradicionales.']),
        opc('El folclore se transmite…', ['de generación en generación', 'solo por internet', 'en los libros de texto'], 0, ['De abuelos a nietos.'], ['De generación en generación.']),
    ],
    12: [
        orden('Ordena el proceso creativo.', ['Idea', 'Investigar', 'Planificar', 'Crear', 'Presentar', 'Valorar'], ['Valorar es mirar cómo ha salido.'], ['Idea, investigar, planificar, crear, presentar y valorar.']),
        rel('Une cada elemento de la danza.', [('espacio', 'dónde me muevo'), ('tiempo', 'rápido o lento'), ('energía', 'fuerte o suave')], ['Danza = movimiento en el espacio y el tiempo.'], ['Espacio: dónde.', 'Tiempo: velocidad.', 'Energía: fuerza.']),
        opc('La escenografía es…', ['el decorado del escenario', 'la ropa de los actores', 'el texto'], 0, ['Escena + grafía.'], ['Escenografía: decorado. Vestuario: ropa. Guion: texto.']),
    ],
}
