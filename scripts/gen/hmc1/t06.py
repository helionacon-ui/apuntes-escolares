from svgs import *
from ._fig import tabla


def figs():
    rows = [('Económicas', 'materias primas, mercados, inversiones', AC), ('Demográficas', 'emigración de población sobrante', C2), ('Políticas', 'prestigio, bases navales', C3),
            ('Ideológicas', 'racismo, «misión civilizadora»', C5), ('Científicas', 'exploraciones, sociedades geográficas', C6)]
    f1 = tabla(rows, x2=140, size=13, label='Causas del imperialismo')
    rows = [('Reino Unido', 'India, Egipto, Sudáfrica', C4), ('Francia', 'Argelia, Indochina, África occidental', AC), ('Alemania', 'Camerún, Tanganica', C3),
            ('Bélgica', 'Congo (Leopoldo II)', C5), ('EE. UU. y Japón', 'Filipinas, Corea', C2)]
    f2 = tabla(rows, x2=140, size=13, label='Principales imperios coloniales')
    return [('Causas', f1, 'La industria necesitaba materias primas y mercados.'),
            ('Imperios', f2, 'En 1914 casi toda África estaba repartida.')]


T = dict(
    n=6, id='imperialismo', titulo='El imperialismo', bloque='Sociedades en el tiempo', saberes=['A4'],
    objetivo='Analizar las causas, formas y consecuencias del imperialismo europeo del siglo XIX y valorar su impacto en los pueblos colonizados.',
    flash=[
        'Imperialismo: expansión colonial de las potencias industriales (1870-1914).',
        'Conferencia de Berlín (1884-1885): reglas para repartirse África.',
        'Formas: colonias, protectorados, dominios, concesiones.',
        'Consecuencias: explotación, fronteras artificiales, desaparición de culturas.',
        'Rivalidades coloniales: una de las causas de la Primera Guerra Mundial.',
    ],
    cero=[
        'Las potencias europeas se repartieron África y gran parte de Asia.',
        'Buscaban materias primas, mercados y prestigio.',
        'Muchos murcianos emigraron a la Argelia francesa en el siglo XIX.',
    ],
    fondo=[
        ('Causas', r'''<p>La segunda Revolución industrial necesitaba <b>materias primas</b> (caucho, algodón, minerales) y <b>mercados</b>; los capitalistas buscaban inversiones rentables. Europa tenía exceso de población. Los Estados competían por <b>prestigio</b> y bases estratégicas, y una ideología racista presentaba la colonización como «misión civilizadora».</p>'''),
        ('El reparto', r'''<p>La <b>Conferencia de Berlín</b> (1884-1885), convocada por Bismarck, fijó que para reclamar un territorio había que ocuparlo efectivamente; empezó la carrera por África. Gran Bretaña construyó el mayor imperio (la India era su «joya»); Francia dominó el norte y oeste de África e Indochina. El Congo fue propiedad personal de <b>Leopoldo II</b> de Bélgica, con un trato brutal a la población. En Asia, China fue sometida a concesiones tras las guerras del opio, y Japón se convirtió en potencia imperialista.</p>'''),
        ('Formas de dominio', r'''<p><b>Colonias</b>: gobierno directo de la metrópoli. <b>Protectorados</b>: se mantiene un gobierno local bajo control extranjero (Marruecos, España y Francia desde 1912). <b>Dominios</b>: colonias de población europea con autogobierno (Canadá, Australia). <b>Concesiones</b>: puertos o zonas comerciales.</p>'''),
        ('Consecuencias', r'''<p>Para los colonizados: explotación económica, economías dependientes de un monocultivo, fronteras trazadas con regla que dividieron pueblos, pérdida de culturas y violencia. Para Europa: riqueza y rivalidades (crisis marroquíes, Fachoda) que llevaron a la Primera Guerra Mundial.</p>
<div class="box trap"><b>Cuidado</b> No confundas colonialismo (desde el siglo XV) con imperialismo (siglo XIX, ligado a la industrialización).</div>'''),
    ],
    reel='hm1-t6-imperialismo', sim=('reparto', 'El reparto del mundo', 'Elige una potencia y explora sus colonias, sus motivos y sus consecuencias; después pon a prueba lo aprendido.'),
    ejemplos=[
        dict(t='Causas', enun='Clasifica: necesidad de caucho, «misión civilizadora», bases para la flota, emigración irlandesa.',
             sol=r'''<p class="sol-ok">Económica, ideológica, política (estratégica) y demográfica.</p>'''),
        dict(t='Formas', enun='¿Qué diferencia hay entre una colonia y un protectorado?',
             sol=r'''<p class="sol-ok">En la colonia gobierna directamente la metrópoli; en el protectorado se mantiene una autoridad local controlada por la potencia.</p>'''),
        dict(t='Migraciones', enun='¿Por qué miles de murcianos y almerienses emigraron a Argelia en el siglo XIX?',
             sol=r'''<p class="sol-ok">Por la pobreza y las crisis agrarias en el sureste; la Argelia francesa necesitaba mano de obra agrícola y en la construcción.</p>'''),
    ],
    test=[
        dict(q='La Conferencia de Berlín fue en…', o=[('1884-1885', True, 'Reparto de África.'), ('1815', False, 'Viena.'), ('1919', False, 'Versalles.'), ('1871', False, 'Imperio alemán.')]),
        dict(q='El Congo fue propiedad personal de…', o=[('Leopoldo II de Bélgica', True, 'Explotación brutal.'), ('la reina Victoria', False, 'No.'), ('Bismarck', False, 'No.'), ('Napoleón III', False, 'No.')]),
        dict(q='Canadá y Australia eran…', o=[('dominios', True, 'Autogobierno.'), ('protectorados', False, 'No.'), ('concesiones', False, 'No.'), ('colonias de explotación', False, 'De población.')]),
        dict(q='La «joya de la corona» británica era…', o=[('la India', True, 'Colonia más rica.'), ('Egipto', False, 'No.'), ('Sudáfrica', False, 'No.'), ('Canadá', False, 'No.')]),
    ],
    trucos=['Causas: económicas, demográficas, políticas, ideológicas.', 'Formas: colonia, protectorado, dominio, concesión.', 'Une imperialismo con la Primera Guerra Mundial.'],
    errores=['Justificar el imperialismo con la «misión civilizadora».', 'Confundir dominio y protectorado.', 'Olvidar el punto de vista de los colonizados.'],
    videos=[('7_EFH950LAI','El imperialismo durante el siglo XIX','Cuaderno de Historia')],
    mas=r'''<p>Busca un mapa político actual de África y compara sus fronteras rectas con los pueblos que viven en ellas.</p>''',
)
