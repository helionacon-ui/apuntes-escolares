"""Examen tipo PAU de Dibujo Técnico II (Región de Murcia). Ejercicios y soluciones de elaboración propia,
con la estructura de la PAU de 2026 (seis ejercicios en tres bloques); NO es un examen oficial."""

TITULO = 'Examen tipo PAU de Murcia resuelto'
INTRO = 'En la convocatoria de 2026 el examen de Dibujo Técnico II de Murcia tuvo <b>seis ejercicios agrupados en tres bloques</b>: en el bloque I se elige uno de dos ejercicios, en el bloque II se hacen los dos y en el bloque III se elige uno de dos. El examen dura 90 minutos y se entrega en el papel que se reparte, con los trazados auxiliares visibles. El reparto de puntos de nuestro modelo (2,5 por ejercicio) es orientativo: comprueba las instrucciones de tu convocatoria. Las soluciones describen la construcción paso a paso y dan las medidas que deberías obtener para comprobar tu dibujo.'
AVISO = 'Los ejercicios y las soluciones son <b>de elaboración propia</b>: siguen la estructura de la PAU de Murcia de 2026 (tres bloques, seis ejercicios), pero no son un examen oficial. Los contenidos de cada bloque en el examen real pueden variar.'
VERIFICADO = ' y las medidas se han comprobado numéricamente'

FUENTES = [
    ('Examen oficial PAU 2026, junio', 'https://www.examenesdepau.com/examen/murcia-dibujo-tecnico-ebau-2026-ordinaria/knUPHZ/'),
    ('Examen oficial PAU 2026, julio', 'https://www.examenesdepau.com/examen/murcia-dibujo-tecnico-ebau-2026-extraordinaria/SXBeCp/'),
    ('Exámenes de Dibujo Técnico II de Murcia (examenesdepau.com)', 'https://www.examenesdepau.com/examenes/murcia/dibujo-tecnico/'),
    ('PAU 2026 ordinaria de Dibujo Técnico II de Murcia (examenesdepau.com)', 'https://www.examenesdepau.com/examen/murcia-dibujo-tecnico-ebau-2026-ordinaria/knUPHZ/'),
]

