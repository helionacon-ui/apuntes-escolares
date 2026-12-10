from svgs import *
from ._fig import tabla


def figs():
    rows = [('Moneras', 'procariotas, unicelulares: bacterias', MU), ('Protoctistas', 'eucariotas sencillos: protozoos y algas', C3), ('Hongos', 'heterótrofos con pared de quitina: setas, mohos, levaduras', C4),
            ('Plantas', 'pluricelulares, autótrofas: musgos, helechos, plantas con semilla', C6), ('Animales', 'pluricelulares, heterótrofos, sin pared celular', C2)]
    f1 = tabla(rows, x2=120, size=12.5, label='Los cinco reinos')
    rows2 = [('Reino', 'Animales', AC), ('Filo', 'Cordados', AC), ('Clase', 'Reptiles', C2), ('Orden', 'Quelonios', C2), ('Familia', 'Testudínidos', C3), ('Género', 'Testudo', C4), ('Especie', 'Testudo graeca (tortuga mora)', C4)]
    f2 = tabla(rows2, x2=90, size=12.5, label='Categorías de clasificación')
    return [('Cinco reinos', f1, 'Los virus no se incluyen en ningún reino: no son células.'),
            ('Clasificar', f2, 'El nombre científico tiene dos palabras: género y especie, en cursiva.')]


T = dict(
    n=6, id='clasificacion', titulo='La clasificación de los seres vivos', bloque='La célula y los seres vivos', saberes=['C2', 'D4'],
    objetivo='Explicar qué es una especie y la nomenclatura binomial, ordenar las categorías taxonómicas, describir los cinco reinos y usar claves dicotómicas sencillas para identificar seres vivos.',
    flash=[
        'Especie: individuos que se reproducen entre sí con descendencia fértil.',
        'Nombre científico: Género especie (Homo sapiens), en cursiva.',
        'Reino → filo → clase → orden → familia → género → especie.',
        'Cinco reinos: moneras, protoctistas, hongos, plantas y animales.',
        'Clave dicotómica: parejas de opciones que llevan al nombre.',
    ],
    cero=[
        'Clasificar es ordenar por parecidos, como en una biblioteca.',
        'Cada ser vivo tiene un nombre válido en todo el mundo.',
        'Los científicos describen especies nuevas cada año.',
    ],
    fondo=[
        ('Especie y nombre científico', r'''<p>Una <b>especie</b> es un grupo de individuos parecidos que pueden reproducirse entre sí y tener hijos fértiles. Para evitar confusiones entre idiomas, cada especie tiene un <b>nombre científico</b> de dos palabras (nomenclatura binomial, de Linneo): el <b>género</b> con mayúscula y la <b>especie</b> en minúscula, en cursiva: <i>Testudo graeca</i> (tortuga mora), <i>Pinus halepensis</i> (pino carrasco).</p>'''),
        ('Categorías y reinos', r'''<p>Las especies se agrupan en categorías cada vez más amplias: <b>género, familia, orden, clase, filo y reino</b>. Hay cinco reinos: <b>moneras</b> (bacterias), <b>protoctistas</b> (protozoos y algas), <b>hongos</b>, <b>plantas</b> y <b>animales</b>. Hoy se usan también los tres dominios (bacterias, arqueas y eucariotas), pero los cinco reinos siguen siendo útiles.</p>'''),
        ('Claves dicotómicas', r'''<p>Una <b>clave dicotómica</b> ofrece en cada paso dos opciones opuestas («tiene plumas / no tiene plumas»). Eligiendo la que corresponde se llega al grupo o a la especie. Para que funcione, las características deben ser fáciles de observar.</p>
<div class="box"><b>Biodiversidad</b> La Región de Murcia tiene especies muy valiosas, como el fartet, un pequeño pez del Mar Menor, o la tortuga mora; ambas están protegidas.</div>'''),
    ],
    reel='bg1e-t6-clasificacion', sim=('clave', 'Clave dicotómica', 'Responde las preguntas de la clave para identificar animales de la Región de Murcia.'),
    ejemplos=[
        dict(t='Nombre', enun='Escribe bien: «homo Sapiens».',
             sol='<p>Género con mayúscula, especie en minúscula, cursiva.</p><p class="sol-ok"><i>Homo sapiens</i>.</p>'),
        dict(t='Reino', enun='¿A qué reino pertenecen: champiñón, alga verde, bacteria del yogur, pino?',
             sol='<p>Mira célula y nutrición.</p><p class="sol-ok">Hongos; protoctistas; moneras; plantas.</p>'),
        dict(t='Especie', enun='El mulo nace de yegua y burro, pero es estéril. ¿Son caballo y burro la misma especie?',
             sol='<p>Descendencia fértil.</p><p class="sol-ok">No: sus hijos no son fértiles, así que son especies distintas.</p>'),
    ],
    test=[
        dict(q='La categoría más amplia es…', o=[
            ('el reino', True, 'Agrupa filos.'),
            ('la especie', False, 'Es la más concreta.'),
            ('el género', False, 'No.'),
            ('la familia', False, 'No.')]),
        dict(q='Las setas pertenecen al reino…', o=[
            ('hongos', True, 'Heterótrofos con quitina.'),
            ('plantas', False, 'No hacen fotosíntesis.'),
            ('animales', False, 'No.'),
            ('moneras', False, 'No.')]),
        dict(q='En «Pinus halepensis», «Pinus» es…', o=[
            ('el género', True, 'Primera palabra.'),
            ('la especie', False, 'Es el nombre completo.'),
            ('la familia', False, 'No.'),
            ('el reino', False, 'No.')]),
        dict(q='Una clave dicotómica…', o=[
            ('ofrece dos opciones en cada paso', True, 'Di-cotómica: dos partes.'),
            ('ordena por tamaño', False, 'No.'),
            ('solo sirve para plantas', False, 'No.'),
            ('da el nombre al azar', False, 'No.')]),
    ],
    trucos=['Rey Felipe Come Ostras Frescas Gran Exquisitez: reino, filo, clase, orden, familia, género, especie.', 'Nombre científico: Mayúscula minúscula, cursiva.', 'Hongos no son plantas.'],
    errores=['Escribir el nombre científico sin cursiva o con dos mayúsculas.', 'Poner los hongos en las plantas.', 'Confundir clase y orden.'],
    videos=[('Hl_OgXceSFY', 'Los cinco reinos de los seres vivos y cómo se clasifican (1.º ESO)', 'Aprende: BIG BANG CAMPANO')],
    mas=r'''<p>Diseña una clave dicotómica para identificar seis objetos de tu mochila. Pásala a un compañero y comprueba si llega al objeto correcto.</p>''',
)
