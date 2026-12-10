from svgs import *
from ._fig import tabla


def figs():
    rows = [('Dónde', 'entre los ríos Tigris y Éufrates (actual Irak)', AC), ('Ciudades-estado', 'Ur, Uruk, Lagash (Sumer)', C2), ('Imperios', 'acadio, babilónico, asirio', C3),
            ('Escritura', 'cuneiforme, en tablillas de barro (h. 3200 a. C.)', C4), ('Leyes', 'Código de Hammurabi (h. 1750 a. C.)', C5), ('Arte', 'zigurats de adobe', C6)]
    f1 = tabla(rows, x2=120, size=12, label='Mesopotamia')
    rows2 = [('Río', 'Nilo: crecidas que fertilizan la tierra', AC), ('Faraón', 'rey-dios con poder absoluto', C4), ('Sociedad', 'faraón, sacerdotes, escribas, campesinos, esclavos', C2),
             ('Escritura', 'jeroglífica', C3), ('Religión', 'politeísta; vida tras la muerte, momias', C5), ('Arte', 'pirámides de Guiza, templos, esculturas', C6)]
    f2 = tabla(rows2, x2=110, size=12, label='Egipto')
    return [('Mesopotamia', f1, 'Mesopotamia significa «tierra entre ríos».'),
            ('Egipto', f2, 'Egipto es «un don del Nilo».')]


T = dict(
    n=8, id='mesopotamia-egipto', titulo='Las primeras civilizaciones: Mesopotamia y Egipto', bloque='Sociedades y territorios: la Antigüedad', saberes=['B2', 'A1'],
    objetivo='Explicar por qué las primeras civilizaciones surgieron junto a grandes ríos, describir la organización política, social, económica y religiosa de Mesopotamia y Egipto, y valorar su legado (escritura, leyes, arte y ciencia).',
    flash=[
        'Civilizaciones fluviales: Tigris, Éufrates y Nilo.',
        'La escritura (h. 3200 a. C.) inicia la Historia.',
        'Mesopotamia: ciudades-estado, cuneiforme, Hammurabi.',
        'Egipto: faraón, jeroglíficos, pirámides, momias.',
        'Sociedades jerárquicas y politeístas.',
    ],
    cero=[
        'Junto a los ríos había agua para regar y tierra fértil.',
        'Con excedentes aparecieron ciudades, reyes y escribas.',
        'Muchas cosas que usamos (calendario, escritura) vienen de aquí.',
    ],
    fondo=[
        ('Mesopotamia', r'''<p>Entre el <b>Tigris</b> y el <b>Éufrates</b> surgieron las primeras <b>ciudades-estado</b> sumerias (Ur, Uruk), gobernadas por reyes-sacerdotes. Luego se formaron imperios (acadio, babilónico, asirio). Inventaron la <b>escritura cuneiforme</b>, en tablillas de barro, y aportaron la rueda, el sistema sexagesimal (60 minutos) y el <b>Código de Hammurabi</b>, una de las primeras recopilaciones de leyes escritas. Sus templos eran <b>zigurats</b>.</p>'''),
        ('Egipto', r'''<p>La civilización egipcia se desarrolló a lo largo del <b>Nilo</b>, cuyas crecidas anuales dejaban limo fértil. Hacia el 3100 a. C. se unificó bajo un <b>faraón</b>, considerado un dios. La sociedad era una pirámide: faraón, nobles y sacerdotes, escribas, artesanos y campesinos, y esclavos. Usaban la escritura <b>jeroglífica</b> y el papiro.</p>'''),
        ('Religión y arte', r'''<p>Los egipcios creían en muchos dioses (Ra, Osiris, Isis) y en la <b>vida tras la muerte</b>; por eso momificaban los cuerpos y construían tumbas: <b>pirámides</b> (Keops, en Guiza, hacia 2560 a. C.), mastabas e hipogeos. El arte seguía normas fijas: figuras de perfil con el ojo y los hombros de frente, y tamaño según la importancia.</p>
<div class="box trap"><b>Cuidado</b> Las pirámides las construyeron sobre todo trabajadores organizados y pagados con alimentos, no solo esclavos.</div>'''),
    ],
    reel='gh1e-t8-egipto', sim=('antiguos', '¿Mesopotamia o Egipto?', 'Lee la pista y decide a qué civilización corresponde.'),
    ejemplos=[
        dict(t='Ríos', enun='¿Por qué las primeras civilizaciones nacieron junto a ríos?',
             sol='<p>Agua y tierra fértil.</p><p class="sol-ok">Porque daban agua para regar, tierras fértiles y una vía de comunicación; así había excedentes para alimentar ciudades.</p>'),
        dict(t='Hammurabi', enun='¿Qué es el Código de Hammurabi y por qué es importante?',
             sol='<p>Leyes escritas.</p><p class="sol-ok">Un conjunto de leyes grabadas en piedra en Babilonia; al estar escritas, todos podían conocer las normas y los castigos.</p>'),
        dict(t='Momias', enun='¿Por qué momificaban los egipcios a sus muertos?',
             sol='<p>Creencias religiosas.</p><p class="sol-ok">Porque creían que el cuerpo debía conservarse para que el alma viviera en el más allá.</p>'),
    ],
    test=[
        dict(q='La escritura cuneiforme es de…', o=[
            ('Mesopotamia', True, 'Tablillas de barro.'),
            ('Egipto', False, 'Jeroglífica.'),
            ('Grecia', False, 'Alfabeto griego.'),
            ('Roma', False, 'Latín.')]),
        dict(q='El faraón era…', o=[
            ('el rey de Egipto, considerado un dios', True, 'Poder absoluto.'),
            ('un sacerdote de Ur', False, 'No.'),
            ('un escriba', False, 'No.'),
            ('un dios mesopotámico', False, 'No.')]),
        dict(q='Las pirámides eran…', o=[
            ('tumbas de faraones', True, 'Para la vida eterna.'),
            ('palacios', False, 'No.'),
            ('templos mesopotámicos', False, 'Eso son zigurats.'),
            ('graneros', False, 'No.')]),
        dict(q='La Historia comienza con…', o=[
            ('la escritura', True, 'Hacia el 3200 a. C.'),
            ('la agricultura', False, 'Neolítico.'),
            ('el fuego', False, 'Paleolítico.'),
            ('la rueda', False, 'No.')]),
    ],
    trucos=['Meso-potamia = entre ríos.', 'Cuña (cuneiforme) en barro; jeroglífico en papiro.', 'Nilo = vida de Egipto.'],
    errores=['Confundir zigurat y pirámide.', 'Pensar que solo esclavos hicieron las pirámides.', 'Situar Mesopotamia en Egipto.'],
    videos=[('mu84m6iy_z0', 'Mesopotamia y Egipto (1.º ESO)', 'leccionesdehistoria')],
    mas=r'''<p>Escribe tu nombre con un alfabeto jeroglífico simplificado (búscalo en una web educativa) y explica por qué los jeroglíficos no son un alfabeto como el nuestro.</p>''',
)
