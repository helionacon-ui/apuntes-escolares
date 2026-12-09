/* Reels de Valores Cívicos y Éticos (5.º de Primaria). Un reel por tema, de un minuto más o menos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('v5p-t1-emociones', 1, 'Emociones', 'Para, respira, nombra', [
  { t: 'title', kick: 'TEMA 1', text: 'Quién soy', sub: 'y cómo me siento', d: 6, say: 'Tema uno. Quién soy y cómo me siento.' },
  { t: 'table', head: 'Emociones', rows: [['Alegría', 'algo bueno'], ['Miedo', 'peligro', 'c2'], ['Enfado', 'injusticia', 'c4'], ['Tristeza', 'pérdida', 'c5']], d: 10 },
  { t: 'text', head: 'Empatía', body: 'Ponerse en el lugar del otro.', d: 9, try: 1, tryq: '¿Para qué sirve el miedo?' },
  E(['Identidad', 'Emociones', 'Empatía']) ],
  { after: 2, q: 'Ante un enfado fuerte, primero…', o: ['paro y respiro', 'grito', 'pego', 'rompo algo'], a: 0, why: 'Luego decido.' }),
R('v5p-t2-valores', 2, 'Valores', 'Pensar antes de actuar', [
  { t: 'title', kick: 'TEMA 2', text: 'Valores', sub: 'y decisiones', d: 6, say: 'Tema dos. Valores y decisiones.' },
  { t: 'table', head: 'Pasos', rows: [['1', 'qué pasa'], ['2', 'opciones', 'c2'], ['3', 'consecuencias', 'c4'], ['4', 'decido', 'c5']], d: 10 },
  { t: 'text', head: 'Regla de oro', body: 'Trata a los demás como quieres que te traten.', d: 9, try: 1, tryq: '¿Qué valores chocan si tu amigo copia?' },
  E(['Valores', 'Dilemas', 'Reparar']) ],
  { after: 2, q: 'Un dilema es…', o: ['un choque de valores', 'un juego', 'una ley', 'una emoción'], a: 0, why: 'Hay que pensar.' }),
R('v5p-t3-normas', 3, 'Normas', 'Derechos y deberes', [
  { t: 'title', kick: 'TEMA 3', text: 'Normas', sub: 'derechos y deberes', d: 6, say: 'Tema tres. Normas, derechos y deberes.' },
  { t: 'table', head: 'Normas', rows: [['Casa', 'tareas'], ['Cole', 'convivencia', 'c2'], ['Leyes', 'para todos', 'c4'], ['Juego', 'reglas', 'c5']], d: 10 },
  { t: 'text', head: 'Pareja', body: 'Cada derecho va con un deber.', d: 9, try: 1, tryq: '¿Cuándo es justa una norma?' },
  E(['Para convivir', 'Derecho y deber', 'Participar']) ],
  { after: 2, q: 'Las leyes las aprueban…', o: ['los parlamentos', 'los niños', 'una persona', 'la tele'], a: 0, why: 'Representan a todos.' }),
R('v5p-t4-digital', 4, 'Digital', 'Pantallas con cabeza', [
  { t: 'title', kick: 'TEMA 4', text: 'Vida digital', sub: 'segura y respetuosa', d: 6, say: 'Tema cuatro. Pantallas con cabeza.' },
  { t: 'table', head: 'Reglas', rows: [['Datos', 'privados'], ['Contraseña', 'secreta', 'c2'], ['Respeto', 'siempre', 'c4'], ['Ayuda', 'cuéntalo', 'c5']], d: 10 },
  { t: 'text', head: 'Bulos', body: 'Si dudas, no lo reenvíes.', d: 9, try: 1, tryq: '¿Qué es el ciberacoso?' },
  E(['Privacidad', 'Ciberacoso', 'Bulos']) ],
  { after: 2, q: 'Una buena contraseña es…', o: ['larga y secreta', 'tu nombre', '123456', 'la de tu amigo'], a: 0, why: 'Difícil de adivinar.' }),
R('v5p-t5-derechos', 5, 'Derechos', 'Derechos de la infancia', [
  { t: 'title', kick: 'TEMA 5', text: 'Derechos', sub: 'humanos y de la infancia', d: 6, say: 'Tema cinco. Derechos humanos y de la infancia.' },
  { t: 'table', head: 'Fechas', rows: [['1948', 'Declaración Universal'], ['1989', 'Derechos del Niño', 'c2']], d: 10 },
  { t: 'text', head: 'Infancia', body: 'Educación, juego, salud, protección y opinión.', d: 9, try: 1, tryq: '¿Trabajar en un taller es un derecho de los niños?' },
  E(['Dignidad', 'Infancia', 'Defenderlos']) ],
  { after: 2, q: 'Los derechos humanos son…', o: ['de todas las personas', 'de algunos', 'solo de adultos', 'solo de ricos'], a: 0, why: 'Universales.' }),
R('v5p-t6-democracia', 6, 'Democracia', 'Votar y participar', [
  { t: 'title', kick: 'TEMA 6', text: 'Democracia', sub: 'y participación', d: 6, say: 'Tema seis. Democracia y participación.' },
  { t: 'table', head: 'Poderes', rows: [['Legislativo', 'leyes'], ['Ejecutivo', 'gobierna', 'c2'], ['Judicial', 'juzga', 'c4']], d: 10 },
  { t: 'text', head: 'Constitución', body: '1978: la norma más importante.', d: 9, try: 1, tryq: '¿Cómo participas en tu clase?' },
  E(['Voto', 'Poderes', 'Asambleas']) ],
  { after: 2, q: 'En democracia el poder viene de…', o: ['la ciudadanía', 'una persona', 'los fuertes', 'la tele'], a: 0, why: 'Que vota.' }),
R('v5p-t7-igualdad', 7, 'Igualdad', 'Sin etiquetas', [
  { t: 'title', kick: 'TEMA 7', text: 'Igualdad', sub: 'entre niñas y niños', d: 6, say: 'Tema siete. Igualdad entre niñas y niños.' },
  { t: 'table', head: 'Igualdad', rows: [['Juegos', 'para todos'], ['Tareas', 'repartidas', 'c2'], ['Profesiones', 'sin sexo', 'c4']], d: 10 },
  { t: 'text', head: 'Estereotipo', body: '«Los niños no lloran» es falso.', d: 9, try: 1, tryq: '¿Qué es la corresponsabilidad?' },
  E(['Mismos derechos', 'Estereotipos', 'Respeto']) ],
  { after: 2, q: '«El fútbol es de chicos» es…', o: ['un estereotipo', 'una ley', 'verdad', 'un derecho'], a: 0, why: 'Todos pueden jugar.' }),
R('v5p-t8-diversidad', 8, 'Diversidad', 'Todos sumamos', [
  { t: 'title', kick: 'TEMA 8', text: 'Diversidad', sub: 'e inclusión', d: 6, say: 'Tema ocho. Diversidad e inclusión.' },
  { t: 'table', head: 'Escalones', rows: [['Estereotipo', 'idea fija'], ['Prejuicio', 'juzgar sin conocer', 'c2'], ['Discriminación', 'excluir', 'c4']], d: 10 },
  { t: 'text', head: 'Incluir', body: 'Que todos puedan participar.', d: 9, try: 1, tryq: '¿Cómo adaptas un juego para que juegue todo el mundo?' },
  E(['Somos diversos', 'Prejuicios', 'Inclusión']) ],
  { after: 2, q: 'Juzgar sin conocer es…', o: ['un prejuicio', 'inclusión', 'empatía', 'una norma'], a: 0, why: 'Juzgar antes.' }),
R('v5p-t9-convivencia', 9, 'Convivencia', 'Resolver sin violencia', [
  { t: 'title', kick: 'TEMA 9', text: 'Convivir', sub: 'y resolver conflictos', d: 6, say: 'Tema nueve. Convivir y resolver conflictos.' },
  { t: 'table', head: 'Pasos', rows: [['1', 'calmarse'], ['2', 'escuchar', 'c2'], ['3', 'necesidades', 'c4'], ['4', 'acuerdo', 'c5']], d: 10 },
  { t: 'text', head: 'Acoso', body: 'Contarlo no es chivarse: es proteger.', d: 9, try: 1, tryq: '¿Qué hace un mediador?' },
  E(['Conflictos', 'Mediación', 'Acoso']) ],
  { after: 2, q: 'Si ves acoso…', o: ['aviso a un adulto', 'me río', 'lo grabo', 'miro a otro lado'], a: 0, why: 'Ayudas a pararlo.' }),
R('v5p-t10-solidaridad', 10, 'Solidaridad', 'Igualdad y equidad', [
  { t: 'title', kick: 'TEMA 10', text: 'Justicia', sub: 'y solidaridad', d: 6, say: 'Tema diez. Justicia y solidaridad.' },
  { t: 'table', head: 'Justicia', rows: [['Igualdad', 'lo mismo'], ['Equidad', 'lo que necesita', 'c2'], ['Solidaridad', 'ayudar', 'c4']], d: 10 },
  { t: 'text', head: 'Bien común', body: 'Lo público lo pagamos entre todos.', d: 9, try: 1, tryq: '¿Qué acción solidaria puede hacer tu clase?' },
  E(['Equidad', 'Solidaridad', 'Bien común']) ],
  { after: 2, q: 'Dar a cada uno lo que necesita es…', o: ['equidad', 'egoísmo', 'desorden', 'discriminación'], a: 0, why: 'Mismas oportunidades.' }),
R('v5p-t11-planeta', 11, 'Planeta', 'Cuidar la casa común', [
  { t: 'title', kick: 'TEMA 11', text: 'El planeta', sub: 'emergencia climática', d: 6, say: 'Tema once. Cuidar el planeta.' },
  { t: 'table', head: 'Gestos', rows: [['Moverse', 'a pie'], ['Energía', 'apagar', 'c2'], ['Agua', 'ducha corta', 'c4'], ['Residuos', '3 R', 'c5']], d: 10 },
  { t: 'text', head: 'Cerca', body: 'El Mar Menor necesita cuidados.', d: 9, try: 1, tryq: '¿Qué causa el cambio climático?' },
  E(['Cambio climático', 'Generaciones futuras', 'Hábitos']) ],
  { after: 2, q: 'Las tres R son…', o: ['reducir, reutilizar, reciclar', 'romper, robar, reír', 'rápido, recto, rojo', 'regar, recoger, regalar'], a: 0, why: 'En ese orden.' }),
R('v5p-t12-consumo', 12, 'Consumo', 'Comprar con cabeza', [
  { t: 'title', kick: 'TEMA 12', text: 'Consumo', sub: 'y respeto a los animales', d: 6, say: 'Tema doce. Consumo responsable y animales.' },
  { t: 'table', head: 'Preguntas', rows: [['¿Lo necesito?', 'o lo deseo'], ['¿Dura?', 'calidad', 'c2'], ['¿Cercano?', 'temporada', 'c4']], d: 10 },
  { t: 'text', head: 'Animales', body: 'Sienten: abandonarlos es maltrato.', d: 9, try: 1, tryq: '¿Qué quiere un anuncio?' },
  E(['Necesidad o deseo', 'Publicidad', 'Animales']) ],
  { after: 2, q: 'Abandonar una mascota es…', o: ['maltrato', 'normal', 'un juego', 'bueno'], a: 0, why: 'Castigado por la ley.' })
];
})();