M1 = dict(id='modelo1', nombre='Modelo de examen', nota='Bloque I: elige un ejercicio (I-A o I-B). Bloque II: haz los dos. Bloque III: elige uno (III-A o III-B). Deja visibles las construcciones.', q=[
    dict(id='IA', pre='Bloque I · Ejercicio A', t='Tangencias por potencia (PPR)', temas='1, 2', enun=r'''<p>Dada una recta horizontal r y dos puntos A y B situados por encima de ella, de modo que la recta AB corta a r en un punto M con MA = 20 mm y MB = 45 mm, traza las circunferencias que pasan por A y B y son tangentes a r. Indica los puntos de tangencia y los centros.</p>''',
         sol=r'''<p><b>Fundamento</b>: M pertenece al eje radical (recta AB) de todas las circunferencias que pasan por A y B; su potencia respecto a la solución es MA·MB = MT².</p>
<p><b>Pasos</b>: 1) Media geométrica: sobre una recta lleva MA = 20 y a continuación MB = 45 (total 65 mm); traza la semicircunferencia de diámetro 65 mm y la perpendicular por el punto de unión: mide <b>MT = √(20·45) = 30 mm</b>. 2) Con centro M y radio 30 mm corta a r: <b>T₁</b> y <b>T₂</b>. 3) Por T₁ y T₂ traza perpendiculares a r. 4) Traza la mediatriz de AB: sus cortes con las perpendiculares son los centros <b>O₁</b> y <b>O₂</b>. 5) Dibuja las circunferencias con radios O₁T₁ y O₂T₂ y comprueba que pasan por A y B.</p>'''),
    dict(id='IB', pre='Bloque I · Ejercicio B', t='Elipse: focos y tangente', temas='5', enun=r'''<p>Una elipse tiene eje mayor AB = 100 mm y eje menor CD = 60 mm. a) Halla los focos. b) Dibuja la elipse por puntos (al menos 8 puntos además de los vértices). c) Traza la tangente y la normal en un punto P de la elipse situado a 30 mm de F₁.</p>''',
         sol=r'''<p><b>a)</b> Con centro en C y radio a = 50 mm corta al eje mayor: <b>F₁ y F₂</b>, a c = √(50² − 30²) = <b>40 mm</b> del centro O.</p>
<p><b>b)</b> Método de los radios vectores: toma puntos 1, 2, 3… entre F₁ y F₂ sobre el eje mayor; para cada uno, arcos de radio A1 desde F₁ y B1 desde F₂ (y viceversa): se cortan en cuatro puntos de la elipse. Une con plantilla o a mano alzada cuidada.</p>
<p><b>c)</b> P está a 30 mm de F₁ y, por la definición, a 100 − 30 = <b>70 mm</b> de F₂: halla P con dos arcos. La <b>tangente</b> es la bisectriz exterior del ángulo F₁PF₂ (o bisectriz del ángulo entre PF₁ y la prolongación de F₂P). La <b>normal</b> es la bisectriz interior, perpendicular a la tangente.</p>'''),
    dict(id='IIA', pre='Bloque II · Ejercicio A', t='Diédrico: verdadera magnitud', temas='6', enun=r'''<p>Representa el segmento de extremos A(0, 20, 15) y B(60, 50, 55), con coordenadas (abscisa, alejamiento, cota) en mm. Halla su verdadera magnitud y el ángulo que forma con el plano horizontal mediante un cambio de plano.</p>''',
         sol=r'''<p><b>Proyecciones</b>: A′ a 20 mm bajo la LT y A″ a 15 mm sobre ella; B′ y B″ a 60 mm a la derecha, con 50 y 55 mm.</p>
<p><b>Cambio de plano vertical</b>: traza una nueva LT₁ paralela a A′B′. Por A′ y B′ traza perpendiculares a LT₁ y lleva desde ella las cotas (15 y 55 mm): <b>A‴B‴</b> es la verdadera magnitud y su ángulo con LT₁ es el ángulo con el PH.</p>
<p><b>Comprobación</b>: A′B′ = √(60² + 30²) = √4500 ≈ 67,1 mm; diferencia de cotas 40 mm; VM = √(4500 + 1600) = √6100 ≈ <b>78,1 mm</b>; ángulo con el PH = arctan(40 / 67,1) ≈ <b>30,8°</b>.</p>'''),
    dict(id='IIB', pre='Bloque II · Ejercicio B', t='Diédrico: tetraedro apoyado en el PH', temas='8', enun=r'''<p>Dibuja en planta y alzado un tetraedro regular de arista 50 mm apoyado por una cara en el plano horizontal, con una arista de la base perpendicular a la LT. Indica la visibilidad.</p>''',
         sol=r'''<p><b>Planta</b>: triángulo equilátero de 50 mm con un lado perpendicular a la LT; el vértice superior D′ está en su centro (baricentro), unido a los tres vértices.</p>
<p><b>Altura</b>: sección principal = triángulo de lados 50, 43,3 y 43,3 mm (alturas de cara: 50·√3/2). Su altura es <b>h = 50·√(2/3) ≈ 40,8 mm</b>.</p>
<p><b>Alzado</b>: la base es un segmento sobre la LT; D″ a 40,8 mm de cota sobre la vertical de D′. Une D″ con los tres vértices. Como un lado es perpendicular a la LT, sus dos vértices coinciden en el alzado y la cara que lo contiene se ve de canto (como un segmento): el alzado es un triángulo y <b>no hay aristas ocultas</b>. La visibilidad debe razonarse igualmente.</p>'''),
    dict(id='IIIA', pre='Bloque III · Ejercicio A', t='Dibujo isométrico de una pieza', temas='10, 12', enun=r'''<p>Una pieza en L tiene 60 mm de largo, 30 mm de fondo y 40 mm de alto; su mitad derecha está rebajada hasta 20 mm de altura (es la pieza de la figura del tema 12). Dibuja su dibujo isométrico a escala 1:1, sin coeficiente de reducción, e indica tres cotas.</p>''',
         sol=r'''<p>1) Traza los ejes isométricos a 120° (x e y a 30° de la horizontal, z vertical). 2) Dibuja el <b>prisma envolvente</b> 60 × 30 × 40 con medidas reales sobre los ejes. 3) Marca sobre la arista de 60 mm el punto a 30 mm y sobre la vertical el punto a 20 mm; recorta el prisma 30 × 30 × 20 de la parte superior derecha. 4) Repasa las aristas visibles con línea gruesa y borra las auxiliares. 5) Acota 60, 40 y 20 paralelas a los ejes, con líneas auxiliares también isométricas.</p>'''),
    dict(id='IIIB', pre='Bloque III · Ejercicio B', t='Vistas y escala', temas='12', enun=r'''<p>Dibuja a escala 2:1 el alzado, la planta y el perfil izquierdo (sistema europeo) de la pieza del ejercicio anterior y acótala según la norma.</p>''',
         sol=r'''<p><b>Escala 2:1</b>: todas las medidas se duplican en el papel (60 → 120 mm, 40 → 80 mm, 30 → 60 mm), pero las <b>cotas</b> se escriben con la medida real (60, 40, 30, 20).</p>
<p><b>Vistas</b>: alzado en L (120 × 80 con escalón de 60 × 40 en el papel); planta <b>debajo</b>, rectángulo 120 × 60 con una línea en la mitad (cambio de altura); perfil izquierdo a la <b>derecha</b>, rectángulo 60 × 80 sin líneas interiores, porque la parte baja queda tapada por la alta.</p>
<p><b>Acotación</b>: 60 (largo) y 30 (escalón) en el alzado, 40 y 20 (alturas) también en el alzado, 30 (fondo) en la planta o el perfil. Ninguna repetida.</p>'''),
])

EXAMENES = [M1]
