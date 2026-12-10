from ej import *

E = {
    1: [
        orden('Ordena los pasos de un pequeño científico.', ['Observo', 'Me pregunto por qué', 'Pienso qué pasará', 'Lo pruebo', 'Cuento lo que ha pasado'],
              ['Primero se mira con atención.'], ['Observar, preguntar, imaginar, probar y contar.']),
        rel('Une cada sentido con lo que descubre.', [('vista', 'los colores'), ('oído', 'los sonidos'), ('olfato', 'los olores'), ('tacto', 'si es suave o rugoso')],
            ['Piensa en qué parte del cuerpo usas.'], ['Con la vista vemos colores.', 'Con el oído, sonidos.', 'Con el olfato, olores.', 'Con el tacto, si algo es suave.']),
        opc('Metemos una piedra en un vaso de agua. Antes de probar, ¿qué hacemos?', ['Pensar qué pasará', 'Tirar el agua', 'Nada'], 0,
            ['Los científicos imaginan antes de probar.'], ['Primero pensamos: ¿flotará o se hundirá?', 'Luego lo probamos (¡se hunde!).']),
    ],
    2: [
        vf('¿Es un ser vivo?', [('Un árbol', True), ('Una piedra', False), ('Un perro', True), ('Una seta', True), ('Un balón', False)],
           ['Los seres vivos nacen, crecen, se alimentan y mueren.'], ['Árbol, perro y seta (un hongo) están vivos.', 'La piedra y el balón no nacen ni crecen.']),
        vf('Todos los seres vivos…', [('nacen', True), ('crecen', True), ('se alimentan', True), ('hablan', False)],
           ['¿Habla una planta?'], ['Nacen, crecen, se alimentan, tienen hijos y mueren.', 'Hablar solo lo hacemos las personas.']),
        opc('¿Qué necesita una planta para alimentarse?', ['Agua y luz', 'Chucherías', 'Nada'], 0, ['Piensa en lo que haces al regar.'], ['Las plantas usan agua, luz y aire para fabricar su alimento.']),
    ],
    3: [
        rel('Une cada animal con cómo se mueve.', [('pájaro', 'vuela'), ('pez', 'nada'), ('serpiente', 'repta'), ('caballo', 'anda y corre')],
            ['Piensa dónde vive cada uno.'], ['El pájaro vuela.', 'El pez nada.', 'La serpiente repta.', 'El caballo anda y corre.']),
        opc('La vaca come hierba. Es…', ['herbívora', 'carnívora', 'omnívora'], 0, ['Herbívoro viene de «hierba».'], ['Solo come plantas: herbívora.']),
        opc('¿Cuál es un animal <b>doméstico</b>?', ['el gato', 'el lobo', 'el águila'], 0, ['Doméstico: vive con las personas.'], ['El gato vive en casa con nosotros.']),
    ],
    4: [
        rel('Une cada parte de la planta con lo que hace.', [('raíz', 'toma agua de la tierra'), ('tallo', 'sujeta la planta'), ('hojas', 'fabrican el alimento con la luz'), ('flor', 'da el fruto y las semillas')],
            ['La raíz está bajo tierra.'], ['Raíz: toma agua.', 'Tallo: sujeta.', 'Hojas: fabrican alimento.', 'Flor: da fruto y semillas.']),
        opc('Una planta nace de…', ['una semilla', 'una piedra', 'un huevo'], 0, ['Se planta en la tierra.'], ['Las plantas nacen de semillas.']),
        opc('Una planta con un tronco grueso y alto es…', ['un árbol', 'una hierba', 'un arbusto'], 0, ['Piensa en un pino.'], ['Tronco alto y grueso: árbol.']),
    ],
    5: [
        rel('Une cada sentido con su órgano.', [('vista', 'ojos'), ('oído', 'orejas'), ('olfato', 'nariz'), ('gusto', 'lengua'), ('tacto', 'piel')],
            ['¿Con qué hueles? ¿Con qué saboreas?'], ['Vista: ojos.', 'Oído: orejas.', 'Olfato: nariz.', 'Gusto: lengua.', 'Tacto: piel.']),
        num('¿Cuántos sentidos tenemos?', 5, ['Cuéntalos: vista, oído…'], ['Vista, oído, olfato, gusto y tacto: 5.']),
        opc('El cuerpo tiene cabeza, tronco y…', ['extremidades', 'ruedas', 'raíces'], 0, ['Brazos y piernas.'], ['Brazos y piernas son las extremidades.']),
    ],
    6: [
        vf('¿Es un hábito sano?', [('Beber agua', True), ('Comer chucherías cada día', False), ('Lavarse los dientes', True), ('Dormir poco', False)],
           ['Piensa en lo que te ayuda a crecer.'], ['Agua y dientes limpios: sano.', 'Chucherías solo de vez en cuando.', 'Hay que dormir bastante.']),
        opc('¿Qué merienda es más sana?', ['Una fruta', 'Una bolsa de gominolas', 'Un refresco'], 0, ['¿Cuál tiene menos azúcar?'], ['La fruta es sana; las gominolas y los refrescos, solo a veces.']),
        opc('¿Cuándo nos lavamos las manos?', ['Antes de comer', 'Solo en verano', 'Nunca'], 0, ['Para no tragar microbios.'], ['Antes de comer y después de ir al baño.']),
    ],
    7: [
        rel('Une cada objeto con su material.', [('mesa', 'madera'), ('botella transparente', 'vidrio'), ('lata', 'metal'), ('jersey', 'lana')],
            ['Piensa de dónde sale cada material.'], ['La mesa: madera.', 'La botella transparente: vidrio.', 'La lata: metal.', 'El jersey: lana.']),
        rel('Une cada residuo con su contenedor.', [('botella de plástico', 'amarillo'), ('periódico', 'azul'), ('tarro de vidrio', 'verde')],
            ['Azul para papel, verde para vidrio.'], ['Plásticos y latas: amarillo.', 'Papel: azul.', 'Vidrio: verde.']),
        opc('El hielo es agua en estado…', ['sólido', 'líquido', 'gas'], 0, ['El hielo es duro.'], ['Hielo: sólido. Agua del grifo: líquido. Vapor: gas.']),
    ],
    8: [
        opc('¿Qué atrae un imán?', ['un clip de hierro', 'un papel', 'una goma'], 0, ['Los imanes atraen el hierro.'], ['El clip es de hierro: lo atrae.']),
        vf('Seguridad con las máquinas.', [('Los enchufes no se tocan.', True), ('Uso la tablet sola, todo el día.', False), ('Pido ayuda a un adulto.', True)],
           ['Las pantallas, con un adulto.'], ['No tocamos enchufes.', 'Las pantallas, poco rato y con un adulto.']),
        opc('¿Qué máquina funciona con nuestra fuerza?', ['la bicicleta', 'la lavadora', 'la nevera'], 0, ['¿Cuál no se enchufa?'], ['La bici se mueve con nuestras piernas.']),
    ],
    9: [
        orden('El robot está en la casilla 1 y la meta está 2 casillas delante y luego a la derecha. Ordena el programa.', ['Avanza', 'Avanza', 'Gira a la derecha', 'Avanza'],
              ['Primero tiene que llegar delante.'], ['Avanza 2 veces.', 'Gira a la derecha.', 'Avanza hasta la meta.']),
        opc('Un programa es…', ['una lista de órdenes en orden', 'un dibujo', 'una canción'], 0, ['El robot hace lo que le dices.'], ['Un programa es una lista de órdenes; el orden importa.']),
        opc('El robot no llega a la meta. ¿Qué hacemos?', ['Buscar el error y probar otra vez', 'Tirar el robot', 'Rendirnos'], 0, ['Los programadores buscan errores.'], ['Revisamos las órdenes, arreglamos el error y probamos.']),
    ],
    10: [
        rel('¿Qué vemos en el cielo?', [('de día', 'el sol'), ('de noche', 'la luna y las estrellas')], ['¿Cuándo hay luz?'], ['De día, el sol.', 'De noche, la luna y las estrellas.']),
        vf('Sobre la Tierra…', [('La Tierra es redonda.', True), ('La Tierra está quieta.', False), ('El sol nos da luz y calor.', True)],
           ['La Tierra gira y por eso hay día y noche.'], ['La Tierra es redonda y gira.', 'El sol da luz y calor.']),
        opc('Hace un día lluvioso. ¿Qué te llevas?', ['un paraguas', 'gafas de sol', 'un bañador'], 0, ['Lluvia = agua del cielo.'], ['Con lluvia, paraguas o chubasquero.']),
    ],
    11: [
        rel('Une cada oficio con lo que hace.', [('médica', 'cura a las personas'), ('panadero', 'hace el pan'), ('bombera', 'apaga fuegos'), ('maestro', 'enseña')],
            ['Todos los oficios son importantes.'], ['Médica: cura.', 'Panadero: hace pan.', 'Bombera: apaga fuegos.', 'Maestro: enseña.']),
        opc('El semáforo de peatones está en <b>rojo</b>. ¿Qué haces?', ['Me paro', 'Cruzo corriendo', 'Cruzo despacio'], 0, ['Rojo: paro.'], ['En rojo esperamos; cruzamos en verde mirando a los dos lados.']),
        opc('¿Dónde tiramos un papel en la calle?', ['en la papelera', 'al suelo', 'en un jardín'], 0, ['Cuidamos la calle.'], ['A la papelera: así la calle está limpia.']),
    ],
    12: [
        orden('Ordena las etapas de la vida.', ['bebé', 'niño', 'adulto', 'persona mayor'], ['Primero somos muy pequeños.'], ['Bebé, niño, adulto y persona mayor.']),
        rel('Une cada palabra con su día.', [('ayer', 'el día que ya pasó'), ('hoy', 'este día'), ('mañana', 'el día que vendrá')],
            ['Hoy es ahora.'], ['Ayer ya pasó, hoy es ahora, mañana vendrá.']),
        opc('¿Cómo podemos saber cómo era la vida antes?', ['Mirando fotos y preguntando a los abuelos', 'Mirando el móvil nuevo', 'No se puede saber'], 0,
            ['¿Quién vivió hace muchos años?'], ['Las fotos antiguas y los abuelos nos cuentan cómo era antes.']),
    ],
}
