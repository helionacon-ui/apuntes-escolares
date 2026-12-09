/* Reels de Biología, Geología y Ciencias Ambientales (1.º Bachillerato). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('bg1-t1-metodo', 1, 'Método', 'Preguntar a la naturaleza', [
  { t: 'title', kick: 'TEMA 1', text: 'La investigación científica', sub: 'Hipótesis y variables', d: 6, say: 'Tema uno. Cómo se hace un buen experimento.' },
  { t: 'table', head: 'Variables', rows: [['Independiente', 'la que cambias'], ['Dependiente', 'la que mides'], ['Controladas', 'iguales', 'c4']], d: 11 },
  { t: 'text', head: 'Grupo control', body: 'Sin él no tienes con qué comparar.', d: 8, try: 1, tryq: 'Si cambias luz y agua a la vez, ¿qué pasa?' },
  { t: 'text', head: 'Cuidado', body: 'Correlación no es causalidad.', d: 8 },
  E(['Una variable cada vez', 'Réplicas', 'Comunica con claridad']) ],
  { after: 2, q: 'Si cambias dos variables a la vez…', o: ['es más rápido', 'no sabes cuál causó el efecto', 'es más fiable', 'no pasa nada'], a: 1, why: 'Hay que aislar cada factor.' }),
R('bg1-t2-ecosistemas', 2, 'Ecosistemas', 'La energía fluye, la materia circula', [
  { t: 'title', kick: 'TEMA 2', text: 'Los ecosistemas', sub: 'Energía y materia', d: 6, say: 'Tema dos. Cómo funciona un ecosistema.' },
  { t: 'table', head: 'Niveles', rows: [['Productores', 'fotosíntesis'], ['Consumidores', 'comen otros'], ['Descomponedores', 'reciclan', 'c4']], d: 11 },
  { t: 'text', head: 'Regla del 10 %', body: 'Solo una décima parte de la energía pasa al nivel siguiente.', d: 9, try: 1, tryq: '¿La energía se recicla?' },
  { t: 'text', head: 'Mar Menor', body: 'El exceso de nutrientes provoca eutrofización y falta de oxígeno.', d: 9 },
  E(['Energía: flecha', 'Materia: ciclo', 'Cuidado con los nutrientes']) ],
  { after: 2, q: 'En un ecosistema, lo que se recicla es…', o: ['la energía', 'la materia', 'la luz', 'el calor'], a: 1, why: 'La energía se pierde como calor.' }),
R('bg1-t3-sostenibilidad', 3, 'Sostenibilidad', 'Un planeta con límites', [
  { t: 'title', kick: 'TEMA 3', text: 'Impactos y sostenibilidad', sub: 'Clima, biodiversidad, recursos', d: 6, say: 'Tema tres. Los impactos humanos y cómo reducirlos.' },
  { t: 'text', head: 'Cambio climático', body: 'Más CO₂ por combustibles fósiles: el planeta se calienta.', d: 9 },
  { t: 'table', head: 'Amenazas', rows: [['Hábitat', 'destrucción'], ['Invasoras', 'desplazan'], ['Contaminación', 'plásticos, nitratos', 'c5']], d: 10, try: 1, tryq: '¿Es lo mismo efecto invernadero que agujero de ozono?' },
  { t: 'text', head: 'Soluciones', body: 'Reducir, reutilizar, reciclar; energía solar; espacios protegidos.', d: 9 },
  E(['Causa, efecto, solución', 'Huella de carbono', 'Ejemplos cercanos']) ],
  { after: 2, q: '¿Efecto invernadero y agujero de ozono son lo mismo?', o: ['Sí', 'No', 'Solo en verano', 'Depende'], a: 1, why: 'Calentamiento frente a pérdida de ozono.' }),
R('bg1-t4-historia', 4, 'Historia de la Tierra', 'Leer el tiempo en las rocas', [
  { t: 'title', kick: 'TEMA 4', text: 'Historia de la Tierra', sub: '4540 millones de años', d: 6, say: 'Tema cuatro. La historia de la Tierra y de la vida.' },
  { t: 'text', head: 'Superposición', body: 'Los estratos de abajo son más antiguos.', d: 8 },
  { t: 'text', head: 'Semivida', body: 'Tras cada semivida queda la mitad del isótopo.', d: 9, try: 1, tryq: '¿Cuánto queda tras dos semividas?' },
  { t: 'table', head: 'Eras', rows: [['Paleozoico', 'peces, anfibios'], ['Mesozoico', 'dinosaurios'], ['Cenozoico', 'mamíferos', 'c4']], d: 10 },
  E(['Datación relativa y absoluta', 'Fósiles guía', 'Extinciones masivas']) ],
  { after: 2, q: 'Tras dos semividas queda…', o: ['la mitad', 'un cuarto', 'un tercio', 'nada'], a: 1, why: '(1/2)² = 1/4.' }),
R('bg1-t5-estructura', 5, 'Interior', 'Viaje al centro de la Tierra', [
  { t: 'title', kick: 'TEMA 5', text: 'Estructura de la Tierra', sub: 'Lo que cuentan las ondas', d: 6, say: 'Tema cinco. Cómo sabemos lo que hay dentro de la Tierra.' },
  { t: 'table', head: 'Ondas', rows: [['P', 'sólidos y líquidos'], ['S', 'solo sólidos', 'c4']], d: 9 },
  { t: 'text', head: 'Núcleo externo', body: 'Las ondas S no lo atraviesan: es líquido.', d: 9, try: 1, tryq: '¿Qué separa la discontinuidad de Gutenberg?' },
  { t: 'text', head: 'Dos modelos', body: 'Composición: corteza, manto, núcleo. Dinámica: litosfera, manto, núcleo.', d: 10 },
  E(['Método sísmico', 'Moho, Gutenberg, Lehmann', 'Litosfera ≠ corteza']) ],
  { after: 2, q: 'La discontinuidad de Gutenberg separa…', o: ['corteza y manto', 'manto y núcleo', 'núcleo externo e interno', 'litosfera y astenosfera'], a: 1, why: 'A 2900 km.' }),
R('bg1-t6-tectonica', 6, 'Tectónica', 'Continentes en movimiento', [
  { t: 'title', kick: 'TEMA 6', text: 'Tectónica de placas', sub: 'De Wegener a hoy', d: 6, say: 'Tema seis. La tectónica de placas.' },
  { t: 'table', head: 'Bordes', rows: [['Divergente', 'dorsal'], ['Convergente', 'subducción'], ['Transformante', 'falla', 'c4']], d: 11 },
  { t: 'text', head: 'Velocidad', body: 'Unos centímetros al año: como crecen las uñas.', d: 8, try: 1, tryq: '¿Qué tipo de borde forma los Andes?' },
  { t: 'text', head: 'Murcia', body: 'África empuja a Eurasia: Béticas y terremotos.', d: 9 },
  E(['Pangea', 'Tres tipos de borde', 'Convección del manto']) ],
  { after: 2, q: 'Los Andes se forman en un borde…', o: ['divergente', 'transformante', 'convergente', 'pasivo'], a: 2, why: 'Subducción.' }),
R('bg1-t7-rocas', 7, 'Rocas', 'El ciclo de las rocas', [
  { t: 'title', kick: 'TEMA 7', text: 'Minerales y rocas', sub: 'Procesos geológicos', d: 6, say: 'Tema siete. Minerales, rocas y el ciclo que las une.' },
  { t: 'table', head: 'Rocas', rows: [['Magmáticas', 'granito, basalto'], ['Sedimentarias', 'caliza, arenisca'], ['Metamórficas', 'mármol, pizarra', 'c4']], d: 11 },
  { t: 'text', head: 'Truco', body: 'Cristales grandes: enfriamiento lento en profundidad.', d: 8, try: 1, tryq: '¿De qué roca procede el mármol?' },
  { t: 'text', head: 'La Unión', body: 'Galena y blenda: minerales de plomo y zinc.', d: 8 },
  E(['Mineral ≠ roca', 'Tres tipos de roca', 'Todo se transforma']) ],
  { after: 2, q: 'El mármol procede de…', o: ['la caliza', 'el granito', 'el basalto', 'la arcilla'], a: 0, why: 'Metamorfismo de la caliza.' }),
R('bg1-t8-riesgos', 8, 'Riesgos', 'Convivir con terremotos y riadas', [
  { t: 'title', kick: 'TEMA 8', text: 'Riesgos geológicos', sub: 'Predecir y prevenir', d: 6, say: 'Tema ocho. Los riesgos geológicos.' },
  { t: 'text', head: 'Fórmula', body: 'Riesgo = peligrosidad × exposición × vulnerabilidad.', d: 9 },
  { t: 'text', head: 'Lorca 2011', body: 'Magnitud 5,1, pero foco muy superficial: grandes daños.', d: 9, try: 1, tryq: '¿Magnitud e intensidad son lo mismo?' },
  { t: 'table', head: 'Medidas', rows: [['Estructurales', 'presas, refuerzos'], ['No estructurales', 'mapas, alertas', 'c4']], d: 9 },
  E(['P × E × V', 'Magnitud ≠ intensidad', 'No construir en ramblas']) ],
  { after: 2, q: 'La intensidad de un terremoto mide…', o: ['la energía', 'los efectos en un lugar', 'la profundidad', 'la duración'], a: 1, why: 'Escala EMS.' }),
R('bg1-t9-nutricion', 9, 'Nutrición animal', 'Cómo se alimentan los animales', [
  { t: 'title', kick: 'TEMA 9', text: 'Tejidos y nutrición', sub: 'En los animales', d: 6, say: 'Tema nueve. Tejidos animales y nutrición.' },
  { t: 'table', head: 'Respiración', rows: [['Insectos', 'tráqueas'], ['Peces', 'branquias'], ['Aves', 'pulmones y sacos', 'c4']], d: 11 },
  { t: 'text', head: 'Circulación', body: 'Abierta o cerrada; simple o doble.', d: 8, try: 1, tryq: '¿Qué excretan las aves?' },
  { t: 'text', head: 'Excreción', body: 'Amoniaco, urea o ácido úrico según el agua disponible.', d: 9 },
  E(['Cuatro tejidos', 'Cuatro aparatos', 'Adaptados al medio']) ],
  { after: 2, q: 'Las aves excretan sobre todo…', o: ['amoniaco', 'urea', 'ácido úrico', 'CO₂'], a: 2, why: 'Ahorran agua.' }),
R('bg1-t10-relacion', 10, 'Relación animal', 'Sentir, responder, reproducirse', [
  { t: 'title', kick: 'TEMA 10', text: 'Relación y reproducción', sub: 'En los animales', d: 6, say: 'Tema diez. Cómo perciben, responden y se reproducen los animales.' },
  { t: 'table', head: 'Coordinación', rows: [['Nervioso', 'rápido'], ['Endocrino', 'lento, hormonas', 'c4']], d: 9 },
  { t: 'text', head: 'Arco reflejo', body: 'Receptor, médula, efector: sin pasar por el encéfalo.', d: 9, try: 1, tryq: '¿La partenogénesis es sexual o asexual?' },
  { t: 'text', head: 'Reproducción', body: 'Asexual: clones. Sexual: variabilidad.', d: 8 },
  E(['Receptores y efectores', 'Neuronas y hormonas', 'Metamorfosis']) ],
  { after: 2, q: 'La partenogénesis es…', o: ['sexual', 'asexual', 'vivípara', 'hermafrodita'], a: 1, why: 'Sin fecundación.' }),
R('bg1-t11-plantas', 11, 'Plantas', 'Fábricas de azúcar', [
  { t: 'title', kick: 'TEMA 11', text: 'Fisiología vegetal', sub: 'Tejidos y funciones', d: 6, say: 'Tema once. Cómo viven las plantas.' },
  { t: 'table', head: 'Conductores', rows: [['Xilema', 'savia bruta, sube'], ['Floema', 'savia elaborada', 'c4']], d: 9 },
  { t: 'text', head: 'Fotosíntesis', body: 'CO₂ + agua + luz → glucosa + oxígeno.', d: 9, try: 1, tryq: '¿De dónde sale el oxígeno?' },
  { t: 'text', head: 'Hormonas', body: 'Auxinas, giberelinas, etileno, ácido abscísico.', d: 8 },
  E(['Xilema y floema', 'Factor limitante', 'Las plantas también respiran']) ],
  { after: 2, q: 'El oxígeno de la fotosíntesis viene…', o: ['del CO₂', 'del agua', 'de la glucosa', 'del suelo'], a: 1, why: 'Fotólisis del agua.' }),
R('bg1-t12-microbios', 12, 'Microorganismos', 'El mundo invisible', [
  { t: 'title', kick: 'TEMA 12', text: 'Microorganismos', sub: 'Y formas acelulares', d: 6, say: 'Tema doce. Bacterias, hongos, virus y priones.' },
  { t: 'text', head: 'Crecimiento', body: 'Una bacteria cada 20 minutos: 512 en tres horas.', d: 9 },
  { t: 'table', head: 'Acelulares', rows: [['Virus', 'ADN o ARN + cápsida'], ['Viroides', 'ARN desnudo'], ['Priones', 'proteínas', 'c4']], d: 10, try: 1, tryq: '¿Sirven los antibióticos contra virus?' },
  { t: 'text', head: 'Útiles', body: 'Pan, yogur, antibióticos, depuración de aguas.', d: 8 },
  E(['Bacterias procariotas', 'Virus: parásitos obligados', 'Usa bien los antibióticos']) ],
  { after: 2, q: 'Los antibióticos actúan contra…', o: ['virus', 'bacterias', 'priones', 'todo'], a: 1, why: 'Solo bacterias.' })
];
})();
