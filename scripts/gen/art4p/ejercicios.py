from ej import *

E = {
    1: [
        rel('Une cada arte con su material principal.', [('arquitectura', 'edificios'), ('escultura', 'volumen en piedra, madera o metal'), ('música', 'sonidos'), ('cine', 'imágenes en movimiento')],
            ['La arquitectura construye.'], ['Arquitectura: edificios.', 'Escultura: volumen.', 'Música: sonidos.', 'Cine: imágenes en movimiento.']),
        orden('Ordena los pasos para mirar una obra.', ['Mirar despacio', 'Describir lo que veo', 'Decir qué siento', 'Dar mi opinión'], ['Primero, mirar.'], ['Mirar, describir, sentir y opinar.']),
        vf('En un concierto…', [('Escucho en silencio.', True), ('Aplaudo al final.', True), ('Hablo por teléfono.', False)], ['Respetamos a músicos y público.'], ['Silencio durante la música y aplauso al final.']),
    ],
    2: [
        rel('Une cada línea.', [('quebrada', 'hecha de trozos rectos con picos'), ('ondulada', 'sube y baja suave como las olas'), ('curva', 'cambia de dirección sin picos')], ['Quebrada = rota en trozos.'], ['Quebrada: picos.', 'Ondulada: olas.', 'Curva: sin picos.']),
        opc('¿Cuál es una forma geométrica?', ['un triángulo', 'una nube', 'una hoja'], 0, ['Se dibuja con regla o compás.'], ['El triángulo es geométrica; la nube y la hoja son formas libres.']),
        opc('La textura es…', ['cómo es una superficie al tocarla o al verla', 'el color', 'el tamaño'], 0, ['Lisa, rugosa…'], ['Textura: cómo se siente o se ve una superficie.']),
    ],
    3: [
        rel('¿Qué secundario sale?', [('amarillo + cian', 'verde'), ('amarillo + magenta', 'naranja'), ('magenta + cian', 'violeta')], ['Mezcla dos primarios.'], ['Amarillo + cian = verde.', 'Amarillo + magenta = naranja.', 'Magenta + cian = violeta.']),
        vf('¿Es un color frío?', [('azul', True), ('naranja', False), ('verde', True), ('rojo', False)], ['Fríos: como el agua y el hielo.'], ['Fríos: azul, verde, violeta.', 'Cálidos: amarillo, naranja, rojo.']),
        opc('Para hacer un azul más claro añado…', ['blanco', 'negro', 'rojo'], 0, ['Blanco aclara.'], ['Blanco aclara; negro oscurece.']),
    ],
    4: [
        rel('¿Técnica seca o húmeda?', [('acuarela', 'húmeda'), ('ceras', 'seca'), ('témpera', 'húmeda'), ('lápices de colores', 'seca')], ['Húmeda: lleva agua.'], ['Acuarela y témpera: húmedas.', 'Ceras y lápices: secas.']),
        opc('Pegar trozos de papel, tela y revistas en un dibujo es…', ['collage', 'acuarela', 'modelado'], 0, ['Recortar y pegar.'], ['Collage.']),
        opc('Una técnica de volumen es…', ['modelar barro', 'dibujar con lápiz', 'pintar con ceras'], 0, ['Tiene tres dimensiones.'], ['El modelado da volumen.']),
    ],
    5: [
        rel('Une cada plano.', [('plano general', 'se ve todo el lugar'), ('plano medio', 'de la cintura para arriba'), ('primer plano', 'solo la cara')], ['Cuanto más cerca, más grande la cara.'], ['General: todo.', 'Medio: cintura arriba.', 'Primer plano: cara.']),
        opc('En un cómic, el recuadro donde habla el narrador se llama…', ['cartela', 'bocadillo', 'viñeta'], 0, ['No es lo que dice un personaje.'], ['Cartela: texto del narrador.']),
        opc('Quiero usar una foto que ha hecho otra persona. ¿Qué hago?', ['Pido permiso y digo quién es el autor', 'La uso y ya está', 'Digo que es mía'], 0, ['Las fotos tienen autor.'], ['Pedimos permiso y citamos al autor.']),
    ],
    6: [
        orden('Ordena los pasos para hacer un vídeo.', ['Idea', 'Guion', 'Storyboard', 'Grabar', 'Montar'], ['El storyboard dibuja las escenas antes de grabar.'], ['Idea, guion, storyboard, grabar y montar.']),
        num('¿Cuántas imágenes por segundo muestra el cine más o menos?', 24, ['Entre 20 y 30.'], ['Unas 24 imágenes por segundo.']),
        opc('Un taumatropo es…', ['un juguete óptico que une dos dibujos al girar', 'un instrumento musical', 'una cámara'], 0, ['Un pájaro y una jaula…'], ['Al girar rápido vemos los dos dibujos juntos.']),
    ],
    7: [
        rel('Une cada cualidad del sonido.', [('altura', 'agudo o grave'), ('duración', 'largo o corto'), ('intensidad', 'fuerte o suave'), ('timbre', 'quién o qué suena')],
            ['El timbre te dice si es una flauta o un violín.'], ['Altura: agudo/grave.', 'Duración: largo/corto.', 'Intensidad: fuerte/suave.', 'Timbre: quién suena.']),
        opc('Reconoces la voz de tu madre sin verla gracias al…', ['timbre', 'pulso', 'silencio'], 0, ['Cada voz tiene su «color».'], ['El timbre.']),
        opc('Un sonido desagradable y desordenado es…', ['ruido', 'música', 'silencio'], 0, ['Como una obra en la calle.'], ['Ruido.']),
    ],
    8: [
        orden('Ordena las notas.', ['Do', 'Re', 'Mi', 'Fa', 'Sol', 'La', 'Si'], ['Do, re, mi…'], ['Do, Re, Mi, Fa, Sol, La, Si.']),
        rel('Une cada figura con sus tiempos.', [('redonda', '4'), ('blanca', '2'), ('negra', '1'), ('corchea', '½')], ['La redonda es la más larga.'], ['Redonda 4, blanca 2, negra 1, corchea ½.']),
        num('¿Cuántas negras caben en una blanca?', 2, ['La blanca dura 2 tiempos.'], ['Blanca = 2 tiempos; negra = 1. Caben 2.']),
    ],
    9: [
        opc('Un compás con un pulso fuerte y dos débiles es de…', ['3 tiempos', '2 tiempos', '4 tiempos'], 0, ['FUER-te, dé-bil, dé-bil.'], ['1 fuerte + 2 débiles = 3 tiempos (como un vals).']),
        opc('«Allegro» quiere decir…', ['rápido y alegre', 'muy lento', 'sin sonido'], 0, ['Allegro se parece a alegre.'], ['Allegro: rápido. Andante: a paso normal. Lento: despacio.']),
        opc('El pulso es…', ['el latido regular de la música', 'el nombre de la canción', 'la letra'], 0, ['Como un reloj.'], ['Pulso: regular, siempre igual.']),
    ],
    10: [
        rel('Une cada instrumento con su familia.', [('violín', 'cuerda'), ('trompeta', 'viento'), ('castañuelas', 'percusión'), ('flauta', 'viento')], ['Cuerda: tiene cuerdas.'], ['Violín: cuerda.', 'Trompeta y flauta: viento.', 'Castañuelas: percusión.']),
        opc('Nuestro primer instrumento es…', ['la voz', 'el piano', 'el tambor'], 0, ['Lo llevamos siempre.'], ['La voz.']),
        opc('Una orquesta es…', ['muchos instrumentos de varias familias tocando juntos', 'un solo instrumento', 'un baile'], 0, ['Cuerda, viento, percusión…'], ['Muchas familias juntas.']),
    ],
    11: [
        rel('Une cada tradición.', [('Cante de las Minas', 'La Unión'), ('aguilandos', 'cuadrillas en Navidad'), ('trovo', 'versos improvisados')], ['El trovo se inventa en el momento.'], ['Cante de las Minas: La Unión.', 'Aguilandos: cuadrillas.', 'Trovo: improvisación.']),
        opc('El folclore es…', ['la música y los bailes del pueblo', 'música de la radio', 'un instrumento'], 0, ['Se transmite de mayores a jóvenes.'], ['Folclore: tradición popular.']),
        opc('La parranda y la jota son…', ['bailes en pareja', 'comidas', 'cuadros'], 0, ['Se bailan en fiestas.'], ['Bailes tradicionales en pareja.']),
    ],
    12: [
        orden('Ordena el proceso de un proyecto artístico.', ['Idea', 'Plan', 'Crear', 'Ensayar', 'Presentar'], ['Primero se piensa.'], ['Idea, plan, crear, ensayar y presentar.']),
        vf('En el teatro hay…', [('personajes', True), ('diálogo', True), ('decorado', True), ('árbitro', False)], ['Piensa en una función.'], ['Personajes, diálogo, decorado y público. El árbitro es del deporte.']),
        opc('Trabajar en equipo es…', ['escuchar las ideas de todos', 'hacer lo que yo diga', 'trabajar solo'], 0, ['Todas las ideas cuentan.'], ['Escuchar y decidir juntos.']),
    ],
}
