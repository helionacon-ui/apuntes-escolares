/* Reels de Tecnología y Digitalización (1.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('te1-t1-proyecto', 1, 'Proyecto', 'Pensar antes de cortar', [
  { t: 'title', kick: 'TEMA 1', text: 'El proyecto', sub: 'Resolver problemas con método', d: 6, say: 'Tema uno. Cómo se resuelve un problema tecnológico.' },
  { t: 'table', head: 'Fases', rows: [['1', 'problema'], ['2', 'investigar'], ['3', 'diseñar'], ['4', 'fabricar'], ['5', 'evaluar', 'c4']], d: 11 },
  { t: 'text', head: 'Gantt', body: 'Tareas en filas, tiempo en columnas. Las tareas sin holgura forman el camino crítico.', d: 10, try: 1, tryq: '¿Qué pasa si se retrasa una tarea del camino crítico?' },
  E(['Primero el diseño', 'Marca el camino crítico', 'Documenta y cita']) ],
  { after: 2, q: 'Si se retrasa una tarea crítica…', o: ['no pasa nada', 'se retrasa todo el proyecto', 'se adelanta', 'se borra'], a: 1, why: 'No tiene holgura.' }),
R('te1-t2-graficos', 2, 'Dibujo', 'Un idioma con reglas', [
  { t: 'title', kick: 'TEMA 2', text: 'Expresión gráfica', sub: 'Vistas, escalas y CAD', d: 6, say: 'Tema dos. Vistas, escalas y diseño por ordenador.' },
  { t: 'table', head: 'Vistas', rows: [['Alzado', 'de frente'], ['Planta', 'desde arriba'], ['Perfil', 'de lado', 'c4']], d: 10 },
  { t: 'formula', label: 'Escala', f: 'dibujo : realidad', note: '1:20 reduce · 5:1 amplía', d: 9, try: 1, tryq: '¿Cuánto mide en un plano 1:10 una mesa de 1200 mm?' },
  E(['Cota = medida real', 'Planta debajo del alzado', 'CAD: sumar y restar formas']) ],
  { after: 2, q: '1200 mm a escala 1:10 son…', o: ['12 mm', '120 mm', '1200 mm', '12 000 mm'], a: 1, why: '1200 / 10.' }),
R('te1-t3-fabricacion', 3, 'Fabricación', 'Del archivo a la pieza', [
  { t: 'title', kick: 'TEMA 3', text: 'Materiales', sub: 'Y fabricación digital', d: 6, say: 'Tema tres. Materiales y fabricación digital.' },
  { t: 'table', head: 'Propiedades', rows: [['Dureza', 'resistir el rayado'], ['Tenacidad', 'resistir golpes'], ['Elasticidad', 'recuperar la forma', 'c4']], d: 10 },
  { t: 'text', head: 'Impresión 3D', body: 'Modelo 3D, archivo STL, laminador, G-code, impresora. Capa a capa.', d: 10, try: 1, tryq: '¿La impresión 3D es aditiva o sustractiva?' },
  E(['Material según función', 'Relleno 20 % suele bastar', 'Gafas siempre']) ],
  { after: 2, q: 'La impresión 3D es fabricación…', o: ['sustractiva', 'aditiva', 'por moldeo', 'manual'], a: 1, why: 'Añade capas.' }),
R('te1-t4-mecanismos', 4, 'Mecanismos', 'Más fuerza, más velocidad', [
  { t: 'title', kick: 'TEMA 4', text: 'Mecanismos', sub: 'Palancas, poleas, engranajes', d: 6, say: 'Tema cuatro. Máquinas y mecanismos.' },
  { t: 'formula', label: 'Palanca', f: 'F · BF = R · BR', note: 'Brazo largo, menos fuerza.', d: 9 },
  { t: 'formula', label: 'Engranajes', f: 'n₁ · z₁ = n₂ · z₂', note: 'Pequeña mueve a grande: reductor.', d: 10, try: 1, tryq: 'z₁ = 15, z₂ = 45, n₁ = 900 rpm: ¿n₂?' },
  E(['Velocidad × tamaño = constante', 'Engranajes: sentido contrario', 'Transmitir o transformar']) ],
  { after: 2, q: 'z₁ = 15, z₂ = 45, n₁ = 900 rpm → n₂ =', o: ['2700 rpm', '300 rpm', '900 rpm', '45 rpm'], a: 1, why: '900 · 15 / 45.' }),
R('te1-t5-electricidad', 5, 'Electricidad', 'La ley de Ohm', [
  { t: 'title', kick: 'TEMA 5', text: 'Electricidad', sub: 'Circuitos y ley de Ohm', d: 6, say: 'Tema cinco. Circuitos eléctricos.' },
  { t: 'formula', label: 'Ley de Ohm', f: 'V = I · R', note: 'Voltios, amperios, ohmios.', d: 9 },
  { t: 'table', head: 'Asociaciones', rows: [['Serie', 'R se suman, misma I'], ['Paralelo', 'misma V'], ['Energía', 'E = P · t', 'c4']], d: 11, try: 1, tryq: '¿Dos resistencias de 10 Ω en paralelo?' },
  E(['Pasa mA a A', 'Casas: en paralelo', 'Amperímetro en serie']) ],
  { after: 2, q: 'Dos de 10 Ω en paralelo equivalen a…', o: ['20 Ω', '5 Ω', '10 Ω', '100 Ω'], a: 1, why: '10 · 10 / 20.' }),
R('te1-t6-electronica', 6, 'Electrónica', 'Pequeños pero listos', [
  { t: 'title', kick: 'TEMA 6', text: 'Electrónica', sub: 'Componentes y sensores', d: 6, say: 'Tema seis. Componentes electrónicos y sensores.' },
  { t: 'table', head: 'Componentes', rows: [['Resistencia', 'limita'], ['LED', 'luz, con polaridad'], ['LDR', 'sensor de luz'], ['Transistor', 'interruptor', 'c4']], d: 11 },
  { t: 'formula', label: 'Resistencia del LED', f: 'R = (V − V_LED) / I', note: '5 V, LED rojo 2 V, 20 mA → 150 Ω', d: 10, try: 1, tryq: '¿Qué vale marrón-negro-rojo?' },
  E(['Pata larga al +', 'Tercera banda = ceros', 'Sin resistencia se quema']) ],
  { after: 2, q: 'Marrón-negro-rojo vale…', o: ['102 Ω', '1 kΩ', '10 Ω', '100 kΩ'], a: 1, why: '10 y dos ceros.' }),
R('te1-t7-programacion', 7, 'Programación', 'Paso a paso', [
  { t: 'title', kick: 'TEMA 7', text: 'Programación', sub: 'Algoritmos, bloques y Python', d: 6, say: 'Tema siete. Algoritmos y programación.' },
  { t: 'table', head: 'Piezas', rows: [['Variable', 'guarda un dato'], ['Condicional', 'si… entonces'], ['Bucle', 'repetir'], ['Función', 'bloque con nombre', 'c4']], d: 11 },
  { t: 'text', head: 'Traza', body: 's = 0; para i de 1 a 4: s = s + i. Anota s en cada vuelta.', d: 10, try: 1, tryq: '¿Cuánto vale s al final?' },
  E(['Primero en papel', 'Cuidado con los bucles infinitos', '= asigna, == compara']) ],
  { after: 2, q: 's al final vale…', o: ['4', '10', '6', '0'], a: 1, why: '1 + 2 + 3 + 4.' }),
R('te1-t8-control', 8, 'Control', 'Mide, decide, actúa', [
  { t: 'title', kick: 'TEMA 8', text: 'Control y robótica', sub: 'Sensores y actuadores', d: 6, say: 'Tema ocho. Sistemas de control y robots.' },
  { t: 'table', head: 'Sistema', rows: [['Sensor', 'entrada'], ['Controlador', 'decide'], ['Actuador', 'salida', 'c4']], d: 10 },
  { t: 'text', head: 'Lazo cerrado', body: 'El sensor comprueba el resultado y el controlador corrige: como un termostato.', d: 10, try: 1, tryq: '¿El riego con temporizador es lazo abierto o cerrado?' },
  E(['Sensor = entrada', 'Realimentación', 'Motor con driver']) ],
  { after: 2, q: 'Riego con temporizador:', o: ['lazo cerrado', 'lazo abierto', 'no es control', 'robot'], a: 1, why: 'No mide la humedad.' }),
R('te1-t9-iot', 9, 'IoT', 'Objetos conectados', [
  { t: 'title', kick: 'TEMA 9', text: 'Internet de las cosas', sub: 'Y domótica', d: 6, say: 'Tema nueve. Internet de las cosas y domótica.' },
  { t: 'table', head: 'Cadena IoT', rows: [['Dispositivo', 'mide y actúa'], ['Red', 'wifi, radio'], ['Nube', 'datos y reglas'], ['App', 'control', 'c4']], d: 11 },
  { t: 'text', head: 'Reglas', body: 'SI es de noche Y hay alguien, ENTONCES enciende la luz.', d: 9, try: 1, tryq: '¿Qué es lo primero al instalar una cámara conectada?' },
  E(['Y: las dos a la vez', 'Ahorro y confort', 'Cambia la contraseña de fábrica']) ],
  { after: 2, q: 'Lo primero con un dispositivo conectado:', o: ['pintarlo', 'cambiar la contraseña de fábrica', 'desactivar actualizaciones', 'compartir la clave'], a: 1, why: 'Puerta de entrada habitual.' }),
R('te1-t10-redes', 10, 'Redes', 'Ceros y unos', [
  { t: 'title', kick: 'TEMA 10', text: 'Datos y redes', sub: 'Binario e internet', d: 6, say: 'Tema diez. Bits, bytes y redes.' },
  { t: 'formula', label: 'Binario', f: '01001101 = 64 + 8 + 4 + 1 = 77', note: '1 byte = 8 bits', d: 10 },
  { t: 'table', head: 'Red', rows: [['Router', 'conecta'], ['IP', 'dirección'], ['DNS', 'nombre → IP', 'c4']], d: 9, try: 1, tryq: '¿Cuántos megabits son 10 megabytes?' },
  E(['MB × 8 = Mb', 'RAM se borra al apagar', 'Internet: red de redes']) ],
  { after: 2, q: '10 MB son…', o: ['10 Mb', '80 Mb', '1,25 Mb', '1000 Mb'], a: 1, why: '1 byte = 8 bits.' }),
R('te1-t11-seguridad', 11, 'Seguridad', 'Cierra la puerta digital', [
  { t: 'title', kick: 'TEMA 11', text: 'Seguridad digital', sub: 'Identidad y bienestar', d: 6, say: 'Tema once. Seguridad, identidad y bienestar digital.' },
  { t: 'table', head: 'Protégete', rows: [['Contraseña', 'larga y única'], ['Doble factor', 'activado'], ['Actualizar', 'siempre'], ['Copias', '3-2-1', 'c4']], d: 11 },
  { t: 'text', head: 'Phishing', body: 'Urgencia, premio o amenaza, y un enlace: sospecha. Nadie serio pide tu contraseña.', d: 10, try: 1, tryq: '¿Qué haces ante un SMS de paquete retenido con enlace?' },
  E(['Piensa antes de publicar', 'Ciberacoso: cuéntalo', 'Desconecta antes de dormir']) ],
  { after: 2, q: 'SMS de paquete retenido con enlace:', o: ['pagar rápido', 'no pulsar y borrar', 'reenviarlo', 'responder'], a: 1, why: 'Es phishing.' }),
R('te1-t12-sostenible', 12, 'Sostenibilidad', 'Tecnología para el planeta', [
  { t: 'title', kick: 'TEMA 12', text: 'Tecnología sostenible', sub: 'Energía y economía circular', d: 6, say: 'Tema doce. Energía y economía circular.' },
  { t: 'table', head: 'Fuentes', rows: [['Solar', 'renovable'], ['Eólica', 'renovable'], ['Gas', 'no renovable'], ['Petróleo', 'no renovable', 'c4']], d: 10 },
  { t: 'formula', label: 'Consumo', f: 'E = P · t', note: '2 kW × 3 h = 6 kWh', d: 9, try: 1, tryq: '¿Dónde se lleva un móvil roto?' },
  E(['Reducir primero', 'Etiqueta A', 'RAEE al punto limpio']) ],
  { after: 2, q: 'Un móvil roto se lleva…', o: ['a la basura', 'al punto limpio', 'al contenedor azul', 'al amarillo'], a: 1, why: 'Es un RAEE.' })
];
})();
