from ej import *

E = {
    1: [
        num('Punto P a 10 cm del centro de una circunferencia de radio 6 cm. Potencia (cm²).', 64, ['Pot = d² − r².'], ['100 − 36 = 64 cm².'], u='cm²'),
        num('Con esos datos, longitud del segmento de tangente PT (cm).', 8, ['Pot = PT².'], ['√64 = 8 cm.'], u='cm'),
        opc('El eje radical de dos circunferencias es…', ['una recta perpendicular a la línea de centros', 'la línea de centros', 'una circunferencia'], 0, ['Puntos de igual potencia.'], ['Recta perpendicular a O₁O₂.']),
    ],
    2: [
        num('Problema PPR: MA = 4 y MB = 9. Distancia MT al punto de tangencia sobre r.', 6, ['MT² = MA · MB.'], ['√36 = 6.']),
        opc('En el caso PRR, el centro de la solución está…', ['en la bisectriz de las dos rectas', 'en la mediatriz de P y una recta', 'en la línea de tierra'], 0, ['Equidista de las dos rectas.'], ['En la bisectriz.']),
        opc('En toda tangencia entre circunferencias…', ['el punto de tangencia y los dos centros están alineados', 'los centros coinciden', 'los radios son iguales'], 0, ['Recta de centros.'], ['Punto de tangencia alineado con los centros.']),
    ],
    3: [
        num('Inversión de potencia k = 36. Si OP = 4, ¿OP\'?', 9, ['OP · OP\' = k.'], ['36/4 = 9.']),
        num('Radio de la circunferencia de puntos dobles para k = 49.', 7, ['r = √k.'], ['√49 = 7.']),
        opc('Una recta que no pasa por el centro de inversión se transforma en…', ['una circunferencia que pasa por el centro', 'otra recta', 'un punto'], 0, ['Propiedad clave.'], ['Circunferencia por O.']),
    ],
    4: [
        rel('Elementos que definen una homología.', [('centro O', 'los homólogos están alineados con él'), ('eje e', 'las rectas homólogas se cortan en él'), ('rectas límite', 'sus puntos van al infinito')], ['Las rectas límite son paralelas al eje.'], ['Centro, eje y rectas límite.']),
        opc('La afinidad es una homología con…', ['el centro en el infinito (impropio)', 'el eje en el infinito', 'razón 1'], 0, ['Rayos paralelos.'], ['Centro impropio.']),
        opc('La sección plana de un prisma se obtiene en verdadera magnitud con…', ['una afinidad', 'una inversión', 'una homotecia'], 0, ['La de la pirámide, con homología.'], ['Afinidad.']),
    ],
    5: [
        num('Elipse con a = 5 y b = 3. Distancia focal 2c.', 8, ['a² = b² + c².'], ['c = 4 → 2c = 8.']),
        num('Hipérbola con a = 3 y c = 5. ¿b?', 4, ['c² = a² + b².'], ['b = √(25 − 9) = 4.']),
        num('Parábola con el foco a 4 cm de la directriz. Distancia del vértice al foco (cm).', 2, ['El vértice es el punto medio.'], ['2 cm.'], u='cm'),
    ],
    6: [
        opc('Al girar un punto alrededor de un eje vertical, se mantiene…', ['su cota', 'su alejamiento', 'su proyección horizontal'], 0, ['Gira en un plano horizontal.'], ['La cota.']),
        opc('En un cambio de plano vertical se conservan…', ['las cotas', 'los alejamientos', 'las trazas'], 0, ['La proyección horizontal no cambia.'], ['Las cotas.']),
        opc('El abatimiento sirve para…', ['ver una figura plana en verdadera magnitud', 'hallar la LT', 'acotar'], 0, ['Se gira el plano hasta el horizontal.'], ['Ver la verdadera magnitud.']),
    ],
    7: [
        opc('Una recta es perpendicular a un plano si…', ['r\' ⊥ α₁ y r\'\' ⊥ α₂', 'r\' ∥ α₁', 'pasa por la LT'], 0, ['Proyecciones perpendiculares a las trazas.'], ['r\' ⊥ α₁ y r\'\' ⊥ α₂.']),
        opc('Dos planos son paralelos si…', ['sus trazas homónimas son paralelas', 'se cortan en la LT', 'tienen la misma cota'], 0, ['α₁ ∥ β₁ y α₂ ∥ β₂.'], ['Trazas homónimas paralelas.']),
        orden('Ordena la intersección recta-plano.', ['Plano proyectante auxiliar que contiene la recta', 'Intersección de ese plano con el dado', 'Corte de esa recta con la recta dada'], ['Método del plano auxiliar.'], ['Plano auxiliar → intersección de planos → punto buscado.']),
    ],
    8: [
        num('Altura de un tetraedro regular de arista 6 cm (2 decimales).', 4.9, ['h = a · √(2/3).'], ['6 · 0,8165 ≈ 4,90 cm.'], tol=0.02, u='cm'),
        num('Altura total de un octaedro de arista 5 cm con una diagonal vertical.', 7.07, ['h = a√2.'], ['5 · 1,414 ≈ 7,07 cm.'], tol=0.02, u='cm'),
        num('¿Cuántos poliedros regulares (sólidos platónicos) existen?', 5, ['Tetraedro, cubo, octaedro…'], ['5.']),
    ],
    9: [
        num('Desarrollo de un cono con r = 3 y g = 9. Ángulo del sector (°).', 120, ['θ = 360° · r/g.'], ['360 · 3/9 = 120°.'], u='°'),
        opc('La sección plana de una esfera es siempre…', ['una circunferencia', 'una elipse', 'una parábola'], 0, ['Por simetría.'], ['Una circunferencia.']),
        num('Cilindro de 40 mm de diámetro cortado por un plano oblicuo. Eje menor de la elipse (mm).', 40, ['Es el diámetro.'], ['40 mm.'], u='mm'),
    ],
    10: [
        num('En el dibujo isométrico (sin reducir), la figura sale … veces mayor que la perspectiva (2 decimales).', 1.22, ['1/0,816.'], ['≈ 1,22.'], tol=0.01),
        num('Arista de 100 mm en perspectiva isométrica reducida (mm).', 81.6, ['Coeficiente 0,816.'], ['81,6 mm.'], tol=0.1, u='mm'),
        opc('En perspectiva caballera, la cara frontal…', ['está en verdadera magnitud', 'se reduce a la mitad', 'se dibuja como elipse'], 0, ['Solo el eje y se reduce.'], ['Verdadera magnitud.']),
    ],
    11: [
        opc('Las rectas horizontales paralelas entre sí (no paralelas al cuadro) fugan…', ['a un punto de la línea de horizonte', 'al punto de vista', 'no fugan'], 0, ['Horizontales → LH.'], ['A un punto de la LH.']),
        num('¿Cuántos puntos de fuga tiene la perspectiva oblicua?', 2, ['Ninguna cara paralela al cuadro.'], ['2.']),
        opc('Las alturas se miden en verdadera magnitud…', ['en el plano del cuadro (sobre la LT)', 'en el punto de fuga', 'en la LH'], 0, ['Luego se fugan.'], ['En el plano del cuadro.']),
    ],
    12: [
        num('¿Con qué ángulo se raya el material cortado?', 45, ['Inclinación habitual.'], ['45°.'], u='°'),
        rel('Sistema europeo: posición de cada vista.', [('planta', 'debajo del alzado'), ('perfil izquierdo', 'a la derecha del alzado')], ['Primer diedro.'], ['Planta debajo; perfil izquierdo a la derecha.']),
        opc('El plano de corte se indica con…', ['línea de trazo y punto, gruesa en los extremos', 'línea continua gruesa', 'línea de puntos'], 0, ['Con flechas de sentido.'], ['Trazo y punto, gruesa en extremos.']),
    ],
}
