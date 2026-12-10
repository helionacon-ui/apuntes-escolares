/* Reels de Educación Física (2.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('e2p-t1-cuerpo', 1, 'Cuerpo', 'Conozco mi cuerpo', [
  { t: 'title', kick: 'TEMA 1', text: 'Mi cuerpo', sub: 'partes y lados', d: 6, say: 'Tema uno. Conozco mi cuerpo.' },
  { t: 'table', head: 'Partes', rows: [['Cabeza', 'y cuello'], ['Tronco', 'pecho y espalda', 'c2'], ['Piernas', 'rodilla y pie', 'c4']], d: 10 },
  { t: 'text', head: 'Lados', body: 'Derecha e izquierda.', d: 9, try: 1, tryq: 'Simón dice: tócate la nariz.' },
  E(['Partes', 'Lados', 'Respirar']) ],
  { after: 2, q: 'El codo está en…', o: ['el brazo', 'la pierna', 'la cabeza', 'el pie'], a: 0, why: 'Articulación.' }),
R('e2p-t2-desplazar', 2, 'Moverse', 'Andar y correr', [
  { t: 'title', kick: 'TEMA 2', text: 'Desplazarse', sub: 'andar, correr, reptar', d: 6, say: 'Tema dos. Andar, correr y desplazarse.' },
  { t: 'table', head: 'Formas', rows: [['Andar', 'paso a paso'], ['Cuadrupedia', 'a cuatro patas', 'c2'], ['Reptar', 'por el suelo', 'c4']], d: 10 },
  { t: 'text', head: 'Sin chocar', body: 'Mira y esquiva.', d: 9, try: 1, tryq: '¿Cómo anda un cangrejo?' },
  E(['Formas', 'Direcciones', 'Parar']) ],
  { after: 2, q: 'En el semáforo, en rojo…', o: ['me paro', 'corro', 'salto', 'ando'], a: 0, why: 'Rojo: parar.' }),
R('e2p-t3-saltar', 3, 'Saltos', 'Saltar y girar', [
  { t: 'title', kick: 'TEMA 3', text: 'Saltos', sub: 'y giros', d: 6, say: 'Tema tres. Saltos y giros.' },
  { t: 'table', head: 'Saltos', rows: [['Dos pies', 'canguro'], ['Pata coja', 'un pie', 'c2'], ['Comba', 'cuerda', 'c4']], d: 10 },
  { t: 'text', head: 'Caer', body: 'Rodillas dobladas, como un gato.', d: 9, try: 1, tryq: '¿Dónde se hace la voltereta?' },
  E(['Saltar', 'Caer', 'Girar']) ],
  { after: 2, q: 'La croqueta es…', o: ['rodar tumbado', 'un salto', 'correr', 'lanzar'], a: 0, why: 'Giro.' }),
R('e2p-t4-lanzar', 4, 'Lanzar', 'Lanzar y atrapar', [
  { t: 'title', kick: 'TEMA 4', text: 'Lanzar', sub: 'y atrapar', d: 6, say: 'Tema cuatro. Lanzar y atrapar.' },
  { t: 'table', head: 'Lanzar', rows: [['Mirar', 'el objetivo'], ['Brazo atrás', 'fuerza', 'c2'], ['Soltar', 'hacia allí', 'c4']], d: 10 },
  { t: 'text', head: 'Atrapar', body: 'Manos como una cesta.', d: 9, try: 1, tryq: '¿Qué haces si se queda corta?' },
  E(['Lanzar', 'Atrapar', 'Pasar']) ],
  { after: 2, q: 'Para atrapar miro…', o: ['la pelota', 'al cielo', 'al suelo', 'a otro lado'], a: 0, why: 'Todo el rato.' }),
R('e2p-t5-equilibrio', 5, 'Equilibrio', 'No caerse', [
  { t: 'title', kick: 'TEMA 5', text: 'Equilibrio', sub: 'y coordinación', d: 6, say: 'Tema cinco. Equilibrio y coordinación.' },
  { t: 'table', head: 'Trucos', rows: [['Brazos', 'abiertos'], ['Mirada', 'al frente', 'c2'], ['Despacio', 'sin prisa', 'c4']], d: 10 },
  { t: 'text', head: 'Coordinar', body: 'Botar la pelota andando.', d: 9, try: 1, tryq: '¿Cuánto aguantas a la pata coja?' },
  E(['Quieto', 'Andando', 'Coordinar']) ],
  { after: 2, q: 'Si me caigo…', o: ['lo intento otra vez', 'me voy', 'me enfado', 'lloro siempre'], a: 0, why: 'Así aprendo.' }),
R('e2p-t6-juegos', 6, 'Juegos', 'De siempre', [
  { t: 'title', kick: 'TEMA 6', text: 'Juegos', sub: 'populares', d: 6, say: 'Tema seis. Juegos populares.' },
  { t: 'table', head: 'Juegos', rows: [['Rayuela', 'tiza'], ['Comba', 'cuerda', 'c2'], ['Pañuelo', 'dos equipos', 'c4']], d: 10 },
  { t: 'text', head: 'Abuelos', body: 'Ellos nos enseñan los juegos.', d: 9, try: 1, tryq: '¿A qué jugaban tus abuelos?' },
  E(['Rayuela', 'Comba', 'Pañuelo']) ],
  { after: 2, q: 'Para la comba necesito…', o: ['una cuerda', 'una pelota', 'una tiza', 'un pañuelo'], a: 0, why: 'Para saltar.' }),
R('e2p-t7-equipo', 7, 'Equipo', 'Juego limpio', [
  { t: 'title', kick: 'TEMA 7', text: 'En equipo', sub: 'con normas', d: 6, say: 'Tema siete. Jugamos con normas y en equipo.' },
  { t: 'table', head: 'Juego limpio', rows: [['Normas', 'las cumplo'], ['Cooperar', 'nos ayudamos', 'c2'], ['Todos', 'juegan', 'c4']], d: 10 },
  { t: 'text', head: 'Perder', body: 'Felicito al otro equipo.', d: 9, try: 1, tryq: '¿Qué haces si alguien está solo?' },
  E(['Normas', 'Cooperar', 'Respeto']) ],
  { after: 2, q: 'Si pierdo…', o: ['felicito al ganador', 'me enfado', 'culpo a otros', 'me voy'], a: 0, why: 'Deportividad.' }),
R('e2p-t8-ritmo', 8, 'Ritmo', 'Bailar', [
  { t: 'title', kick: 'TEMA 8', text: 'Ritmo', sub: 'y baile', d: 6, say: 'Tema ocho. Ritmo y baile.' },
  { t: 'table', head: 'Moverse', rows: [['Lento', 'pasos largos'], ['Rápido', 'pasos cortos', 'c2'], ['Suave', 'de puntillas', 'c4']], d: 10 },
  { t: 'text', head: 'Bailar', body: 'Solo, en pareja o en corro.', d: 9, try: 1, tryq: 'Juega a las estatuas musicales.' },
  E(['Ritmo', 'Fuerte y suave', 'Corro']) ],
  { after: 2, q: 'Si para la música…', o: ['me quedo quieto', 'sigo bailando', 'salto', 'me voy'], a: 0, why: 'Estatua.' }),
R('e2p-t9-expresion', 9, 'Expresión', 'Sin palabras', [
  { t: 'title', kick: 'TEMA 9', text: 'Expreso', sub: 'con mi cuerpo', d: 6, say: 'Tema nueve. Expreso con mi cuerpo.' },
  { t: 'table', head: 'Emociones', rows: [['Alegría', 'saltar'], ['Tristeza', 'despacio', 'c2'], ['Miedo', 'encogerse', 'c4']], d: 10 },
  { t: 'text', head: 'Imitar', body: 'Elefante, conejo, cangrejo.', d: 9, try: 1, tryq: '¿Cómo imitas a un pájaro?' },
  E(['Emociones', 'Animales', 'Mímica']) ],
  { after: 2, q: 'La mímica es…', o: ['expresar sin hablar', 'cantar', 'correr', 'leer'], a: 0, why: 'Con gestos.' }),
R('e2p-t10-salud', 10, 'Salud', 'Me muevo sano', [
  { t: 'title', kick: 'TEMA 10', text: 'Me muevo', sub: 'sano', d: 6, say: 'Tema diez. Me muevo sano.' },
  { t: 'table', head: 'La clase', rows: [['Calentar', 'preparar'], ['Jugar', 'parte principal', 'c2'], ['Calma', 'respirar', 'c4']], d: 10 },
  { t: 'text', head: 'Hábitos', body: 'Agua, desayuno, ropa cómoda.', d: 9, try: 1, tryq: '¿Cuándo bebes agua?' },
  E(['Calentar', 'Agua', 'Higiene']) ],
  { after: 2, q: 'Lo primero de la clase es…', o: ['calentar', 'ducharse', 'irse', 'correr al máximo'], a: 0, why: 'Preparar el cuerpo.' }),
R('e2p-t11-naturaleza', 11, 'Naturaleza', 'Al aire libre', [
  { t: 'title', kick: 'TEMA 11', text: 'Naturaleza', sub: 'jugamos fuera', d: 6, say: 'Tema once. Jugamos en la naturaleza.' },
  { t: 'table', head: 'Lugares', rows: [['Parque', 'juegos'], ['Playa', 'arena', 'c2'], ['Monte', 'sendero', 'c4']], d: 10 },
  { t: 'text', head: 'Cuidar', body: 'La basura, a mi bolsa.', d: 9, try: 1, tryq: '¿Qué llevas si hace mucho sol?' },
  E(['Jugar fuera', 'Seguridad', 'Cuidar']) ],
  { after: 2, q: 'En el monte vamos…', o: ['por el sendero', 'por donde quiera', 'solos', 'corriendo'], a: 0, why: 'Seguros.' }),
R('e2p-t12-seguridad', 12, 'Seguridad', 'Pido ayuda', [
  { t: 'title', kick: 'TEMA 12', text: 'Juego seguro', sub: 'y pido ayuda', d: 6, say: 'Tema doce. Juego seguro y pido ayuda.' },
  { t: 'table', head: 'Seguro', rows: [['Sin empujar', 'nadie se hace daño'], ['Avisar', 'a un adulto', 'c2'], ['112', 'emergencias', 'c4']], d: 10 },
  { t: 'text', head: '112', body: 'Digo qué pasa y dónde estoy.', d: 9, try: 1, tryq: '¿Para qué sirve el 112?' },
  E(['Jugar seguro', 'Avisar', '112']) ],
  { after: 2, q: 'El teléfono de emergencias es…', o: ['112', '123', '999', '000'], a: 0, why: 'Gratis.' })
];
})();
