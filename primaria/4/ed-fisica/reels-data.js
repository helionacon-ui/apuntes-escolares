/* Reels de Educación Física (4.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('e4p-t1-salud', 1, 'Salud', '60 minutos al día', [
  { t: 'title', kick: 'TEMA 1', text: 'Moverse es salud', sub: 'cuánto y por qué', d: 6, say: 'Tema uno. Moverse es salud.' },
  { t: 'table', head: 'Cada día', rows: [['Actividad', '60 min'], ['Intensa y fuerza', '3 días/sem', 'c2'], ['Sentado', 'pausas activas', 'c4']], d: 10 },
  { t: 'text', head: 'Suma', body: 'Andar al cole también cuenta.', d: 9, try: 1, tryq: '¿Qué es el sedentarismo?' },
  E(['Beneficios', 'Recomendaciones', 'Semana activa']) ],
  { after: 2, q: 'Se recomiendan al día…', o: ['60 minutos', '5 minutos', '5 horas', 'nada'], a: 0, why: 'Moderada o intensa.' }),
R('e4p-t2-habilidades', 2, 'Habilidades', 'Correr, saltar, girar', [
  { t: 'title', kick: 'TEMA 2', text: 'Habilidades', sub: 'motrices básicas', d: 6, say: 'Tema dos. Habilidades motrices.' },
  { t: 'table', head: 'Habilidades', rows: [['Desplazar', 'correr'], ['Saltar', 'comba', 'c2'], ['Girar', 'voltereta', 'c4'], ['Lanzar', 'pasar', 'c5']], d: 10 },
  { t: 'text', head: 'Caída', body: 'Rodillas flexionadas al caer.', d: 9, try: 1, tryq: '¿Qué es la lateralidad?' },
  E(['Cinco habilidades', 'Equilibrio', 'Coordinación']) ],
  { after: 2, q: 'Atrapar un balón es…', o: ['recepción', 'lanzamiento', 'giro', 'salto'], a: 0, why: 'Controlas lo que llega.' }),
R('e4p-t3-capacidades', 3, 'Capacidades', 'Tómate el pulso', [
  { t: 'title', kick: 'TEMA 3', text: 'Capacidades', sub: 'y pulsaciones', d: 6, say: 'Tema tres. Capacidades físicas y pulsaciones.' },
  { t: 'table', head: 'Capacidades', rows: [['Resistencia', 'aguantar'], ['Fuerza', 'empujar', 'c2'], ['Velocidad', 'rápido', 'c4'], ['Flexibilidad', 'amplitud', 'c5']], d: 10 },
  { t: 'text', head: 'Pulso', body: 'Latidos en 15 s × 4.', d: 9, try: 1, tryq: '20 latidos en 15 s: ¿cuántas por minuto?' },
  E(['Cuatro capacidades', 'Pulso', 'Prueba del habla']) ],
  { after: 2, q: '20 latidos en 15 s son…', o: ['80 por minuto', '20 por minuto', '35 por minuto', '60 por minuto'], a: 0, why: '20 × 4.' }),
R('e4p-t4-calentamiento', 4, 'Calentar', 'Antes y después', [
  { t: 'title', kick: 'TEMA 4', text: 'Calentar', sub: 'y volver a la calma', d: 6, say: 'Tema cuatro. Calentamiento, vuelta a la calma e higiene.' },
  { t: 'table', head: 'Sesión', rows: [['1', 'calentamiento'], ['2', 'parte principal', 'c2'], ['3', 'vuelta a la calma', 'c4']], d: 10 },
  { t: 'text', head: 'Higiene', body: 'Agua, gorra y camiseta limpia.', d: 9, try: 1, tryq: '¿Por dónde empieza la movilidad?' },
  E(['Calentar 10 min', 'Estirar suave', 'Aseo']) ],
  { after: 2, q: 'El calentamiento va…', o: ['de menos a más', 'de más a menos', 'siempre al máximo', 'sin moverse'], a: 0, why: 'Progresivo.' }),
R('e4p-t5-alimentacion', 5, 'Alimentación', 'Comer, beber, dormir', [
  { t: 'title', kick: 'TEMA 5', text: 'Energía', sub: 'alimentación, agua y sueño', d: 6, say: 'Tema cinco. Alimentación, hidratación y descanso.' },
  { t: 'table', head: 'Claves', rows: [['Comer', 'mediterránea'], ['Beber', 'agua', 'c2'], ['Dormir', '9-12 h', 'c4']], d: 10 },
  { t: 'text', head: 'No', body: 'Bebidas energéticas: no son para niños.', d: 9, try: 1, tryq: '¿Cuándo se bebe agua?' },
  E(['Dieta mediterránea', 'Hidratación', 'Descanso']) ],
  { after: 2, q: 'La mejor bebida para EF es…', o: ['agua', 'refresco', 'energética', 'ninguna'], a: 0, why: 'Sencilla y suficiente.' }),
R('e4p-t6-juegos', 6, 'Juegos', 'Juegos de siempre', [
  { t: 'title', kick: 'TEMA 6', text: 'Juegos', sub: 'populares y tradicionales', d: 6, say: 'Tema seis. Juegos populares y tradicionales.' },
  { t: 'table', head: 'Juegos', rows: [['Pañuelo', 'reacción'], ['Comba', 'ritmo', 'c2'], ['Rayuela', 'equilibrio', 'c4'], ['Peonza', 'coordinación', 'c5']], d: 10 },
  { t: 'text', head: 'Reglas', body: 'Se pactan entre todos.', d: 9, try: 1, tryq: '¿El balón prisionero es de cooperación?' },
  E(['Tradición', 'Tipos de juego', 'Reglas']) ],
  { after: 2, q: 'Un juego tradicional…', o: ['pasa de generación en generación', 'es nuevo', 'no tiene reglas', 'es solo digital'], a: 0, why: 'De abuelos a nietos.' }),
R('e4p-t7-equipo', 7, 'Equipo', 'Atacar y defender', [
  { t: 'title', kick: 'TEMA 7', text: 'Deportes de equipo', sub: 'táctica básica', d: 6, say: 'Tema siete. Deportes de equipo: atacar y defender.' },
  { t: 'table', head: 'Ideas', rows: [['Atacar', 'avanzar'], ['Desmarcarse', 'espacio libre', 'c2'], ['Defender', 'recuperar', 'c4'], ['Ayudar', 'cubrir', 'c5']], d: 10 },
  { t: 'text', head: 'Regla', body: 'Pase y me muevo.', d: 9, try: 1, tryq: '¿Dónde mandas el volante si el rival está en la red?' },
  E(['Ataque', 'Defensa', 'Adversario']) ],
  { after: 2, q: 'Desmarcarse es…', o: ['ir a un espacio libre', 'quedarse quieto', 'chutar', 'protestar'], a: 0, why: 'Para recibir.' }),
R('e4p-t8-atletismo', 8, 'Atletismo', 'Correr, saltar, lanzar', [
  { t: 'title', kick: 'TEMA 8', text: 'Atletismo', sub: 'correr, saltar y lanzar', d: 6, say: 'Tema ocho. Atletismo.' },
  { t: 'table', head: 'Pruebas', rows: [['Carreras', 'velocidad y relevos'], ['Saltos', 'longitud y altura', 'c2'], ['Lanzamientos', 'material blando', 'c4']], d: 10 },
  { t: 'text', head: 'Tu marca', body: 'Compite contigo: mejora poco a poco.', d: 9, try: 1, tryq: '¿Qué se pasan en un relevo?' },
  E(['Testigo', 'Foso de arena', 'Lanzar con el campo libre']) ],
  { after: 2, q: 'En un relevo se pasa…', o: ['el testigo', 'un balón', 'una cuerda', 'un aro'], a: 0, why: 'Un tubo corto.' }),
R('e4p-t9-expresion', 9, 'Expresión', 'Baila en ochos', [
  { t: 'title', kick: 'TEMA 9', text: 'Expresión y danza', sub: 'el cuerpo comunica', d: 6, say: 'Tema nueve. Expresión corporal y danza.' },
  { t: 'table', head: 'Herramientas', rows: [['Espacio', 'cerca, lejos'], ['Tiempo', 'rápido, lento', 'c2'], ['Energía', 'fuerte, suave', 'c4']], d: 10 },
  { t: 'text', head: 'Ochos', body: '5, 6, 7, 8… ¡y empieza!', d: 9, try: 1, tryq: 'Representa «tengo frío» sin hablar.' },
  E(['Gesto y postura', 'Contar en ochos', 'Danzas']) ],
  { after: 2, q: 'Las coreografías se cuentan en…', o: ['ochos', 'cincos', 'diez', 'minutos'], a: 0, why: '8 pulsos.' }),
R('e4p-t10-naturaleza', 10, 'Naturaleza', 'De excursión', [
  { t: 'title', kick: 'TEMA 10', text: 'Naturaleza', sub: 'senderismo y orientación', d: 6, say: 'Tema diez. Actividades en la naturaleza.' },
  { t: 'table', head: 'Mochila', rows: [['Agua', 'siempre'], ['Gorra y crema', 'contra el sol', 'c2'], ['Bolsa', 'para la basura', 'c4']], d: 10 },
  { t: 'text', head: 'Brújula', body: 'La aguja roja señala el norte.', d: 9, try: 1, tryq: '¿Por dónde sale el Sol?' },
  E(['Por el sendero', 'En grupo', 'Sin dejar rastro']) ],
  { after: 2, q: 'La basura de la excursión…', o: ['vuelve contigo', 'se entierra', 'se deja bajo una piedra', 'se quema'], a: 0, why: 'No dejamos nada.' }),
R('e4p-t11-seguridad', 11, 'Seguridad', 'Proteger, avisar, socorrer', [
  { t: 'title', kick: 'TEMA 11', text: 'Seguridad', sub: 'y primeros auxilios', d: 6, say: 'Tema once. Seguridad y primeros auxilios.' },
  { t: 'table', head: 'PAS', rows: [['P', 'proteger'], ['A', 'avisar: 112', 'c2'], ['S', 'socorrer', 'c4']], d: 10 },
  { t: 'text', head: 'Nariz', body: 'Cabeza hacia delante y apretar.', d: 9, try: 1, tryq: '¿Qué dices al llamar al 112?' },
  E(['Prevenir', 'PAS', 'Pequeñas lesiones']) ],
  { after: 2, q: 'Emergencias:', o: ['112', '123', '000', '911'], a: 0, why: 'En toda Europa.' }),
R('e4p-t12-juegolimpio', 12, 'Juego limpio', 'Saber ganar y perder', [
  { t: 'title', kick: 'TEMA 12', text: 'Juego limpio', sub: 'emociones e igualdad', d: 6, say: 'Tema doce. Juego limpio, emociones e igualdad.' },
  { t: 'table', head: 'Actitudes', rows: [['Respetar', 'reglas'], ['Saludar', 'siempre', 'c2'], ['Incluir', 'a todos', 'c4']], d: 10 },
  { t: 'text', head: 'Emociones', body: 'Para, respira, piensa.', d: 9, try: 1, tryq: '¿Qué haces si un rival se lesiona?' },
  E(['Juego limpio', 'Emociones', 'Igualdad']) ],
  { after: 2, q: 'Saber perder es…', o: ['felicitar al rival', 'insultar', 'irse', 'culpar a otros'], a: 0, why: 'Y pensar en mejorar.' })
];
})();
