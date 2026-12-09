from svgs import *
from ._fig import rejilla, tabla


def figs():
    cab = ['Griego', 'Romano', 'Ámbito', 'Símbolo']
    filas = [('1', ['Zeus', 'Júpiter', 'cielo, rey', 'rayo, águila']), ('2', ['Hera', 'Juno', 'matrimonio', 'pavo real']), ('3', ['Poseidón', 'Neptuno', 'mar', 'tridente']),
             ('4', ['Atenea', 'Minerva', 'sabiduría', 'lechuza, olivo']), ('5', ['Apolo', 'Apolo', 'artes, luz', 'lira, laurel']), ('6', ['Ártemis', 'Diana', 'caza', 'arco, ciervo']),
             ('7', ['Afrodita', 'Venus', 'amor', 'paloma']), ('8', ['Ares', 'Marte', 'guerra', 'lanza']), ('9', ['Hermes', 'Mercurio', 'mensajero', 'sandalias aladas']),
             ('10', ['Hefesto', 'Vulcano', 'fuego, forja', 'martillo']), ('11', ['Deméter', 'Ceres', 'cosechas', 'espiga']), ('12', ['Dioniso', 'Baco', 'teatro, vid', 'hiedra'])]
    f1 = rejilla(cab, filas, w0=30, cw=104, rh=20, size=11.5, label='Los dioses olímpicos')
    rows = [('Épica', 'Homero: Ilíada y Odisea (s. VIII a. C.)', AC), ('Didáctica', 'Hesíodo: Teogonía, Trabajos y días', C2), ('Lírica', 'Safo, Píndaro', C3),
            ('Fábula', 'Esopo (s. VI a. C.)', C4), ('Teatro', 'Esquilo, Sófocles, Eurípides; Aristófanes', C5), ('Historia y filosofía', 'Heródoto, Tucídides; Platón, Aristóteles', C6)]
    f2 = tabla(rows, x2=150, size=12, label='Géneros y autores')
    return [('Los dioses del Olimpo', f1, 'Los romanos identificaron sus dioses con los griegos; por eso un mismo mito aparece con dos nombres.'),
            ('Géneros y autores', f2, 'Casi todos los géneros literarios que usamos hoy nacieron o se definieron en Grecia.')]


