from svgs import *
from ._fig import tabla


def figs():
    rows = [('Económicas', 'materias primas, mercados, inversiones', AC), ('Demográficas', 'salida para la población sobrante', C2), ('Políticas', 'prestigio y rivalidad entre potencias', C4),
            ('Ideológicas', 'racismo y supuesta «misión civilizadora»', C5), ('Técnicas', 'armas, barcos de vapor, medicina tropical', C3)]
    f1 = tabla(rows, x2=120, size=12.5, label='Causas del imperialismo')
    rows2 = [('Colonia', 'gobernada directamente por la metrópoli', AC), ('Protectorado', 'mantiene autoridades locales bajo control', C2),
             ('Concesión', 'territorio cedido para el comercio', C3), ('Conferencia de Berlín', '1884-1885: reglas para repartir África', C4)]
    f2 = tabla(rows2, x2=150, size=12.5, label='Formas de dominio')
    return [('Causas', f1, 'Varias causas se combinan para explicar el reparto del mundo.'),
            ('Formas', f2, 'El dominio podía ser directo o indirecto.')]


T = dict(
    n=5, id='imperialismo', titulo='El imperialismo', bloque='Sociedades y territorios', saberes=['B3', 'B6'],
    objetivo='Explicar las causas, formas y consecuencias del imperialismo de finales del siglo XIX, el reparto de África y Asia y la crisis colonial española de 1898.',
    flash=[
        'Imperialismo: expansión de las potencias industriales entre 1870 y 1914.',
        'Causas económicas, demográficas, políticas, ideológicas y técnicas.',
        'Conferencia de Berlín (1884-1885): reparto de África.',
        'Grandes imperios: británico y francés; también Alemania, Bélgica, Italia, Japón, EE. UU.',
        'España pierde Cuba, Puerto Rico y Filipinas en 1898.',
    ],
    cero=[
        'A finales del siglo XIX unos pocos países europeos se repartieron casi todo el mundo.',
        'Buscaban materias primas, mercados y poder.',
        'Para los pueblos colonizados supuso explotación y pérdida de su libertad.',
    ],
    fondo=[
        ('Causas y formas', r'''<p>Las potencias industriales necesitaban <b>materias primas</b> (caucho, algodón, minerales) y <b>mercados</b>. Europa exportaba población. Se competía por el prestigio y se justificaba con ideas racistas. Las formas de dominio iban desde la <b>colonia</b> al <b>protectorado</b>.</p>'''),
        ('El reparto', r'''<p>En la <b>Conferencia de Berlín</b> se fijaron reglas para ocupar África. Gran Bretaña soñaba con unir El Cairo y El Cabo; Francia dominó el norte y el oeste. En Asia, la India fue la «joya» del Imperio británico y China sufrió las guerras del opio. El Congo fue propiedad personal del rey de Bélgica, con terribles abusos.</p>'''),
        ('Consecuencias y España', r'''<p>Para las colonias: explotación económica, fronteras artificiales, pérdida de culturas, aunque también algunas infraestructuras. Para las potencias: rivalidades que llevarían a la Primera Guerra Mundial. España, potencia menor, perdió en 1898 sus últimas colonias en América y Asia tras la guerra con EE. UU. («el Desastre») y se centró después en Marruecos.</p>
<div class="box trap"><b>Cuidado</b> Las fronteras rectas de muchos países africanos se trazaron en Europa sin tener en cuenta a los pueblos que vivían allí.</div>'''),
    ],
    reel='gh4-t5-imperialismo', sim=('reparto', 'El reparto del mundo', 'Elige una potencia y explora sus colonias, sus motivos y sus consecuencias.'),
    ejemplos=[
        dict(t='Causas', enun='Clasifica: «necesidad de caucho para los neumáticos». ¿Qué tipo de causa es?',
             sol='<p>Busca materias primas para la industria.</p><p class="sol-ok">Económica.</p>'),
        dict(t='Fuente', enun='Un cartel de 1890 habla de «llevar la civilización a los pueblos atrasados». ¿Qué justificación usa?',
             sol='<p>La supuesta superioridad europea: racismo disfrazado de misión civilizadora.</p><p class="sol-ok">Ideológica.</p>'),
        dict(t='España', enun='¿Qué perdió España en 1898 y frente a quién?',
             sol='<p>Cuba, Puerto Rico y Filipinas, en la guerra con Estados Unidos.</p><p class="sol-ok">El «Desastre del 98».</p>'),
    ],
    test=[
        dict(q='La Conferencia de Berlín (1884-1885) sirvió para…', o=[
            ('fijar reglas para repartir África', True, 'Sin africanos presentes.'),
            ('acabar con la esclavitud', False, 'No fue su objetivo principal.'),
            ('unificar Alemania', False, 'Fue en 1871.'),
            ('firmar la paz de la Primera Guerra Mundial', False, 'No.')]),
        dict(q='La India fue colonia de…', o=[
            ('Gran Bretaña', True, 'La «joya de la corona».'),
            ('Francia', False, 'No.'),
            ('Portugal', False, 'Solo Goa.'),
            ('España', False, 'No.')]),
        dict(q='Un protectorado…', o=[
            ('mantiene autoridades locales bajo control extranjero', True, 'Dominio indirecto.'),
            ('es un país independiente', False, 'No del todo.'),
            ('es la metrópoli', False, 'No.'),
            ('es una colonia de poblamiento', False, 'No.')]),
        dict(q='En 1898 España perdió…', o=[
            ('Cuba, Puerto Rico y Filipinas', True, 'Guerra con EE. UU.'),
            ('Marruecos', False, 'Fue protectorado desde 1912.'),
            ('Canarias', False, 'No.'),
            ('México', False, 'Se independizó en 1821.')]),
    ],
    trucos=['Ordena las causas: económicas, demográficas, políticas, ideológicas y técnicas.', 'Usa un mapa mudo para situar los imperios.', 'Relaciona imperialismo y Primera Guerra Mundial.'],
    errores=['Pensar que el imperialismo benefició a los colonizados.', 'Confundir colonia y protectorado.', 'Olvidar a Japón y EE. UU.'],
    videos=[('7_EFH950LAI', 'El imperialismo durante el siglo XIX', 'Cuaderno de Historia')],
    mas=r'''<p>Compara un mapa de África de 1914 con uno actual. ¿Qué fronteras se mantienen? ¿Qué problemas han causado?</p>''',
)
