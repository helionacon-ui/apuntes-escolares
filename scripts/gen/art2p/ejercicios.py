from ej import *

E = {
    1: [
        rel('Une cada arte con lo que usa.', [('pintura', 'colores y pinceles'), ('música', 'sonidos'), ('danza', 'movimientos del cuerpo'), ('escultura', 'barro, piedra o madera')],
            ['Piensa con qué trabaja cada artista.'], ['Pintura: colores.', 'Música: sonidos.', 'Danza: el cuerpo.', 'Escultura: materiales para dar forma.']),
        vf('En un museo…', [('Miro las obras con atención.', True), ('Toco los cuadros.', False), ('Hablo en voz baja.', True)],
           ['Las obras se cuidan para que todos las vean.'], ['Miramos sin tocar y hablamos bajito.']),
        opc('Al mirar un cuadro, una buena pregunta es…', ['¿Qué veo y qué siento?', '¿Cuánto pesa?', '¿Quién llega antes?'], 0,
            ['El arte nos hace sentir cosas.'], ['Nos preguntamos qué vemos y qué nos hace sentir.']),
    ],
    2: [
        rel('Une cada línea con su nombre.', [('〰', 'ondulada'), ('⟋⟍⟋⟍', 'en zigzag'), ('🌀', 'espiral'), ('—', 'recta')],
            ['Mira su forma.'], ['〰 ondulada.', 'Picos: zigzag.', 'Vuelta y vuelta: espiral.', 'Sin curvas: recta.']),
        opc('Muchos puntos seguidos forman…', ['una línea', 'un color', 'un sonido'], 0, ['Ponlos muy juntos.'], ['Muchos puntos seguidos hacen una línea.']),
        rel('Une cada cosa con su textura.', [('lija', 'rugosa'), ('cristal', 'lisa'), ('peluche', 'suave')], ['Tócalos con la imaginación.'], ['Lija: rugosa.', 'Cristal: liso.', 'Peluche: suave.']),
    ],
    3: [
        rel('¿Qué color sale al mezclar?', [('amarillo + azul', 'verde'), ('amarillo + rojo', 'naranja'), ('rojo + azul', 'morado')],
            ['Mezcla con la imaginación.'], ['Amarillo + azul = verde.', 'Amarillo + rojo = naranja.', 'Rojo + azul = morado.']),
        vf('¿Es un color primario?', [('amarillo', True), ('verde', False), ('rojo', True), ('azul', True)],
           ['Los primarios no salen de mezclar otros.'], ['Primarios: amarillo, rojo y azul.', 'El verde sale de mezclar.']),
        opc('¿Cuál es un color <b>cálido</b>?', ['naranja', 'azul', 'verde'], 0, ['Cálido como el fuego y el sol.'], ['Rojo, naranja y amarillo son cálidos.']),
    ],
    4: [
        rel('Une cada técnica con lo que se hace.', [('collage', 'recortar y pegar'), ('modelar', 'dar forma a la plastilina'), ('estampar', 'pintar una esponja y apretar')],
            ['Piensa en las manos y los materiales.'], ['Collage: recortar y pegar.', 'Modelar: dar forma.', 'Estampar: apretar con pintura.']),
        opc('¿Con qué podemos crear un juguete reciclado?', ['un rollo de papel higiénico', 'un yogur abierto', 'nada'], 0, ['Reciclar es volver a usar.'], ['Un rollo de cartón sirve para hacer muchas cosas.']),
        vf('Al usar los materiales…', [('Las tijeras se pasan cerradas.', True), ('Recojo al terminar.', True), ('Me como la plastilina.', False)],
           ['Con cuidado y orden.'], ['Tijeras cerradas, todo recogido y la plastilina no se come.']),
    ],
    5: [
        rel('Une cada parte del cómic.', [('viñeta', 'cada cuadro'), ('bocadillo', 'lo que dice el personaje'), ('nube', 'lo que piensa'), ('onomatopeya', 'un sonido escrito')],
            ['¡Pum! es un sonido escrito.'], ['Viñeta: cada cuadro.', 'Bocadillo: lo que dice.', 'Nube: lo que piensa.', 'Onomatopeya: ¡pum!, ¡guau!']),
        opc('¿Cuál es una onomatopeya?', ['¡Guau!', 'perro', 'corre'], 0, ['Es un sonido.'], ['¡Guau! imita el ladrido.']),
        opc('Un cartel con una manzana y un niño sonriendo nos quiere decir…', ['que comer fruta es bueno', 'que llueve', 'que es de noche'], 0,
            ['Las imágenes cuentan cosas.'], ['Fruta + sonrisa: comer fruta es sano y nos hace bien.']),
    ],
    6: [
        opc('Los dibujos animados son…', ['muchos dibujos que cambian un poquito', 'un solo dibujo', 'fotos de verdad'], 0,
            ['Pasan muy rápido.'], ['Son muchos dibujos seguidos que cambian poco a poco.']),
        opc('Hacer fotos a la plastilina moviéndola poco a poco se llama…', ['stop motion', 'collage', 'karaoke'], 0, ['Para y mueve.'], ['Stop motion: foto, muevo un poco, foto…']),
        opc('¿Cómo vemos la tele o la tablet?', ['Poco rato y en familia', 'Todo el día solos', 'De noche en la cama'], 0, ['Las pantallas, con medida.'], ['Poco rato y acompañados.']),
    ],
    7: [
        rel('Une cada sonido con cómo es.', [('un trueno', 'fuerte'), ('un susurro', 'suave'), ('un pajarito', 'agudo'), ('un tambor grande', 'grave')],
            ['Agudo es fino; grave, gordo.'], ['Trueno: fuerte.', 'Susurro: suave.', 'Pajarito: agudo.', 'Tambor grande: grave.']),
        opc('Un sonido largo es…', ['el de una sirena que no para', 'una palmada', 'un pum'], 0, ['Dura mucho tiempo.'], ['La sirena dura mucho: es larga.']),
        vf('El silencio…', [('también forma parte de la música.', True), ('es cuando no suena nada.', True), ('es un instrumento.', False)],
           ['En música, callar a tiempo también cuenta.'], ['El silencio es no sonar, y la música lo usa.']),
    ],
    8: [
        opc('El pulso de la música es…', ['un latido que va siempre igual', 'una canción', 'un instrumento'], 0, ['Como el corazón.'], ['El pulso es el latido regular de la música.']),
        rel('Une cada música con su velocidad.', [('una nana para dormir', 'lenta'), ('una carrera de caballos', 'rápida')], ['¿Cuál te hace mover rápido?'], ['Nana: lenta.', 'Carrera: rápida.']),
        opc('La percusión corporal es hacer ritmo con…', ['palmas, pies y muslos', 'una flauta', 'la voz solo'], 0, ['El cuerpo es el instrumento.'], ['Palmas, pisotones y golpes en los muslos.']),
    ],
    9: [
        vf('Para cantar bien…', [('Respiro antes de cantar.', True), ('Grito muy fuerte.', False), ('Pongo la espalda recta.', True), ('Escucho a los demás.', True)],
           ['La voz se cuida.'], ['Respirar, espalda recta, sin gritar y escuchando al grupo.']),
        opc('La voz es…', ['un instrumento que todos tenemos', 'un juguete', 'un color'], 0, ['Con ella cantamos.'], ['La voz es nuestro instrumento.']),
        opc('Si me duele la garganta al cantar, es porque…', ['estoy gritando', 'canto bajito', 'respiro bien'], 0, ['Gritar daña la voz.'], ['Hay que cantar sin gritar.']),
    ],
    10: [
        rel('Une cada instrumento con su familia.', [('tambor', 'percusión'), ('guitarra', 'cuerda'), ('flauta', 'viento'), ('maracas', 'percusión')],
            ['Percusión: se golpea o agita. Cuerda: tiene cuerdas. Viento: se sopla.'], ['Tambor y maracas: percusión.', 'Guitarra: cuerda.', 'Flauta: viento.']),
        opc('Un bote con arroz cerrado puede ser…', ['unas maracas', 'una guitarra', 'una flauta'], 0, ['¿Qué pasa si lo agitas?'], ['Al agitarlo suena: maracas caseras.']),
        opc('La trompeta es de…', ['viento', 'cuerda', 'percusión'], 0, ['Se sopla.'], ['Se sopla: viento.']),
    ],
    11: [
        rel('Une cada fiesta con su lugar.', [('Caballos del Vino', 'Caravaca de la Cruz'), ('Carthagineses y Romanos', 'Cartagena'), ('Bando de la Huerta', 'Murcia')],
            ['Cartagena tiene historia romana.'], ['Caballos del Vino: Caravaca.', 'Carthagineses y Romanos: Cartagena.', 'Bando de la Huerta: Murcia.']),
        opc('Las cuadrillas cantan…', ['aguilandos en Navidad', 'en inglés', 'solo en la radio'], 0, ['Es música de la Región.'], ['Las cuadrillas cantan aguilandos y parrandas.']),
        opc('La jota y la parranda son…', ['bailes tradicionales', 'comidas', 'juegos de mesa'], 0, ['Se bailan en las fiestas.'], ['Son bailes y músicas tradicionales.']),
    ],
    12: [
        rel('Une cada títere con cómo se mueve.', [('de guante', 'metes la mano'), ('de hilos (marioneta)', 'con hilos desde arriba'), ('de dedo', 'en un dedo')],
            ['Mira su nombre.'], ['Guante: la mano dentro.', 'Marioneta: con hilos.', 'De dedo: en un dedo.']),
        orden('Ordena cómo preparamos una obra.', ['Tenemos una idea', 'Ensayamos', 'Hacemos la función'], ['Primero hay que pensar.'], ['Idea, ensayo y función.']),
        opc('Para hacer de un personaje usamos…', ['la voz, la cara y el cuerpo', 'solo los pies', 'una calculadora'], 0, ['Todo el cuerpo actúa.'], ['Voz, cara y cuerpo dan vida al personaje.']),
    ],
}
