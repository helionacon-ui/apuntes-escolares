/* Reels de Educación Física (1.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('ef1e-t1-salud', 1, 'Salud', 'Sesenta minutos', [
  { t: 'title', kick: 'TEMA 1', text: 'Actividad física y salud', sub: 'Cuánto y cómo', d: 6, say: 'Tema uno. Cuánta actividad física necesitas.' },
  { t: 'formula', label: 'OMS, 5-17 años', f: '60 min/día de media', note: 'Moderada a vigorosa; fuerza 3 días.', d: 10 },
  { t: 'text', head: 'Prueba del habla', body: 'Moderada: hablas pero no cantas. Vigorosa: apenas unas palabras.', d: 9, try: 1, tryq: '¿Compensa una hora de deporte diez horas sentado?' },
  E(['Cuenta minutos', 'Rompe el tiempo sentado', 'Algo es mejor que nada']) ],
  { after: 2, q: 'Una hora de deporte y diez sentado es…', o: ['ideal', 'activo pero sedentario', 'inactivo', 'imposible'], a: 1, why: 'Son dos dimensiones distintas.' }),
R('ef1e-t2-entrenamiento', 2, 'Entrenamiento', 'Mejoras descansando', [
  { t: 'title', kick: 'TEMA 2', text: 'Principios del entrenamiento', sub: 'Y supercompensación', d: 6, say: 'Tema dos. Cómo mejora el cuerpo con el entrenamiento.' },
  { t: 'table', head: 'Principios', rows: [['Sobrecarga', 'superar un umbral'], ['Progresión', 'poco a poco'], ['Especificidad', 'mejoras lo que entrenas'], ['Recuperación', 'el descanso cuenta', 'c4']], d: 11 },
  { t: 'text', head: 'Supercompensación', body: 'Esfuerzo → fatiga → recuperación → nivel algo mayor.', d: 9, try: 1, tryq: '¿Cuándo mejora el cuerpo: durante el esfuerzo o después?' },
  E(['Primero volumen, luego intensidad', 'Planifica el descanso', 'Sin continuidad se pierde']) ],
  { after: 2, q: 'El cuerpo mejora sobre todo…', o: ['durante el esfuerzo', 'durante la recuperación', 'nunca', 'solo con suplementos'], a: 1, why: 'Supercompensación.' }),
R('ef1e-t3-resistencia', 3, 'Resistencia', 'Escucha tu corazón', [
  { t: 'title', kick: 'TEMA 3', text: 'Resistencia', sub: 'Frecuencia cardiaca y zonas', d: 6, say: 'Tema tres. Controlar la intensidad con el pulso.' },
  { t: 'formula', label: 'Karvonen', f: 'FC = reposo + % · (máx − reposo)', note: 'FC máx ≈ 220 − edad.', d: 10, try: 1, tryq: '¿Con qué dedo no se toma el pulso?' },
  { t: 'text', head: 'Zonas', body: 'Para la salud, casi todo el tiempo entre el 60 y el 80 % de la reserva.', d: 9 },
  E(['Pulso: 15 s × 4', 'Continuo y fartlek', 'Son estimaciones']) ],
  { after: 2, q: 'El pulso no se toma con…', o: ['el índice', 'el pulgar', 'el dedo corazón', 'un pulsómetro'], a: 1, why: 'Tiene latido propio.' }),
R('ef1e-t4-fuerza', 4, 'Fuerza', 'Técnica antes que carga', [
  { t: 'title', kick: 'TEMA 4', text: 'Fuerza', sub: 'Con tu propio peso', d: 6, say: 'Tema cuatro. Entrenar la fuerza con seguridad.' },
  { t: 'table', head: 'Contracciones', rows: [['Concéntrica', 'acorta'], ['Excéntrica', 'alarga frenando'], ['Isométrica', 'sin movimiento', 'c4']], d: 10, try: 1, tryq: '¿Qué contracción es una plancha?' },
  { t: 'text', head: 'Técnica', body: 'Espalda neutra, rodillas alineadas, respiración, movimiento controlado.', d: 9 },
  E(['Segura en la adolescencia', 'Circuitos equilibrados', 'Si duele, para']) ],
  { after: 2, q: 'La plancha es una contracción…', o: ['concéntrica', 'isométrica', 'excéntrica', 'explosiva'], a: 1, why: 'Sin movimiento.' }),
R('ef1e-t5-flexibilidad', 5, 'Calentamiento', 'De menos a más', [
  { t: 'title', kick: 'TEMA 5', text: 'Calentar y estirar', sub: 'Flexibilidad y vuelta a la calma', d: 6, say: 'Tema cinco. Calentamiento, flexibilidad y vuelta a la calma.' },
  { t: 'table', head: 'Calentamiento', rows: [['1', 'trote suave'], ['2', 'movilidad'], ['3', 'dinámicos'], ['4', 'específico', 'c4']], d: 10 },
  { t: 'text', head: 'Estirar', body: 'Dinámicos al calentar; estáticos de 20-30 s al final. Tensión sí, dolor no.', d: 9, try: 1, tryq: '¿Estático o dinámico antes de saltar?' },
  E(['10-15 minutos', 'Sin rebotes', 'Nunca parar en seco']) ],
  { after: 2, q: 'Antes de un salto, mejor estiramientos…', o: ['estáticos largos', 'dinámicos', 'con rebotes', 'ninguno'], a: 1, why: 'No restan potencia.' }),
R('ef1e-t6-programa', 6, 'Programa', 'Tu plan FITT', [
  { t: 'title', kick: 'TEMA 6', text: 'Planificar', sub: 'FITT y esfuerzo percibido', d: 6, say: 'Tema seis. Diseñar tu propio programa.' },
  { t: 'table', head: 'FITT', rows: [['F', 'frecuencia'], ['I', 'intensidad'], ['T', 'tiempo'], ['T', 'tipo', 'c4']], d: 10 },
  { t: 'formula', label: 'Carga', f: 'RPE × minutos', note: '6 × 40 = 240 unidades.', d: 9, try: 1, tryq: '¿Carga de 50 min con RPE 6?' },
  E(['Objetivos SMART', 'Registra cada sesión', 'Revisa cada 2-4 semanas']) ],
  { after: 3, q: '50 min con RPE 6 son…', o: ['56', '300', '8', '600'], a: 1, why: '50 × 6.' }),
R('ef1e-t7-nutricion', 7, 'Nutrición', 'Comer, beber, dormir', [
  { t: 'title', kick: 'TEMA 7', text: 'Alimentación y descanso', sub: 'Para rendir y estar bien', d: 6, say: 'Tema siete. Alimentación, hidratación y sueño.' },
  { t: 'text', head: 'Plato', body: 'Mitad verduras y frutas, un cuarto cereales integrales, un cuarto proteínas, y agua.', d: 9 },
  { t: 'table', head: 'Bebidas', rows: [['Agua', 'casi siempre'], ['Isotónicas', 'esfuerzos largos'], ['Energéticas', 'no en adolescentes', 'c4']], d: 10, try: 1, tryq: '¿Sudar adelgaza?' },
  E(['Dieta mediterránea', '8-10 h de sueño', 'Desconfía de los milagros']) ],
  { after: 2, q: '«Sudar adelgaza» es…', o: ['verdad', 'un mito', 'consejo de la OMS', 'una ley'], a: 1, why: 'Se pierde agua.' }),
R('ef1e-t8-auxilios', 8, 'Primeros auxilios', 'Puedes salvar una vida', [
  { t: 'title', kick: 'TEMA 8', text: 'Primeros auxilios', sub: 'PAS y RCP', d: 6, say: 'Tema ocho. Qué hacer en una emergencia.' },
  { t: 'table', head: 'PAS', rows: [['P', 'proteger'], ['A', 'avisar al 112'], ['S', 'socorrer', 'c4']], d: 9 },
  { t: 'text', head: 'Si no responde y no respira', body: '112, DEA y compresiones: centro del pecho, 5-6 cm, 100-120 por minuto.', d: 11, try: 1, tryq: '¿A qué ritmo se comprime?' },
  E(['Las boqueadas no son respirar', 'El DEA te guía', 'Haz un curso de RCP']) ],
  { after: 2, q: 'Las compresiones se hacen a…', o: ['60/min', '100-120/min', '200/min', '30/min'], a: 1, why: 'Fuerte y rápido.' }),
R('ef1e-t9-tactica', 9, 'Táctica', 'Piensa sin balón', [
  { t: 'title', kick: 'TEMA 9', text: 'Táctica', sub: 'Ataque y defensa', d: 6, say: 'Tema nueve. Tomar buenas decisiones en el juego.' },
  { t: 'table', head: 'Principios', rows: [['Ataque', 'conservar, avanzar, marcar'], ['Defensa', 'recuperar, frenar, proteger', 'c4']], d: 10 },
  { t: 'text', head: 'Sin balón', body: 'Desmarque, apoyo, amplitud; tras perder, repliegue.', d: 9, try: 1, tryq: '¿Qué haces si estás tapado por un rival?' },
  E(['Lógica interna', 'Percibir, decidir, ejecutar', 'No todos al balón']) ],
  { after: 2, q: 'Si estás tapado por un rival…', o: ['te quedas quieto', 'te desmarcas', 'pides el balón sin moverte', 'te vas'], a: 1, why: 'Ofrece una línea de pase.' }),
R('ef1e-t10-expresion', 10, 'Expresión', 'Cuenta hasta ocho', [
  { t: 'title', kick: 'TEMA 10', text: 'Expresión y ritmo', sub: 'Cuerpo, espacio, tiempo', d: 6, say: 'Tema diez. Expresión corporal y danza.' },
  { t: 'formula', label: 'Tempo', f: '120 bpm = 2 pulsos/s', note: 'Un ocho dura 4 s.', d: 9, try: 1, tryq: '¿Cuánto dura un ocho a 60 bpm?' },
  { t: 'table', head: 'Recursos', rows: [['Unísono', 'todos a la vez'], ['Canon', 'en cadena'], ['Espejo', 'imitación', 'c4']], d: 10 },
  E(['5, 6, 7, 8…', 'Varía niveles', 'Acrosport con ayudantes']) ],
  { after: 2, q: 'A 60 bpm, un ocho dura…', o: ['4 s', '8 s', '1 s', '60 s'], a: 1, why: 'Un pulso por segundo.' }),
R('ef1e-t11-naturaleza', 11, 'Naturaleza', 'Mapa, brújula y agua', [
  { t: 'title', kick: 'TEMA 11', text: 'Medio natural', sub: 'Orientación y seguridad', d: 6, say: 'Tema once. Actividades en la naturaleza.' },
  { t: 'formula', label: 'Escala 1:25 000', f: '1 cm = 250 m', note: '1:50 000 → 1 cm = 500 m.', d: 9, try: 1, tryq: '¿Cuánto son 4 cm en 1:25 000?' },
  { t: 'text', head: 'En Murcia', body: 'Sierra Espuña, Calblanque, El Valle y Carrascoy, Vía Verde del Noroeste. En verano, sal temprano.', d: 10 },
  E(['Orienta el mapa', 'Avisa de tu ruta', 'No dejes rastro']) ],
  { after: 2, q: '4 cm en 1:25 000 son…', o: ['100 m', '1 km', '4 km', '250 m'], a: 1, why: '4 × 250 m.' }),
R('ef1e-t12-sociedad', 12, 'Sociedad', 'Saber ganar y perder', [
  { t: 'title', kick: 'TEMA 12', text: 'Deporte y sociedad', sub: 'Emociones y valores', d: 6, say: 'Tema doce. Emociones, juego limpio y deporte en la sociedad.' },
  { t: 'text', head: 'Emociones', body: 'Respira 4-6, nombra la emoción, céntrate en lo que depende de ti.', d: 9, try: 1, tryq: '¿Qué haces si un rival se lesiona mientras atacáis?' },
  { t: 'table', head: 'Valores', rows: [['Juego limpio', 'respeto'], ['Igualdad', 'mismas oportunidades'], ['Inclusión', 'adaptar para todos', 'c4']], d: 10 },
  E(['El insulto no es ambiente', 'Dopaje = trampa y riesgo', 'Ocio activo cerca de ti']) ],
  { after: 2, q: 'Si un rival se lesiona mientras atacáis…', o: ['seguir y marcar', 'echar el balón fuera', 'reírse', 'protestar'], a: 1, why: 'Deportividad.' })
];
})();
