from ej import *

E = {
    1: [
        rel('Une cada línea con lo que transmite.', [('horizontal', 'calma'), ('vertical', 'fuerza, estabilidad'), ('diagonal', 'movimiento')], ['Piensa en un horizonte, un árbol y un tobogán.'], ['Horizontal: calma.', 'Vertical: fuerza.', 'Diagonal: movimiento.']),
        opc('Con la regla de los tercios, el motivo principal se coloca…', ['en los cruces de las líneas que dividen en tercios', 'siempre en el centro', 'en una esquina'], 0, ['Cuadrícula de 3 × 3.'], ['En los puntos fuertes de la cuadrícula.']),
        opc('Un equilibrio asimétrico resulta…', ['dinámico', 'estático', 'aburrido siempre'], 0, ['Las mitades no son iguales.'], ['Dinámico.']),
    ],
    2: [
        rel('¿Síntesis aditiva o sustractiva?', [('pantalla del móvil (RGB)', 'aditiva'), ('pintura y tinta de impresora (CMY)', 'sustractiva')], ['Aditiva: luz.'], ['Luz: aditiva; pigmento: sustractiva.']),
        rel('Une cada color con su complementario.', [('rojo', 'verde'), ('azul', 'naranja'), ('amarillo', 'violeta')], ['Opuestos en el círculo.'], ['Rojo-verde, azul-naranja, amarillo-violeta.']),
        opc('Un color «apagado», mezclado con gris, tiene baja…', ['saturación', 'luminosidad', 'tonalidad'], 0, ['Pureza del color.'], ['Saturación.']),
    ],
    3: [
        rel('¿Seca o húmeda?', [('carboncillo', 'seca'), ('acrílico', 'húmeda'), ('pastel', 'seca'), ('óleo', 'húmeda')], ['Húmeda: lleva un medio líquido.'], ['Carboncillo y pastel: secas.', 'Acrílico y óleo: húmedas.']),
        opc('¿Qué técnica es transparente?', ['acuarela', 'témpera', 'acrílico opaco'], 0, ['Se ve el papel.'], ['Acuarela.']),
        opc('Para acuarela conviene un papel…', ['de gramaje alto', 'de periódico', 'de folio fino'], 0, ['Absorbe mucha agua.'], ['Gramaje alto para que no se ondule.']),
    ],
    4: [
        opc('En una estampa numerada <b>3/20</b>…', ['es la copia 3 de una tirada de 20', 'hay 3 colores', 'mide 3 × 20 cm'], 0, ['Tirada numerada.'], ['Copia 3 de 20.']),
        rel('Une cada técnica de estampación.', [('linóleo', 'relieve'), ('aguafuerte en metal', 'hueco'), ('serigrafía', 'permeable')], ['En hueco la tinta queda en los surcos.'], ['Linóleo: relieve.', 'Metal: hueco.', 'Serigrafía: permeable.']),
        opc('Si quieres que una palabra se lea bien en la estampa, en la matriz la escribes…', ['al revés (en espejo)', 'normal', 'en vertical'], 0, ['La estampa sale invertida.'], ['En espejo.']),
    ],
    5: [
        rel('Une cada zona del claroscuro.', [('sombra arrojada', 'la que el objeto proyecta en el suelo'), ('sombra propia', 'la zona del objeto sin luz'), ('luz reflejada', 'claridad que rebota en la zona de sombra')], ['La arrojada cae fuera del objeto.'], ['Arrojada, propia y reflejada.']),
        rel('Une cada procedimiento escultórico.', [('modelado', 'añadir material'), ('talla', 'quitar material'), ('construcción', 'unir piezas')], ['Barro: modelado.'], ['Modelado, talla, construcción.']),
        opc('Salzillo fue un escultor…', ['barroco murciano del siglo XVIII', 'renacentista italiano', 'contemporáneo'], 0, ['Imaginería.'], ['Barroco, siglo XVIII.']),
    ],
    6: [
        num('Si una cabeza mide <b>22 cm</b> y el canon es de <b>8 cabezas</b>, ¿altura de la figura?', 176, ['Multiplica.'], ['22 · 8 = 176 cm.'], u='cm'),
        opc('En el rostro, los ojos están…', ['a la mitad de la altura de la cabeza', 'arriba del todo', 'en el tercio inferior'], 0, ['Error típico: ponerlos muy arriba.'], ['A la mitad.']),
        rel('Une cada canon con su autor.', [('7 cabezas', 'Policleto'), ('8 cabezas', 'Lisipo')], ['Lisipo alargó la figura.'], ['Policleto 7, Lisipo 8.']),
    ],
    7: [
        rel('Une cada perspectiva.', [('cónica frontal', '1 punto de fuga'), ('cónica oblicua', '2 puntos de fuga'), ('isométrica', 'sin puntos de fuga')], ['Frontal: una cara de frente.'], ['Frontal: 1; oblicua: 2; isométrica: ninguno.']),
        opc('La línea de horizonte está…', ['a la altura de los ojos del observador', 'siempre arriba del papel', 'en el suelo'], 0, ['Depende de dónde miras.'], ['A la altura de los ojos.']),
        opc('En la perspectiva aérea, lo lejano se pinta…', ['más claro y azulado', 'más oscuro y nítido', 'más grande'], 0, ['Por el aire entre medias.'], ['Más claro, azulado y difuso.']),
    ],
    8: [
        opc('Para congelar a un atleta saltando usas una velocidad de obturación…', ['rápida (1/1000 s)', 'lenta (1 s)', 'da igual'], 0, ['Congelar = poco tiempo de exposición.'], ['Rápida.']),
        opc('Un diafragma muy abierto (f/2) da…', ['más luz y menos profundidad de campo', 'menos luz y todo nítido', 'nada'], 0, ['Fondo desenfocado.'], ['Más luz y fondo desenfocado.']),
        opc('Subir mucho el ISO produce…', ['ruido (grano)', 'colores más vivos siempre', 'menos luz'], 0, ['Más sensibilidad.'], ['Ruido digital.']),
    ],
    9: [
        num('Una imagen de <b>4 000 × 3 000 píxeles</b>. ¿Cuántos megapíxeles?', 12, ['Ancho × alto / 1 000 000.'], ['12 000 000 / 1 000 000 = 12 Mpx.'], u='Mpx'),
        num('¿A qué tamaño máximo (cm de ancho) se imprime con calidad una imagen de <b>1 200 px</b> de ancho a <b>300 ppp</b>? (1 pulgada = 2,54 cm)', 10.16, ['Píxeles / ppp = pulgadas.'], ['1 200 / 300 = 4 pulgadas.', '4 · 2,54 = 10,16 cm.'], tol=0.05, u='cm'),
        rel('Une cada formato.', [('JPG', 'fotos, con pérdida'), ('PNG', 'sin pérdida, con transparencia'), ('SVG', 'vectorial')], ['SVG se escala sin perder calidad.'], ['JPG, PNG y SVG.']),
    ],
    10: [
        orden('Ordena los planos de más abierto a más cerrado.', ['gran plano general', 'plano general', 'plano americano', 'plano medio', 'primer plano', 'plano detalle'], ['El americano corta por las rodillas.'], ['GPG → PG → americano → medio → primer plano → detalle.']),
        rel('Une cada movimiento de cámara.', [('panorámica', 'la cámara gira sobre su eje'), ('travelling', 'la cámara se desplaza'), ('zoom', 'cambia la distancia focal sin moverse')], ['El travelling usa raíles.'], ['Panorámica, travelling y zoom.']),
        opc('El raccord es…', ['la continuidad entre planos', 'un tipo de plano', 'la banda sonora'], 0, ['Errores de raccord: un vaso que cambia de mano.'], ['Continuidad.']),
    ],
    11: [
        num('Una animación de <b>5 s</b> a <b>12 dibujos por segundo</b>. ¿Cuántos dibujos?', 60, ['Multiplica.'], ['5 · 12 = 60 dibujos.']),
        rel('Une cada principio de la animación.', [('estirar y encoger', 'da sensación de peso y elasticidad'), ('anticipación', 'un gesto previo antes de la acción'), ('exageración', 'remarcar la acción para que se entienda')], ['Antes de saltar, el personaje se agacha.'], ['Estirar y encoger, anticipación, exageración.']),
        opc('Los dibujos entre dos fotogramas clave se llaman…', ['intercalados', 'storyboards', 'planos'], 0, ['In-betweens.'], ['Intercalados.']),
    ],
    12: [
        orden('Ordena el proyecto artístico.', ['Idea', 'Investigación', 'Planificación', 'Producción', 'Exposición'], ['Exponer va al final.'], ['Idea, investigación, planificación, producción, exposición.']),
        rel('Une cada lenguaje actual.', [('performance', 'acción en directo del artista'), ('instalación', 'obra que ocupa un espacio'), ('arte urbano', 'obras en la calle')], ['Performance = actuar.'], ['Performance, instalación y arte urbano.']),
        opc('Inspirarte en otra obra…', ['está bien si citas tus referentes y no copias', 'permite copiarla entera', 'está prohibido'], 0, ['Autoría.'], ['Inspirarse sí, copiar no.']),
    ],
}
