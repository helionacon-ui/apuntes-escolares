/* Reels de Historia del Arte. Un reel por tema, unos 2 minutos.
   Escenas declarativas: las dibuja comun/reels.js en un lienzo vertical y las narra la voz del navegador. */
(function () {
function R(id, n, tema, title, scenes, stop) { return { id: id, tema: tema, title: title, link: 'tema-' + (n < 10 ? '0' : '') + n + '.html#fondo', scenes: scenes, stops: [stop] }; }
window.REELS = [
R('a-t1-lenguaje', 1, 'Lenguaje', 'Cómo comentar una obra', [
  { t: 'title', kick: 'TEMA 1', text: 'El lenguaje del arte', sub: 'Método de comentario', d: 6, say: 'Tema uno. Cómo mirar y comentar cualquier obra de arte.' },
  { t: 'steps', head: 'Comentario', items: ['Catalogación', 'Análisis formal', 'Significado', 'Contexto y función', 'Valoración'], d: 13 },
  { t: 'table', head: 'Escultura', rows: [['Talla', 'quitar material'], ['Modelado', 'añadir'], ['Fundición', 'molde y bronce', 'c4']], d: 11, try: 1, tryq: '¿Una figura de barro es talla o modelado?' },
  { t: 'table', head: 'Pintura', rows: [['Fresco', 'mortero húmedo'], ['Temple', 'huevo o cola'], ['Óleo', 'aceite, veladuras', 'c4']], d: 11 },
  { t: 'end', items: ['Describe y explica', 'Usa vocabulario técnico', 'Termina valorando'], d: 7 } ],
  { after: 2, q: 'La pieza central de un arco es…', o: ['la clave', 'el salmer', 'la imposta', 'la flecha'], a: 0, why: 'Cierra el arco.' }),
R('a-t2-grecia', 2, 'Grecia', 'Órdenes y escultura', [
  { t: 'title', kick: 'TEMA 2', text: 'Arte griego', sub: 'Proporción y armonía', d: 6, say: 'Tema dos. Grecia y la belleza basada en la proporción.' },
  { t: 'table', head: 'Órdenes', rows: [['Dórico', 'sin basa, equino'], ['Jónico', 'volutas'], ['Corintio', 'acanto', 'c4']], d: 12, try: 1, tryq: '¿Qué orden no tiene basa?' },
  { t: 'text', head: 'Partenón', body: 'Dórico, períptero, octástilo. Ictino y Calícrates, con Fidias. 447-432 antes de Cristo.', d: 11 },
  { t: 'steps', head: 'Escultura', items: ['Arcaica: kurós rígido', 'Clásica: Policleto, 7 cabezas', 'Siglo IV: Lisipo, 8 cabezas', 'Helenística: Laocoonte'], d: 13 },
  { t: 'end', items: ['Contrapposto', 'Canon', 'Copias romanas'], d: 7 } ],
  { after: 3, q: 'El canon de siete cabezas es de…', o: ['Policleto', 'Lisipo', 'Fidias', 'Mirón'], a: 0, why: 'Doríforo.' }),
R('a-t3-roma', 3, 'Roma', 'Arco, hormigón y poder', [
  { t: 'title', kick: 'TEMA 3', text: 'Arte romano', sub: 'Utilidad y propaganda', d: 6, say: 'Tema tres. Roma, la ingeniería y el arte al servicio del poder.' },
  { t: 'table', head: 'Técnica', rows: [['Arco', 'medio punto'], ['Bóvedas', 'cañón, arista'], ['Cúpula', 'Panteón'], ['Material', 'hormigón', 'c4']], d: 12 },
  { t: 'table', head: 'Edificios', rows: [['Teatro', 'Cartagena'], ['Anfiteatro', 'Coliseo'], ['Acueducto', 'Segovia', 'c4']], d: 11, try: 1, tryq: '¿Para qué servía un anfiteatro?' },
  { t: 'text', head: 'Retrato', body: 'Realista, pero en el Imperio idealiza: Augusto de Prima Porta copia la pose del Doríforo.', d: 11 },
  { t: 'end', items: ['Teatro de Cartagena: época de Augusto', 'Columna de Trajano', 'Ara Pacis'], d: 7 } ],
  { after: 3, q: 'El Teatro Romano de Cartagena es de época de…', o: ['Augusto', 'Trajano', 'Adriano', 'Constantino'], a: 0, why: 'Finales del siglo I a. C.' }),
R('a-t4-medieval', 4, 'Bizancio e Islam', 'Cúpulas y arcos', [
  { t: 'title', kick: 'TEMA 4', text: 'Bizancio y Al-Ándalus', sub: 'Cúpulas, mosaicos, arcos', d: 6, say: 'Tema cuatro. Del cristianismo primitivo al arte andalusí.' },
  { t: 'text', head: 'Bizancio', body: 'Santa Sofía: cúpula sobre pechinas. Mosaicos de fondo dorado en Rávena.', d: 11 },
  { t: 'table', head: 'Mezquita', rows: [['Quibla', 'muro hacia La Meca'], ['Mihrab', 'nicho'], ['Alminar', 'torre', 'c4']], d: 11, try: 1, tryq: '¿Dónde se abre el mihrab?' },
  { t: 'steps', head: 'Al-Ándalus', items: ['Córdoba, 785', 'Aljafería, siglo XI', 'Giralda, almohade', 'Alhambra, nazarí'], d: 12 },
  { t: 'end', items: ['Herradura: visigoda y califal', 'Monteagudo, Murcia', 'Decoración sin figuras'], d: 7 } ],
  { after: 2, q: 'Las pechinas sirven para…', o: ['pasar del cuadrado al círculo', 'iluminar', 'decorar arcos', 'separar naves'], a: 0, why: 'Sostienen la cúpula.' }),
R('a-t5-romanico', 5, 'Románico', 'Piedra y penumbra', [
  { t: 'title', kick: 'TEMA 5', text: 'Románico', sub: 'Siglos XI y XII', d: 6, say: 'Tema cinco. El románico, el arte de los monasterios y del Camino de Santiago.' },
  { t: 'table', head: 'Arquitectura', rows: [['Arco', 'medio punto'], ['Bóveda', 'cañón y arista'], ['Muros', 'gruesos, poca luz', 'c4']], d: 12 },
  { t: 'text', head: 'Peregrinación', body: 'Cruz latina, tribuna, girola y absidiolos para las reliquias. Santiago, Frómista.', d: 11, try: 1, tryq: '¿Para qué sirve la girola?' },
  { t: 'text', head: 'Imagen', body: 'Pantocrátor en mandorla con el tetramorfos. Hieratismo, frontalidad, colores planos.', d: 11 },
  { t: 'end', items: ['Ley del marco', 'Taüll, 1123', 'Pórtico de la Gloria, 1188'], d: 7 } ],
  { after: 2, q: 'El arco del románico es…', o: ['de medio punto', 'apuntado', 'lobulado', 'carpanel'], a: 0, why: 'Herencia romana.' }),
R('a-t6-gotico', 6, 'Gótico', 'Altura y luz', [
  { t: 'title', kick: 'TEMA 6', text: 'Gótico', sub: 'La catedral de luz', d: 6, say: 'Tema seis. El gótico y la conquista de la luz.' },
  { t: 'steps', head: 'Sistema', items: ['Arco apuntado', 'Bóveda de crucería', 'Arbotante', 'Contrafuerte', 'Vidriera'], d: 13, try: 1, tryq: '¿Qué lleva el empuje al contrafuerte?' },
  { t: 'formula', label: 'Empuje de un arco', f: 'H = w·L² / 8f', note: 'Más flecha, menos empuje lateral.', d: 11 },
  { t: 'text', head: 'Pintura', body: 'Giotto da volumen y emoción. Van Eyck perfecciona el óleo con detalle y simbolismo.', d: 11 },
  { t: 'end', items: ['Burgos, León, Toledo', 'Catedral de Murcia', 'Capilla de los Vélez'], d: 7 } ],
  { after: 2, q: 'El arbotante lleva el empuje…', o: ['al contrafuerte', 'al pilar interior', 'al suelo directamente', 'a la vidriera'], a: 0, why: 'Arco exterior.' }),
R('a-t7-renacimiento', 7, 'Renacimiento', 'Florencia y Roma', [
  { t: 'title', kick: 'TEMA 7', text: 'Renacimiento', sub: 'Italia, siglos XV y XVI', d: 6, say: 'Tema siete. El Renacimiento italiano y la perspectiva.' },
  { t: 'text', head: 'Humanismo', body: 'El ser humano en el centro, la Antigüedad como modelo, los mecenas como los Médici.', d: 10 },
  { t: 'table', head: 'Quattrocento', rows: [['Brunelleschi', 'cúpula'], ['Masaccio', 'perspectiva'], ['Botticelli', 'Venus', 'c4']], d: 11 },
  { t: 'table', head: 'Cinquecento', rows: [['Leonardo', 'sfumato'], ['Miguel Ángel', 'terribilità'], ['Rafael', 'armonía'], ['Tiziano', 'color', 'c4']], d: 12, try: 1, tryq: '¿Quién pintó la bóveda de la Sixtina?' },
  { t: 'end', items: ['Perspectiva lineal', 'Composición triangular', 'Manierismo desde 1520'], d: 7 } ],
  { after: 3, q: 'El sfumato es de…', o: ['Leonardo', 'Rafael', 'Masaccio', 'Tiziano'], a: 0, why: 'La Gioconda.' }),
R('a-t8-espana16', 8, 'España', 'Plateresco, Herrera y El Greco', [
  { t: 'title', kick: 'TEMA 8', text: 'Renacimiento en España', sub: 'Y El Greco', d: 6, say: 'Tema ocho. Cómo llega el Renacimiento a España.' },
  { t: 'steps', head: 'Arquitectura', items: ['Plateresco: Salamanca', 'Purismo: Carlos V', 'Herreriano: El Escorial'], d: 12, try: 1, tryq: '¿Qué etapa es más austera?' },
  { t: 'text', head: 'El Escorial', body: 'Felipe II, Juan Bautista de Toledo y Juan de Herrera. Templo, palacio, panteón y monasterio.', d: 11 },
  { t: 'text', head: 'El Greco', body: 'Figuras alargadas, luz irreal, dos mundos. El entierro del señor de Orgaz.', d: 11 },
  { t: 'end', items: ['Madera policromada', 'Sofonisba Anguissola', 'Torre de la catedral de Murcia'], d: 7 } ],
  { after: 2, q: 'El Escorial es de estilo…', o: ['herreriano', 'plateresco', 'barroco', 'gótico'], a: 0, why: 'Austeridad geométrica.' }),
R('a-t9-barroco', 9, 'Barroco', 'Persuadir y emocionar', [
  { t: 'title', kick: 'TEMA 9', text: 'Barroco', sub: 'Siglo XVII', d: 6, say: 'Tema nueve. El Barroco, un arte para emocionar.' },
  { t: 'text', head: 'Contexto', body: 'Contrarreforma y absolutismo: el arte convence y conmueve.', d: 9 },
  { t: 'table', head: 'Maestros', rows: [['Bernini', 'movimiento'], ['Caravaggio', 'tenebrismo'], ['Rembrandt', 'luz dorada'], ['Velázquez', 'perspectiva aérea', 'c4']], d: 13, try: 1, tryq: '¿Quién pintó Las Meninas?' },
  { t: 'text', head: 'Murcia', body: 'Fachada de la catedral de Jaime Bort y los pasos y el Belén de Salzillo.', d: 10 },
  { t: 'end', items: ['Diagonal y forma abierta', 'Imaginería en madera', 'Las Meninas, 1656'], d: 7 } ],
  { after: 3, q: 'La vocación de San Mateo es de…', o: ['Caravaggio', 'Rubens', 'Ribera', 'Zurbarán'], a: 0, why: 'Tenebrismo.' }),
R('a-t10-goya', 10, 'Siglo XIX', 'Goya y su tiempo', [
  { t: 'title', kick: 'TEMA 10', text: 'De Goya al Realismo', sub: '1750-1860', d: 6, say: 'Tema diez. Neoclasicismo, Goya, Romanticismo y Realismo.' },
  { t: 'steps', head: 'Goya', items: ['Cartones para tapices', 'Retratos de corte', 'Guerra: El 3 de mayo', 'Pinturas negras'], d: 13, try: 1, tryq: '¿Dónde pintó las Pinturas negras?' },
  { t: 'table', head: 'Corrientes', rows: [['Neoclasicismo', 'razón, David'], ['Romanticismo', 'sentimiento, Delacroix'], ['Realismo', 'vida real, Courbet', 'c4']], d: 12 },
  { t: 'text', head: 'Novedad', body: 'Academias, Salón, crítica y fotografía cambian el oficio del artista.', d: 9 },
  { t: 'end', items: ['Prado de Villanueva', 'La Libertad guiando al pueblo', 'Las espigadoras'], d: 7 } ],
  { after: 2, q: 'El 3 de mayo de Goya es de…', o: ['1814', '1789', '1830', '1850'], a: 0, why: 'Tras la guerra.' }),
R('a-t11-impresionismo', 11, 'Impresionismo', 'Luz, hierro y curvas', [
  { t: 'title', kick: 'TEMA 11', text: 'Impresionismo y Modernismo', sub: '1870-1910', d: 6, say: 'Tema once. Pintar la luz y construir con hierro.' },
  { t: 'text', head: 'Impresionismo', body: 'Al aire libre, pincelada suelta, colores puros y sombras de color. Primera exposición en 1874.', d: 11, try: 1, tryq: '¿De qué color son las sombras impresionistas?' },
  { t: 'table', head: 'Después', rows: [['Cézanne', 'cubismo'], ['Van Gogh', 'expresionismo'], ['Gauguin', 'fauvismo', 'c4']], d: 11 },
  { t: 'text', head: 'Arquitectura', body: 'Hierro y cristal: Torre Eiffel. Modernismo: Gaudí y, en Cartagena, Víctor Beltrí.', d: 11 },
  { t: 'end', items: ['Monet, 1872', 'Palacio de Cristal, 1851', 'Palacio Aguirre'], d: 7 } ],
  { after: 2, q: 'La primera exposición impresionista fue en…', o: ['1874', '1851', '1889', '1905'], a: 0, why: 'París.' }),
R('a-t12-vanguardias', 12, 'Vanguardias', 'Romper las reglas', [
  { t: 'title', kick: 'TEMA 12', text: 'Vanguardias', sub: 'Siglo XX y XXI', d: 6, say: 'Tema doce. Las vanguardias y el arte actual.' },
  { t: 'table', head: '-ismos', rows: [['Fauvismo', 'color'], ['Cubismo', 'puntos de vista'], ['Dadá', 'antiarte'], ['Surrealismo', 'sueño', 'c4']], d: 13, try: 1, tryq: '¿Qué rompe el cubismo?' },
  { t: 'text', head: 'Guernica', body: 'Picasso, 1937. Blanco y negro, figuras rotas, símbolo contra la guerra.', d: 10 },
  { t: 'text', head: 'Arquitectura', body: 'Bauhaus, Le Corbusier y sus cinco puntos, Mies, Wright. En Murcia, Moneo.', d: 10 },
  { t: 'end', items: ['Pollock y Warhol', 'Maruja Mallo', 'Arte conceptual'], d: 7 } ],
  { after: 2, q: 'Las señoritas de Avignon inicia…', o: ['el cubismo', 'el fauvismo', 'el dadá', 'el pop art'], a: 0, why: '1907.' })
];
})();
