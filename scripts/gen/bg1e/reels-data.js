/* Reels de Biología y Geología (1.º ESO). Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
function E(items) { return { t: 'end', items: items, d: 7 }; }
window.REELS = [
R('bg1e-t1-metodo', 1, 'Método', 'Piensa como científico', [
  { t: 'title', kick: 'TEMA 1', text: 'El trabajo científico', sub: 'preguntas y pruebas', d: 6, say: 'Tema uno. Cómo trabaja la ciencia.' },
  { t: 'text', head: 'Hipótesis', body: 'Una respuesta provisional que se puede comprobar con datos.', d: 9 },
  { t: 'table', head: 'Variables', rows: [['Independiente', 'la que cambio'], ['Dependiente', 'la que mido', 'c2'], ['Controladas', 'iguales']], d: 10, try: 1, tryq: '¿Para qué sirve el grupo control?' },
  { t: 'text', head: 'Repite', body: 'Muchos individuos y varias repeticiones: así el azar no engaña.', d: 8 },
  E(['Una variable cada vez', 'Grupo control', 'Correlación no es causa']) ],
  { after: 2, q: 'La variable que mido es la…', o: ['independiente', 'dependiente', 'controlada', 'aleatoria'], a: 1, why: 'Depende de la que cambio.' }),
R('bg1e-t2-universo', 2, 'Universo', 'Nuestro lugar', [
  { t: 'title', kick: 'TEMA 2', text: 'Universo', sub: 'La Tierra en el universo', d: 6, say: 'Tema dos. La Tierra en el universo.' },
  { t: 'table', head: 'Movimientos', rows: [['Rotación', '24 h: día y noche'], ['Traslación', '365 días: año'], ['Eje 23,5°', 'estaciones', 'c4']], d: 10, try: 1, tryq: '¿Por qué hay estaciones?' },
  { t: 'text', head: 'Sistema Solar', body: 'Cuatro planetas rocosos y cuatro gigantes.', d: 8 },
  E(['Año luz = distancia', 'En verano no estamos más cerca', 'Ocho planetas']) ],
  { after: 2, q: 'Las estaciones se deben a…', o: ['la inclinación del eje', 'la distancia al Sol', 'la Luna', 'las nubes'], a: 0, why: '23,5°.' }),
R('bg1e-t3-minerales', 3, 'Minerales y rocas', '¿Quién raya a quién?', [
  { t: 'title', kick: 'TEMA 3', text: 'Minerales y rocas', sub: 'La geosfera', d: 6, say: 'Tema tres. La geosfera: minerales y rocas.' },
  { t: 'table', head: 'Rocas', rows: [['Magmáticas', 'granito, basalto'], ['Sedimentarias', 'caliza, arenisca'], ['Metamórficas', 'mármol, pizarra', 'c4']], d: 10, try: 1, tryq: '¿Qué raya al vidrio: el cuarzo o la calcita?' },
  { t: 'text', head: 'Mohs', body: 'Del talco (1) al diamante (10).', d: 8 },
  E(['Mineral ≠ roca', 'Fósiles → sedimentaria', 'Nunca entres en minas']) ],
  { after: 2, q: '¿Qué raya al vidrio?', o: ['el cuarzo', 'la calcita', 'el talco', 'el yeso'], a: 0, why: 'Dureza 7 frente a 5,5.' }),
R('bg1e-t4-atmosfera', 4, 'Aire y agua', 'Capas que nos protegen', [
  { t: 'title', kick: 'TEMA 4', text: 'Aire y agua', sub: 'Atmósfera e hidrosfera', d: 6, say: 'Tema cuatro. La atmósfera y la hidrosfera.' },
  { t: 'table', head: 'Aire', rows: [['Nitrógeno', '78 %'], ['Oxígeno', '21 %'], ['Otros', '1 %', 'c4']], d: 10, try: 1, tryq: '¿Dónde está la capa de ozono?' },
  { t: 'text', head: 'Ciclo del agua', body: 'Evaporación, condensación, precipitación, escorrentía e infiltración.', d: 8 },
  E(['97 % agua salada', 'Ozono ≠ invernadero', 'Ahorra agua']) ],
  { after: 2, q: 'La capa de ozono está en la…', o: ['estratosfera', 'troposfera', 'exosfera', 'mesosfera'], a: 0, why: 'Entre 12 y 50 km.' }),
R('bg1e-t5-celula', 5, 'La célula', 'La unidad de la vida', [
  { t: 'title', kick: 'TEMA 5', text: 'La célula', sub: 'Seres vivos y célula', d: 6, say: 'Tema cinco. Los seres vivos y la célula.' },
  { t: 'table', head: 'Funciones', rows: [['Nutrición', 'materia y energía'], ['Relación', 'estímulos'], ['Reproducción', 'nuevos seres', 'c4']], d: 10, try: 1, tryq: '¿Qué tiene la célula vegetal que no tiene la animal?' },
  { t: 'text', head: 'Tipos de célula', body: 'Procariota sin núcleo; eucariota con núcleo.', d: 8 },
  E(['Pared y cloroplastos: vegetal', 'Los virus no son células', 'Ocular × objetivo']) ],
  { after: 2, q: 'Solo la célula vegetal tiene…', o: ['cloroplastos', 'núcleo', 'membrana', 'mitocondrias'], a: 0, why: 'Hacen la fotosíntesis.' }),
R('bg1e-t6-clasificacion', 6, 'Clasificar', 'Cinco reinos', [
  { t: 'title', kick: 'TEMA 6', text: 'Clasificar', sub: 'Clasificación', d: 6, say: 'Tema seis. La clasificación de los seres vivos.' },
  { t: 'table', head: 'Reinos', rows: [['Moneras', 'bacterias'], ['Protoctistas', 'protozoos, algas'], ['Hongos', 'setas, levaduras'], ['Plantas y animales', 'pluricelulares', 'c4']], d: 10, try: 1, tryq: '¿A qué reino pertenece una seta?' },
  { t: 'text', head: 'Nombre científico', body: 'Género con mayúscula y especie en minúscula, en cursiva.', d: 8 },
  E(['Especie: hijos fértiles', 'Clave dicotómica: dos opciones', 'Hongos no son plantas']) ],
  { after: 2, q: 'La seta pertenece al reino…', o: ['hongos', 'plantas', 'animales', 'moneras'], a: 0, why: 'Heterótrofo con quitina.' }),
R('bg1e-t7-microorganismos', 7, 'Microbios', 'Pequeños gigantes', [
  { t: 'title', kick: 'TEMA 7', text: 'Microbios', sub: 'Microorganismos y virus', d: 6, say: 'Tema siete. Microorganismos, hongos y virus.' },
  { t: 'table', head: 'Grupos', rows: [['Bacterias', 'procariotas'], ['Protozoos', 'ameba'], ['Algas', 'fotosíntesis'], ['Hongos', 'levaduras', 'c4']], d: 10, try: 1, tryq: '¿Sirve un antibiótico contra la gripe?' },
  { t: 'text', head: 'Virus', body: 'No son células: solo se multiplican dentro de una.', d: 8 },
  E(['Antibiótico solo contra bacterias', 'Lávate las manos', 'Setas: solo con experto']) ],
  { after: 2, q: 'Un antibiótico sirve contra…', o: ['bacterias', 'virus', 'todo', 'nada'], a: 0, why: 'No contra virus.' }),
R('bg1e-t8-plantas', 8, 'Plantas', 'Fábricas de oxígeno', [
  { t: 'title', kick: 'TEMA 8', text: 'Plantas', sub: 'Las plantas', d: 6, say: 'Tema ocho. Las plantas.' },
  { t: 'table', head: 'Fotosíntesis', rows: [['Entra', 'agua y CO₂'], ['Necesita', 'luz'], ['Sale', 'glucosa y O₂', 'c4']], d: 10, try: 1, tryq: '¿Las plantas respiran?' },
  { t: 'text', head: 'Grupos', body: 'Musgos, helechos, gimnospermas y angiospermas.', d: 8 },
  E(['También respiran', 'Pino: gimnosperma', 'Flor → fruto']) ],
  { after: 2, q: 'Las plantas respiran…', o: ['siempre, día y noche', 'solo de noche', 'nunca', 'solo en verano'], a: 0, why: 'Como todos los seres vivos.' }),
R('bg1e-t9-invertebrados', 9, 'Invertebrados', 'Sin columna', [
  { t: 'title', kick: 'TEMA 9', text: 'Invertebrados', sub: 'Invertebrados', d: 6, say: 'Tema nueve. Los animales invertebrados.' },
  { t: 'table', head: 'Artrópodos', rows: [['Insectos', '6 patas'], ['Arácnidos', '8 patas'], ['Crustáceos', '10 o más', 'c4']], d: 10, try: 1, tryq: '¿Es la araña un insecto?' },
  { t: 'text', head: 'Moluscos', body: 'Cuerpo blando: caracol, mejillón, pulpo.', d: 8 },
  E(['95 % de los animales', 'Exoesqueleto y muda', 'Medusa: cnidario']) ],
  { after: 2, q: 'La araña es un…', o: ['arácnido', 'insecto', 'crustáceo', 'molusco'], a: 0, why: '8 patas, sin antenas.' }),
R('bg1e-t10-vertebrados', 10, 'Vertebrados', 'Con columna', [
  { t: 'title', kick: 'TEMA 10', text: 'Vertebrados', sub: 'Vertebrados', d: 6, say: 'Tema diez. Los animales vertebrados.' },
  { t: 'table', head: 'Grupos', rows: [['Peces', 'branquias'], ['Anfibios', 'metamorfosis'], ['Reptiles', 'escamas'], ['Aves y mamíferos', 'temperatura constante', 'c4']], d: 10, try: 1, tryq: '¿El delfín es un pez?' },
  { t: 'text', head: 'Protegidos', body: 'Fartet, tortuga mora, águila perdicera.', d: 8 },
  E(['Plumas: ave', 'Pelo: mamífero', 'Protege su hábitat']) ],
  { after: 2, q: 'El delfín es…', o: ['un mamífero', 'un pez', 'un anfibio', 'un reptil'], a: 0, why: 'Pulmones y crías que maman.' }),
R('bg1e-t11-relieve', 11, 'Relieve', 'Agua, viento y riesgo', [
  { t: 'title', kick: 'TEMA 11', text: 'El relieve', sub: 'y los riesgos', d: 6, say: 'Tema once. Cómo se modela el paisaje.' },
  { t: 'text', head: 'Procesos', body: 'Meteorización, erosión, transporte y sedimentación.', d: 8 },
  { t: 'text', head: 'Ramblas', body: 'Cauces secos que con lluvia intensa llevan avenidas en minutos.', d: 9, try: 1, tryq: '¿Qué factor baja si no construimos en zonas inundables?' },
  { t: 'table', head: 'Riesgo', rows: [['Peligrosidad', 'el fenómeno'], ['Exposición', 'lo que hay', 'c2'], ['Vulnerabilidad', 'cuánto se daña', 'c4']], d: 10 },
  E(['Internos construyen', 'Externos desgastan', 'Prevenir']) ],
  { after: 2, q: 'No construir en ramblas reduce…', o: ['la peligrosidad', 'la exposición', 'la lluvia', 'la erosión'], a: 1, why: 'Hay menos bienes en peligro.' }),
R('bg1e-t12-ecologia', 12, 'Ecología', 'Energía, materia y Mar Menor', [
  { t: 'title', kick: 'TEMA 12', text: 'Ecosistemas', sub: 'y sostenibilidad', d: 6, say: 'Tema doce. Ecosistemas y sostenibilidad.' },
  { t: 'table', head: 'Niveles', rows: [['Productores', 'luz → materia'], ['Consumidores', 'comen a otros', 'c2'], ['Descomponedores', 'reciclan']], d: 10 },
  { t: 'text', head: '10 %', body: 'Solo una pequeña parte de la energía pasa al siguiente nivel.', d: 8, try: 1, tryq: '¿Qué causa la eutrofización?' },
  { t: 'text', head: 'Mar Menor', body: 'Exceso de nitratos, algas, falta de oxígeno y muerte de peces.', d: 9 },
  E(['Energía fluye', 'Materia circula', 'Actúa sostenible']) ],
  { after: 2, q: 'La eutrofización se debe a…', o: ['falta de sal', 'exceso de nutrientes', 'el frío', 'los terremotos'], a: 1, why: 'Sobre todo nitratos.' })
];
})();
