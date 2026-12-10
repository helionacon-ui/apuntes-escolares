from svgs import *
from ._fig import tabla


def figs():
    rows = [('Longitud', 'metro (m)', AC), ('Masa', 'kilogramo (kg)', C2), ('Tiempo', 'segundo (s)', C3), ('Temperatura', 'kelvin (K)', C4),
            ('Intensidad de corriente', 'amperio (A)', C5), ('Cantidad de sustancia', 'mol', C6), ('Derivadas', 'velocidad m/s, densidad kg/m³, superficie m²', MU)]
    f1 = tabla(rows, x2=185, size=12.5, label='Magnitudes del Sistema Internacional')
    rows2 = [('kilo (k)', '10³', AC), ('hecto (h)', '10²', C2), ('deca (da)', '10', C3), ('deci (d)', '10⁻¹', C4), ('centi (c)', '10⁻²', C5), ('mili (m)', '10⁻³', C6), ('micro (µ)', '10⁻⁶', MU)]
    f2 = tabla(rows2, x2=120, size=13, label='Prefijos del SI')
    return [('Magnitudes y unidades', f1, 'Una magnitud es todo lo que se puede medir; el SI fija una unidad para cada una.'),
            ('Múltiplos y submúltiplos', f2, 'Los factores de conversión permiten cambiar de unidad sin equivocarse.')]


T = dict(
    n=1, id='metodo', titulo='La ciencia y la medida', bloque='Destrezas científicas', saberes=['A1'],
    objetivo='Aplicar las etapas del método científico, usar el Sistema Internacional de unidades, cambiar de unidad con factores de conversión, expresar medidas con su error y trabajar con seguridad en el laboratorio.',
    flash=[
        'Método científico: observación, pregunta, hipótesis, experimento, análisis y conclusión.',
        'SI: metro, kilogramo, segundo, kelvin, amperio, mol y candela.',
        'Factor de conversión: fracción igual a 1 (1 km / 1000 m).',
        'Error absoluto = |valor medido − valor verdadero|; error relativo = absoluto / verdadero.',
        'Pictogramas de seguridad: inflamable, corrosivo, tóxico, peligroso para el medio ambiente…',
    ],
    cero=[
        'Medir es comparar con una unidad: decir «mide 3» no sirve, hay que decir «3 metros».',
        'Ninguna medida es perfecta: siempre tiene un pequeño error.',
        'Repetir la medida varias veces y hacer la media reduce el error.',
    ],
    fondo=[
        ('El método científico', r'''<p>Se observa un fenómeno y se plantea una <b>pregunta</b> («¿por qué el agua del Mar Menor es más salada que la del Mediterráneo?»). Se propone una <b>hipótesis</b> que se pueda comprobar, se diseña un <b>experimento</b> controlando variables (independiente, dependiente y controladas), se recogen y representan los <b>datos</b>, y se extraen <b>conclusiones</b> que se comunican. Si la hipótesis no se cumple, se formula otra.</p>'''),
        ('Cambiar de unidad', r'''<p>Se multiplica por fracciones que valen 1: \(72\ \frac{\text{km}}{\text{h}}\cdot\frac{1000\ \text{m}}{1\ \text{km}}\cdot\frac{1\ \text{h}}{3600\ \text{s}}=20\ \frac{\text{m}}{\text{s}}\). Para áreas y volúmenes, el factor se eleva: \(1\ \text{m}^2=10^4\ \text{cm}^2\), \(1\ \text{m}^3=10^6\ \text{cm}^3\). Recuerda \(1\ \text{L}=1\ \text{dm}^3\) y \(1\ \text{mL}=1\ \text{cm}^3\).</p>'''),
        ('Medir bien y con seguridad', r'''<p>La <b>sensibilidad</b> de un instrumento es la menor variación que detecta (1 mm en una regla). Una medida se da con las cifras que el instrumento permite: 12,3 cm, no 12,3456 cm. Se mide varias veces y se toma la <b>media</b>. En el laboratorio: gafas y bata, pelo recogido, no comer ni oler directamente, leer las etiquetas con sus <b>pictogramas</b> y desechar los residuos donde indique el profesor.</p>
<div class="box trap"><b>Cuidado</b> Una medida muy precisa (muchas cifras iguales) puede ser poco exacta si el instrumento está mal calibrado.</div>'''),
    ],
    reel='fq3-t1-metodo', sim=('medida', 'Mide y calcula el error', 'Repite una medida varias veces: verás el valor medio, el error absoluto y relativo, y cómo mejora la precisión con más medidas.'),
    ejemplos=[
        dict(t='Conversión', enun='La autovía de Murcia a Cartagena tiene un límite de 120 km/h. Exprésalo en m/s.',
             sol=r'''<p>\(120\cdot\frac{1000}{3600}\).</p><p class="sol-ok">≈ 33,3 m/s.</p>'''),
        dict(t='Error', enun='Medimos un folio de 29,7 cm y obtenemos 29,5 cm. Calcula el error absoluto y el relativo.',
             sol=r'''<p>\(E_a=|29,5-29,7|=0,2\) cm; \(E_r=\frac{0,2}{29,7}\).</p><p class="sol-ok">0,2 cm y ≈ 0,7 %.</p>'''),
        dict(t='Variables', enun='Queremos saber si la temperatura del agua influye en lo rápido que se disuelve el azúcar. Indica las variables.',
             sol='<p>Lo que cambiamos, lo que medimos y lo que dejamos igual.</p><p class="sol-ok">Independiente: temperatura. Dependiente: tiempo de disolución. Controladas: cantidad de agua y de azúcar, tipo de azúcar, forma de remover.</p>'),
    ],
    test=[
        dict(q='La unidad de masa del SI es…', o=[
            ('el kilogramo', True, 'Es la única unidad base con prefijo.'),
            ('el gramo', False, 'Es un submúltiplo.'),
            ('el newton', False, 'Es unidad de fuerza.'),
            ('el litro', False, 'Es de volumen.')]),
        dict(q='2,5 L en cm³ son…', o=[
            ('2500 cm³', True, '1 L = 1000 cm³.'),
            ('250 cm³', False, 'Faltan ceros.'),
            ('25 cm³', False, 'No.'),
            ('0,0025 cm³', False, 'Al revés.')]),
        dict(q='Una hipótesis debe ser…', o=[
            ('comprobable con experimentos', True, 'Si no, no es científica.'),
            ('siempre verdadera', False, 'Puede resultar falsa.'),
            ('una opinión', False, 'No.'),
            ('la conclusión', False, 'Va antes del experimento.')]),
        dict(q='El error relativo sirve para…', o=[
            ('comparar la calidad de distintas medidas', True, 'Se expresa en %.'),
            ('saber la unidad', False, 'No.'),
            ('calcular la media', False, 'No.'),
            ('nada', False, 'Es muy útil.')]),
    ],
    trucos=['Escribe siempre la unidad junto al número.', 'En los factores de conversión, la unidad que quieres quitar va abajo.', 'Varias medidas y la media.'],
    errores=['Olvidar elevar el factor en áreas y volúmenes.', 'Dar más cifras de las que mide el instrumento.', 'Confundir precisión y exactitud.'],
    videos=[('izgjyraaYSA', 'Cambio de unidades al Sistema Internacional (2.º ESO)', 'Pascal uni Formación')],
    mas=r'''<p>Mide diez veces con un cronómetro el tiempo que tarda una pelota en caer desde la mesa. Calcula la media, el error de cada medida y comenta qué causa la dispersión.</p>''',
)
