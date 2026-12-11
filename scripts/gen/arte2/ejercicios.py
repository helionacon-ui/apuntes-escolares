from ej import *

E = {
    1: [
        orden('Ordena el comentario de una obra de arte.', ['Catalogación', 'Análisis formal', 'Significado e iconografía', 'Contexto y función'], ['Primero, identificar la obra.'], ['Catalogación → análisis formal → significado → contexto.']),
        rel('¿Elemento sustentante o sustentado?', [('columna', 'sustentante'), ('muro', 'sustentante'), ('bóveda', 'sustentado'), ('arco', 'sustentado')], ['Sustentado: lo que carga.'], ['Columna y muro sustentantes; bóveda y arco sustentados.']),
        rel('Técnica pictórica.', [('pintura sobre el muro con el enlucido húmedo', 'fresco'), ('pigmento con huevo', 'temple'), ('pigmento con aceite', 'óleo')], ['Van Eyck perfecciona el óleo.'], ['Fresco, temple y óleo.']),
    ],
    2: [
        orden('Ordena los órdenes griegos del más sobrio al más decorado.', ['Dórico', 'Jónico', 'Corintio'], ['Volutas en el jónico; acanto en el corintio.'], ['Dórico → jónico → corintio.']),
        rel('Une cada escultor clásico con su obra o aportación.', [('Mirón', 'Discóbolo'), ('Policleto', 'Doríforo (canon)'), ('Fidias', 'decoración del Partenón'), ('Praxíteles', 'Hermes con Dioniso niño')], ['Canon de 7 cabezas.'], ['Mirón, Policleto, Fidias y Praxíteles.']),
        opc('El contrapposto consiste en…', ['apoyar el peso en una pierna, creando una curva natural del cuerpo', 'esculpir de frente y rígido', 'usar bronce'], 0, ['Policleto.'], ['Peso en una pierna, curva natural.']),
    ],
    3: [
        opc('La arquitectura romana es sobre todo…', ['abovedada (arco, bóveda, cúpula, hormigón)', 'adintelada en mármol', 'de madera'], 0, ['Frente a la griega.'], ['Abovedada.']),
        rel('Edificio romano.', [('espectáculos de gladiadores', 'anfiteatro'), ('carreras de carros', 'circo'), ('representaciones teatrales', 'teatro'), ('baños públicos', 'termas')], ['El de Cartagena es un teatro.'], ['Anfiteatro, circo, teatro y termas.']),
        vf('Órdenes que añade Roma a los griegos:', [('toscano', True), ('compuesto', True), ('dórico', False)], ['El dórico es griego.'], ['Toscano y compuesto.']),
    ],
    4: [
        rel('Une cada obra con su arte.', [('Santa Sofía', 'bizantino'), ('Mezquita de Córdoba', 'islámico (califal)'), ('Alhambra', 'islámico (nazarí)'), ('Giralda', 'islámico (almohade)')], ['Santa Sofía, 532-537.'], ['Bizantino, califal, nazarí y almohade.']),
        opc('La cúpula bizantina se apoya sobre…', ['pechinas', 'trompas góticas', 'arbotantes'], 0, ['Triángulos esféricos.'], ['Pechinas.']),
        opc('El arte islámico en las mezquitas es anicónico, es decir…', ['no representa figuras humanas ni animales', 'usa muchos iconos', 'solo usa oro'], 0, ['Decoración geométrica, vegetal y epigráfica.'], ['Sin figuras.']),
    ],
    5: [
        vf('Rasgos del románico:', [('arco de medio punto', True), ('bóveda de cañón', True), ('muros gruesos con pocos vanos', True), ('arbotantes', False)], ['Los arbotantes son góticos.'], ['Medio punto, cañón, muros gruesos.']),
        opc('La iglesia de peregrinación tiene girola para…', ['que los peregrinos circulen alrededor del altar', 'poner las campanas', 'enterrar a los reyes'], 0, ['Camino de Santiago.'], ['Circulación de peregrinos.']),
        opc('En el tímpano románico suele aparecer…', ['el Pantocrátor con el tetramorfos', 'escenas mitológicas', 'retratos de nobles'], 0, ['Cristo en majestad.'], ['Pantocrátor y tetramorfos.']),
    ],
    6: [
        rel('¿Románico o gótico?', [('arco apuntado', 'gótico'), ('bóveda de crucería', 'gótico'), ('bóveda de cañón', 'románico'), ('vidrieras grandes', 'gótico')], ['Gótico: luz y altura.'], ['Apuntado, crucería y vidrieras góticos; cañón románico.']),
        opc('El gótico nace hacia 1140 en…', ['Saint-Denis', 'Santiago de Compostela', 'Florencia'], 0, ['Abad Suger.'], ['Saint-Denis.']),
        rel('Pintor y aportación.', [('Giotto', 'volumen, espacio y emoción (Capilla Scrovegni)'), ('Van Eyck', 'óleo y detallismo flamenco')], ['El matrimonio Arnolfini.'], ['Giotto y Van Eyck.']),
    ],
    7: [
        rel('¿Quattrocento o Cinquecento?', [('Brunelleschi', 'Quattrocento'), ('Botticelli', 'Quattrocento'), ('Rafael', 'Cinquecento'), ('Miguel Ángel', 'Cinquecento')], ['Quattrocento: Florencia, siglo XV.'], ['Brunelleschi y Botticelli: XV; Rafael y Miguel Ángel: XVI.']),
        opc('El sfumato de Leonardo es…', ['un difuminado suave de los contornos', 'un color brillante', 'una técnica escultórica'], 0, ['La Gioconda.'], ['Difuminado de contornos.']),
        vf('Rasgos del manierismo:', [('figuras alargadas', True), ('posturas forzadas', True), ('colores irreales', True), ('equilibrio sereno clásico', False)], ['Desde 1520.'], ['Alargamiento, posturas forzadas y colores irreales.']),
    ],
    8: [
        orden('Ordena las etapas del Renacimiento español.', ['Plateresco', 'Purismo', 'Herreriano (El Escorial)'], ['El Escorial, 1563-1584.'], ['Plateresco → purismo → herreriano.']),
        rel('Une cada obra con su estilo.', [('fachada de la Universidad de Salamanca', 'plateresco'), ('Palacio de Carlos V en la Alhambra', 'purismo'), ('Monasterio de El Escorial', 'herreriano')], ['Plateresco: decoración menuda.'], ['Plateresco, purismo y herreriano.']),
        opc('Rasgo de El Greco:', ['figuras alargadas y espirituales con colores fríos', 'tenebrismo naturalista', 'paisajes al aire libre'], 0, ['Manierismo.'], ['Figuras alargadas y espiritualidad.']),
    ],
    9: [
        rel('Une cada artista barroco con su obra.', [('Bernini', 'Éxtasis de Santa Teresa'), ('Caravaggio', 'tenebrismo'), ('Velázquez', 'Las Meninas'), ('Salzillo', 'imaginería murciana del XVIII')], ['Velázquez, 1656.'], ['Bernini, Caravaggio, Velázquez y Salzillo.']),
        opc('La columna salomónica tiene el fuste…', ['en espiral (helicoidal)', 'liso', 'acanalado recto'], 0, ['Baldaquino de San Pedro.'], ['Helicoidal.']),
        opc('La fachada barroca de la catedral de Murcia es obra de…', ['Jaime Bort', 'Juan de Herrera', 'Bernini'], 0, ['Siglo XVIII.'], ['Jaime Bort.']),
    ],
    10: [
        rel('Une cada obra con su movimiento.', [('El juramento de los Horacios', 'Neoclasicismo'), ('La balsa de la Medusa', 'Romanticismo'), ('Entierro en Ornans', 'Realismo'), ('El 3 de mayo de 1808', 'Goya')], ['Courbet: realismo.'], ['David, Géricault, Courbet y Goya.']),
        num('Año en que Goya pinta El 3 de mayo.', 1814, ['Tras la guerra.'], ['1814.']),
        opc('El Realismo (desde 1848) quiere…', ['pintar la realidad social contemporánea', 'imitar a Grecia y Roma', 'expresar lo sublime'], 0, ['Courbet, Millet.'], ['La realidad social.']),
    ],
    11: [
        num('Año de la primera exposición impresionista.', 1874, ['Fotógrafo Nadar.'], ['1874.']),
        rel('Une cada obra con su autor.', [('Impresión, sol naciente', 'Monet'), ('Torre Eiffel', 'Eiffel (1889)'), ('Casa Batlló', 'Gaudí'), ('Palacio de Cristal (1851)', 'Paxton')], ['Modernismo: Gaudí.'], ['Monet, Eiffel, Gaudí y Paxton.']),
        vf('Postimpresionistas:', [('Cézanne', True), ('Van Gogh', True), ('Gauguin', True), ('David', False)], ['David es neoclásico.'], ['Cézanne, Van Gogh, Gauguin y Seurat.']),
    ],
    12: [
        num('Año de Las señoritas de Avignon.', 1907, ['Nace el cubismo.'], ['1907.']),
        rel('Une cada artista con su movimiento.', [('Pollock', 'expresionismo abstracto'), ('Warhol', 'pop art'), ('Dalí', 'surrealismo'), ('Gropius', 'Bauhaus')], ['Warhol: sopas Campbell.'], ['Pollock, Warhol, Dalí y Gropius.']),
        orden('Ordena las vanguardias.', ['Fauvismo (1905)', 'Cubismo (1907)', 'Dadá (1916)', 'Surrealismo (1924)'], ['Dadá durante la IGM.'], ['Fauvismo → cubismo → dadá → surrealismo.']),
    ],
}
