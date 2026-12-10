from ej import *

E = {
    1: [
        rel('Une cada lugar geométrico.', [('mediatriz', 'puntos que equidistan de los extremos de un segmento'), ('bisectriz', 'puntos que equidistan de los lados de un ángulo'), ('circunferencia', 'puntos a igual distancia de un centro')], ['Mediatriz: segmento.'], ['Mediatriz, bisectriz y circunferencia.']),
        opc('Para construir 60° con compás…', ['trazas un arco y, con el mismo radio, lo cortas desde su extremo (triángulo equilátero)', 'divides 90° en tres', 'usas la escuadra de 45°'], 0, ['Triángulo equilátero.'], ['Mismo radio: triángulo equilátero → 60°.']),
        num('Bisectriz de un ángulo recto: ¿qué ángulo resulta?', 45, ['La mitad.'], ['90/2 = 45°.'], u='°'),
    ],
    2: [
        num('Cuarta proporcional: 2/3 = 4/x. ¿x?', 6, ['x = 3 · 4 / 2.'], ['x = 6.'], lab='x ='),
        num('Media proporcional de 4 y 9.', 6, ['x² = a · b.'], ['x = √36 = 6.']),
        num('2 cm en un plano 1:50 equivalen a… (m)', 1, ['2 · 50 = 100 cm.'], ['1 m.'], u='m'),
    ],
    3: [
        rel('Une cada punto notable con sus rectas.', [('circuncentro', 'mediatrices'), ('incentro', 'bisectrices'), ('baricentro', 'medianas'), ('ortocentro', 'alturas')], ['El incentro es centro de la inscrita.'], ['Circuncentro, incentro, baricentro y ortocentro.']),
        num('Hexágono regular inscrito en una circunferencia de radio 5 cm. Lado (cm).', 5, ['Lado del hexágono = radio.'], ['5 cm.'], u='cm'),
        num('Una mediana mide 9 cm. ¿A qué distancia del vértice está el baricentro (cm)?', 6, ['A 2/3 del vértice.'], ['9 · 2/3 = 6 cm.'], u='cm'),
    ],
    4: [
        num('Homotecia de razón 2: un lado de 3 cm pasa a medir…', 6, ['Longitudes × k.'], ['6 cm.'], u='cm'),
        opc('Una homotecia de razón −1 equivale a…', ['una simetría central', 'una traslación', 'una ampliación'], 0, ['Mismo tamaño, al otro lado de O.'], ['Simetría central.']),
        vf('¿Es una isometría (conserva forma y tamaño)?', [('traslación', True), ('giro', True), ('simetría', True), ('homotecia de razón 3', False)], ['La homotecia cambia el tamaño.'], ['Traslación, giro y simetría.']),
    ],
    5: [
        opc('La recta tangente a una circunferencia es, en el punto de tangencia…', ['perpendicular al radio', 'paralela al radio', 'secante'], 0, ['Clave de todas las tangencias.'], ['Perpendicular al radio.']),
        num('Circunferencias de radios 3 y 5 tangentes exteriores. Distancia entre centros.', 8, ['Se suman.'], ['3 + 5 = 8.']),
        num('Y si son tangentes interiores…', 2, ['Se restan.'], ['5 − 3 = 2.']),
    ],
    6: [
        num('Elipse con 2a = 10. Un punto está a 4 de un foco. ¿Distancia al otro foco?', 6, ['PF + PF\' = 2a.'], ['10 − 4 = 6.']),
        rel('¿Óvalo u ovoide?', [('dos ejes de simetría', 'óvalo'), ('un eje de simetría', 'ovoide')], ['El ovoide tiene forma de huevo.'], ['Óvalo 2 ejes; ovoide 1.']),
        opc('La hipérbola es el lugar de puntos cuya…', ['diferencia de distancias a los focos es constante', 'suma de distancias a los focos es constante', 'distancia al foco iguala a la de la directriz'], 0, ['|PF − PF\'| = 2a.'], ['Diferencia constante.']),
    ],
    7: [
        rel('Une cada recta notable.', [('horizontal', 'paralela al plano horizontal'), ('frontal', 'paralela al plano vertical'), ('vertical', 'perpendicular al plano horizontal'), ('de punta', 'perpendicular al plano vertical')], ['La de punta se ve como un punto en proyección vertical.'], ['Horizontal, frontal, vertical y de punta.']),
        opc('La línea de tierra es…', ['la intersección del plano horizontal y el vertical', 'el suelo del dibujo', 'la traza de una recta'], 0, ['LT.'], ['Intersección de PH y PV.']),
        opc('Un punto con cota 0 está…', ['en el plano horizontal', 'en el plano vertical', 'en la línea de tierra siempre'], 0, ['Cota = altura.'], ['En el PH.']),
    ],
    8: [
        opc('Una horizontal de plano tiene…', ['h₂ paralela a la LT y h₁ paralela a α₁', 'h₁ paralela a la LT', 'las dos proyecciones verticales'], 0, ['Su cota es constante.'], ['h₂ ∥ LT, h₁ ∥ α₁.']),
        opc('Para saber si un punto está en un plano…', ['compruebas que está en una recta del plano', 'miras si está en la LT', 'basta con que su cota sea positiva'], 0, ['Pertenencia.'], ['Debe estar en una recta del plano.']),
        opc('La intersección de dos planos se obtiene…', ['uniendo los puntos de corte de sus trazas homónimas', 'trazando la mediatriz', 'con la escala'], 0, ['α₁ con β₁ y α₂ con β₂.'], ['Uniendo los cortes de las trazas homónimas.']),
    ],
    9: [
        num('Arista de 50 mm en perspectiva isométrica (coeficiente 0,816). Longitud dibujada (mm).', 40.8, ['Multiplica por el coeficiente.'], ['50 · 0,816 = 40,8 mm.'], tol=0.1, u='mm'),
        num('Caballera con coeficiente ½: una profundidad de 60 mm se dibuja con…', 30, ['Solo el eje Y se reduce.'], ['60 · ½ = 30 mm.'], u='mm'),
        num('¿Qué ángulo forman entre sí los ejes de la isometría?', 120, ['360/3.'], ['120°.'], u='°'),
    ],
    10: [
        opc('La línea de horizonte se sitúa…', ['a la altura de los ojos del observador', 'en el suelo', 'en el borde superior'], 0, ['LH.'], ['A la altura de los ojos.']),
        num('¿Cuántos puntos de fuga principales tiene la perspectiva cónica frontal?', 1, ['Una cara de frente.'], ['Uno: P.']),
        opc('Los puntos de distancia son la fuga de…', ['las rectas a 45° con el cuadro (diagonales)', 'las verticales', 'las paralelas al cuadro'], 0, ['Sirven para medir profundidades.'], ['Las diagonales a 45°.']),
    ],
    11: [
        num('Lado largo de un formato A3 (mm).', 420, ['A3 = dos A4 (210 × 297).'], ['297 × 420 mm.'], u='mm'),
        num('Área del formato A0 (m²).', 1, ['Base de la serie A.'], ['1 m².'], u='m²'),
        vf('Normas de acotación:', [('medidas en milímetros sin escribir la unidad', True), ('cada medida una sola vez', True), ('repetir cotas en todas las vistas', False)], ['Claridad.'], ['mm sin unidad, sin repetir.']),
    ],
    12: [
        orden('Ordena el proceso de diseño.', ['Necesidad', 'Ideas', 'Croquis', 'Planos', 'Prototipo', 'Evaluación'], ['Del problema a la prueba.'], ['Necesidad → ideas → croquis → planos → prototipo → evaluación.']),
        rel('Operación de modelado 3D.', [('extrusión', 'desplazar un perfil en línea recta'), ('revolución', 'girar un perfil alrededor de un eje'), ('booleana', 'sumar, restar o intersecar sólidos')], ['Un jarrón: revolución.'], ['Extrusión, revolución y booleanas.']),
        rel('Programa libre.', [('LibreCAD', '2D'), ('FreeCAD', '3D')], ['Free = modelado paramétrico 3D.'], ['LibreCAD 2D; FreeCAD 3D.']),
    ],
}