T = dict(
    n=12, id='legado', titulo='Religión, mitos, literatura y legado griego', bloque='Legado y patrimonio', saberes=['D2', 'C1', 'E1'],
    objetivo='Conocer la religión y los mitos griegos, leer fragmentos traducidos de los principales géneros literarios, reconocer la presencia griega en la península ibérica y en la Región de Murcia y valorar la pervivencia del mundo griego en nuestra cultura.',
    flash=[
        'Religión politeísta: doce dioses olímpicos, héroes, sacrificios y oráculos (Delfos).',
        'Fiestas y juegos: Olimpia, Panateneas, Dionisias (origen del teatro).',
        'Literatura: épica (Homero), fábula (Esopo), lírica (Safo), teatro (Sófocles, Aristófanes).',
        'Colonias griegas en la península: Emporion (Ampurias), fundada hacia el 575 a. C.',
        'En necrópolis ibéricas de la Región de Murcia hay cerámica griega importada.',
    ],
    cero=[
        'Los griegos creían en muchos dioses con forma y defectos humanos.',
        'Sus mitos explicaban el mundo y siguen inspirando libros, series y videojuegos.',
        'Los comerciantes griegos llegaron también a nuestras costas.',
    ],
    fondo=[
        ('Religión y vida cotidiana', r'''<p>La religión griega era <b>politeísta</b> y cívica: cada pólis honraba a sus dioses con <b>sacrificios</b>, procesiones y fiestas, como las <b>Panateneas</b> en honor de Atenea en Atenas. No había un libro sagrado ni una iglesia: los mitos los contaban los poetas. Los <b>oráculos</b>, como el de Apolo en <b>Delfos</b>, daban respuestas ambiguas a quien consultaba. En la vida diaria, la <b>familia</b> (οἶκος) estaba dirigida por el padre; las mujeres atenienses vivían muy recluidas en casa; los niños de familias acomodadas iban con un <b>pedagogo</b> (esclavo que los acompañaba) a aprender letras, música y gimnasia. El <b>simposio</b> era la reunión masculina para beber, conversar y recitar poemas.</p>'''),
        ('Mitos y héroes', r'''<p>Los <b>mitos</b> explicaban el origen del mundo (Hesíodo cuenta cómo de Caos nacieron Gea y Urano, luego los Titanes y por fin Zeus y los olímpicos), los fenómenos naturales y las costumbres. Los <b>héroes</b> eran hijos de dioses y mortales que realizaban hazañas: <b>Heracles</b> y sus doce trabajos, <b>Perseo</b> y la Medusa, <b>Teseo</b> y el Minotauro, <b>Jasón</b> y el vellocino de oro, <b>Aquiles</b> y <b>Ulises</b> en la guerra de Troya. Muchos mitos castigan la <b>hybris</b> (la soberbia de quien se cree igual a los dioses), como el de Ícaro o el de Prometeo.</p>'''),
        ('Literatura griega', r'''<p>La literatura europea empieza con <b>Homero</b>: la <b>Ilíada</b> narra la cólera de Aquiles en la guerra de Troya, y la <b>Odisea</b>, el regreso de Ulises a Ítaca. <b>Hesíodo</b> escribió sobre los dioses y el trabajo del campo; <b>Safo</b> de Lesbos, poemas líricos de amor; <b>Esopo</b>, fábulas de animales con moraleja. En Atenas, durante las fiestas de Dioniso, nació el <b>teatro</b>: la <b>tragedia</b> (Esquilo, Sófocles con <i>Antígona</i> y <i>Edipo rey</i>, Eurípides con <i>Medea</i>) y la <b>comedia</b> (Aristófanes). La prosa dio la <b>historia</b> (Heródoto, Tucídides) y la <b>filosofía</b> (Platón, Aristóteles).</p>'''),
        ('Grecia en Hispania y en la Región de Murcia', r'''<p>Los griegos de Focea, desde su colonia de Massalia (Marsella), fundaron hacia el 575 a. C. <b>Emporion</b> (ἐμπόριον, «mercado»), la actual <b>Ampurias</b> en Girona, y más tarde Rhode (Roses). Sus comerciantes recorrieron la costa mediterránea e intercambiaron productos con los pueblos íberos. En la <b>Región de Murcia</b>, en necrópolis y poblados ibéricos como <b>El Cigarralejo</b> (Mula) o <b>Coimbra del Barranco Ancho</b> (Jumilla), han aparecido <b>vasos griegos</b> importados, sobre todo cerámica ática de figuras rojas, que las élites íberas usaban en banquetes y como ajuar funerario. Hoy pueden verse en museos de la Región, como el Museo de Arte Ibérico El Cigarralejo de Mula o el Museo Arqueológico de Murcia.</p>
<div class="box trap"><b>Cuidado</b> El teatro de Cartagena es romano, aunque el teatro como género y la palabra θέατρον sean griegos. Y la Qart Hadasht de Asdrúbal fue cartaginesa, no griega.</div>'''),
    ],
    reel='gri1-t12-legado', sim=('olimpo', 'Explorador del Olimpo', 'Elige un dios o un héroe: quién es, su mito principal, sus símbolos y qué palabras o expresiones de hoy vienen de él.'),
    ejemplos=[
        dict(t='Mito y palabra', enun=r'''<p>Explica el origen de las expresiones «talón de Aquiles», «caja de Pandora» y «tener pánico».</p>''',
             sol=r'''<p><b>Talón de Aquiles</b>: su madre lo bañó en la el río Estigia para hacerlo invulnerable, pero lo sujetó por el talón, su único punto débil. <b>Caja de Pandora</b>: Pandora abrió la jarra que contenía los males del mundo; dentro quedó la esperanza. <b>Pánico</b>: del dios Pan, que causaba un terror repentino.</p>'''),
        dict(t='Texto traducido', enun=r'''<p>Al comienzo de la <i>Odisea</i>, el poeta pide a la Musa que le cuente la historia del hombre de muchos recursos que anduvo errante tras destruir Troya. ¿Qué rasgos del género épico ves?</p>''',
             sol=r'''<p>La <b>invocación a la Musa</b> (el poeta se presenta como transmisor), el <b>héroe</b> definido por un epíteto («de muchos recursos», πολύτροπος, aplicado a Ulises) y el <b>tema</b> anunciado desde el principio: el viaje de regreso. Es poesía oral en hexámetros.</p>'''),
        dict(t='Patrimonio', enun=r'''<p>¿Por qué aparecen vasos griegos en tumbas ibéricas de la Región de Murcia?</p>''',
             sol=r'''<p>Por el <b>comercio</b>: los griegos vendían cerámica, aceite y vino a los íberos a cambio de metales y otros productos. Los vasos áticos eran objetos de prestigio; las familias poderosas los usaban en banquetes y los depositaban en las tumbas como ajuar.</p>'''),
    ],
    test=[
        dict(q='El equivalente romano de Atenea es…', o=[
            ('Minerva', True, 'Diosa de la sabiduría.'),
            ('Diana', False, 'Es Ártemis.'),
            ('Venus', False, 'Es Afrodita.'),
            ('Juno', False, 'Es Hera.')]),
        dict(q='El teatro griego nació en las fiestas de…', o=[
            ('Dioniso', True, 'Las Dionisias de Atenas.'),
            ('Zeus', False, 'En su honor se celebraban los Juegos Olímpicos.'),
            ('Atenea', False, 'Las Panateneas.'),
            ('Poseidón', False, 'No.')]),
        dict(q='Emporion (Ampurias) la fundaron griegos de…', o=[
            ('Focea, desde Massalia', True, 'Hacia el 575 a. C.'),
            ('Atenas', False, 'No.'),
            ('Esparta', False, 'No.'),
            ('Cartago', False, 'Cartago era fenicia.')]),
        dict(q='La hybris es…', o=[
            ('La soberbia castigada por los dioses', True, 'Ícaro, Aracne, Prometeo.'),
            ('Una fiesta', False, 'No.'),
            ('Un tipo de verso', False, 'No.'),
            ('Un oráculo', False, 'No.')]),
    ],
    trucos=['Aprende los dioses en parejas griego-romano y con un símbolo.', 'Relaciona cada mito con una palabra actual.', 'Ubica en un mapa Ampurias y los yacimientos ibéricos de Murcia.'],
    errores=['Confundir el teatro romano de Cartagena con una obra griega.', 'Mezclar los nombres griegos y romanos en un mismo texto.', 'Pensar que los mitos eran un libro sagrado.'],
    videos=[('qfEYsJILQl4', 'Visita a Emporion, la mayor ciudad griega de la península', 'Forgotten Heroes'), ('J5b7vbC7Eqg', 'De qué trata la Ilíada de Homero (resumen en 9 minutos)', 'RobbyBook')],
    mas=r'''<p>Si visitas el Museo de Arte Ibérico El Cigarralejo de Mula o el Museo Arqueológico de Murcia, busca piezas de cerámica griega: fíjate en sus formas (crátera, copa) y en las figuras rojas sobre fondo negro, y pregúntate qué historias representan.</p>''',
)
