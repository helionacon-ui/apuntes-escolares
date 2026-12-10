from svgs import *
from ._fig import tabla, eje


def figs():
    rows = [('Nobleza', 'privilegiada: tierras, cargos, no paga', C4), ('Clero', 'privilegiado: diezmo, tribunales propios', C3),
            ('Tercer estado', 'no privilegiado: 90 % de la población', AC), ('Rey absoluto', 'poder por derecho divino, sin límites', C5)]
    f1 = tabla(rows, x2=140, size=13, label='Sociedad estamental del Antiguo Régimen')
    rows = [('Locke', 'derechos naturales, gobierno limitado', AC), ('Montesquieu', 'separación de poderes', C2), ('Voltaire', 'tolerancia religiosa', C3),
            ('Rousseau', 'soberanía nacional, voluntad general', C4), ('Adam Smith', 'libre mercado (1776)', C6)]
    f2 = tabla(rows, x2=130, size=13, label='Pensadores ilustrados')
    return [('Estamentos', f1, 'Se nace en un estamento: casi imposible cambiar de grupo.'),
            ('Ilustración', f2, 'La Enciclopedia (1751-1772) difundió estas ideas.')]


T = dict(
    n=1, id='antiguo-regimen', titulo='El Antiguo Régimen y la Ilustración', bloque='Sociedades en el tiempo', saberes=['A1', 'B2'],
    objetivo='Describir la economía, la sociedad estamental y el absolutismo del Antiguo Régimen, explicar la crítica de la Ilustración y aprender a trabajar con fuentes históricas.',
    flash=[
        'Economía agraria de subsistencia, con señoríos y gremios.',
        'Sociedad estamental: privilegiados (nobleza y clero) y no privilegiados.',
        'Monarquía absoluta de derecho divino (Luis XIV).',
        'Ilustración: razón, progreso, crítica a los privilegios.',
        'Despotismo ilustrado: «todo para el pueblo, pero sin el pueblo».',
    ],
    cero=[
        'Antes de 1789, en Europa la mayoría vivía del campo y la ley no era igual para todos.',
        'El rey concentraba todo el poder y decía que venía de Dios.',
        'Los ilustrados confiaban en la razón para cambiar la sociedad.',
    ],
    fondo=[
        ('Economía y sociedad', r'''<p>La economía del <b>Antiguo Régimen</b> era sobre todo <b>agraria</b> y de baja productividad: hambrunas frecuentes y población estancada. La tierra pertenecía en gran parte a la nobleza y la Iglesia (señoríos, mayorazgos, «manos muertas»). En las ciudades, los <b>gremios</b> controlaban la artesanía. La sociedad era <b>estamental</b>: el nacimiento fijaba los derechos. Nobleza y clero tenían privilegios (no pagaban la mayoría de impuestos, tenían tribunales propios); el tercer estado (campesinos, artesanos, burguesía) pagaba impuestos, diezmos y rentas.</p>'''),
        ('El absolutismo', r'''<p>El rey reunía los poderes legislativo, ejecutivo y judicial, y afirmaba gobernar por voluntad divina. El modelo fue <b>Luis XIV</b> de Francia. La excepción fue <b>Gran Bretaña</b>: tras la Revolución Gloriosa (1688) y la Declaración de Derechos (1689), el Parlamento limitó el poder del rey (monarquía parlamentaria).</p>'''),
        ('La Ilustración', r'''<p>En el siglo XVIII, los <b>ilustrados</b> defendieron la razón frente a la tradición, la tolerancia, la educación y el progreso. Locke, Montesquieu, Voltaire y Rousseau criticaron el absolutismo y los privilegios. Adam Smith defendió el libre mercado. Algunos reyes aplicaron reformas sin ceder poder: el <b>despotismo ilustrado</b>. En España, Carlos III impulsó obras públicas; en Cartagena se completó el gran <b>Arsenal</b> naval en 1782.</p>'''),
        ('Trabajar como historiador', r'''<p>Las <b>fuentes primarias</b> son de la época (un decreto, una carta, un grabado); las <b>secundarias</b>, estudios posteriores. Para comentar una fuente: clasifícala (tipo, autor, fecha), analiza sus ideas, sitúala en su contexto y valora su importancia. Distingue causas a corto y largo plazo y consecuencias.</p>
<div class="box trap"><b>Cuidado</b> La burguesía pertenecía al tercer estado aunque fuera rica: no tenía privilegios.</div>'''),
    ],
    reel='hm1-t1-antiguo', sim=('estamentos', '¿Qué estamento eres?', 'Elige un personaje del siglo XVIII y descubre sus derechos, sus impuestos y lo que pensaría de la Ilustración.'),
    ejemplos=[
        dict(t='Clasificar', enun='¿A qué estamento pertenecen un obispo, un comerciante rico de Cartagena, un conde y un jornalero de la huerta de Murcia?',
             sol=r'''<p class="sol-ok">Clero; tercer estado; nobleza; tercer estado.</p>'''),
        dict(t='Fuente', enun='«El rey no debe dar cuenta de sus actos más que a Dios». ¿Qué tipo de idea refleja y quién la criticaría?',
             sol=r'''<p>Es la justificación del absolutismo de derecho divino.</p><p class="sol-ok">La criticarían Locke y Montesquieu, que querían limitar el poder.</p>'''),
        dict(t='Despotismo ilustrado', enun='Explica la frase «todo para el pueblo, pero sin el pueblo».',
             sol=r'''<p class="sol-ok">Los reyes hacían reformas para mejorar la vida de los súbditos pero sin dejarles participar en el poder.</p>'''),
    ],
    test=[
        dict(q='La separación de poderes la propuso…', o=[('Montesquieu', True, 'El espíritu de las leyes, 1748.'), ('Voltaire', False, 'Tolerancia.'), ('Luis XIV', False, 'Absolutista.'), ('Adam Smith', False, 'Economía.')]),
        dict(q='Los privilegiados eran…', o=[('nobleza y clero', True, 'No pagaban la mayoría de impuestos.'), ('burguesía y nobleza', False, 'La burguesía no.'), ('campesinos', False, 'No.'), ('el rey y los gremios', False, 'No.')]),
        dict(q='La Revolución Gloriosa inglesa fue en…', o=[('1688', True, 'Monarquía parlamentaria.'), ('1789', False, 'Francia.'), ('1776', False, 'EE. UU.'), ('1815', False, 'Viena.')]),
        dict(q='Una fuente primaria es…', o=[('un documento de la época estudiada', True, 'Por ejemplo, un decreto.'), ('un libro de texto actual', False, 'Secundaria.'), ('una película histórica', False, 'Secundaria.'), ('una enciclopedia', False, 'Secundaria.')]),
    ],
    trucos=['Estamento = por nacimiento; clase = por riqueza.', 'Asocia cada ilustrado con una idea.', 'En el comentario: clasificar, analizar, contextualizar, valorar.'],
    errores=['Meter a la burguesía entre los privilegiados.', 'Confundir despotismo ilustrado con monarquía parlamentaria.', 'Resumir la fuente sin explicarla.'],
    videos=[('eqRZWAH--UA', 'El Antiguo Régimen: absolutismo, parlamentarismo y sociedad estamental', 'Clases Particulares en Ávila'), ('WLlWqCfIdcI', 'El Antiguo Régimen: características y política (4.º ESO)', 'elmosaicodelahistoria-Sergio Paredes')],
    mas=r'''<p>Busca información sobre el Arsenal de Cartagena y su relación con la política naval de los Borbones en el siglo XVIII.</p>''',
)
