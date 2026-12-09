from svgs import *
from ._fig import tabla, rejilla


def figs():
    rows = [('Nobleza', 'privilegiada: no paga impuestos directos, tierras y cargos', C5), ('Clero', 'privilegiado: diezmo, tierras, enseñanza', C2),
            ('Tercer estado', 'no privilegiado: burguesía, artesanos y campesinos (la gran mayoría)', C4), ('Rey absoluto', 'concentra los poderes por derecho divino', AC)]
    f1 = tabla(rows, x2=120, size=12.5, label='La sociedad estamental')
    filas = [('Locke', ['derechos naturales', 'gobierno por consentimiento']), ('Montesquieu', ['división de poderes', 'legislativo, ejecutivo, judicial']),
             ('Rousseau', ['soberanía nacional', 'contrato social']), ('Voltaire', ['tolerancia religiosa', 'crítica a la Iglesia'])]
    f2 = rejilla(['Idea', 'Para qué'], filas, w0=100, cw=170, rh=30, size=11, label='Pensadores ilustrados')
    return [('Estamentos', f1, 'La ley no era igual para todos: dependía del estamento en que se nacía.'),
            ('Ilustración', f2, 'Las ideas ilustradas cuestionaron el poder absoluto y los privilegios.')]


T = dict(
    n=1, id='antiguo-regimen', titulo='El Antiguo Régimen y la Ilustración', bloque='Sociedades y territorios', saberes=['B1', 'B7'],
    objetivo='Describir la economía, la sociedad estamental y el absolutismo del siglo XVIII, explicar las ideas de la Ilustración y el despotismo ilustrado, con ejemplos de la Murcia del siglo XVIII.',
    flash=[
        'Economía agraria y señorial; sociedad estamental; monarquía absoluta.',
        'Privilegiados (nobleza, clero) y no privilegiados (tercer estado).',
        'Ilustración: razón, progreso, crítica al absolutismo y a los privilegios.',
        'Montesquieu (división de poderes), Rousseau (soberanía nacional), Locke, Voltaire.',
        'Despotismo ilustrado: «Todo para el pueblo, pero sin el pueblo» (Carlos III en España).',
    ],
    cero=[
        'Antes de 1789, casi todo el mundo vivía del campo y obedecía a un rey con todo el poder.',
        'Las personas nacían en un estamento y era casi imposible cambiar.',
        'Unos pensadores empezaron a decir que la razón debía guiar la política.',
    ],
    fondo=[
        ('Economía y sociedad', r'''<p>La mayoría de la población era campesina y trabajaba tierras de señores o de la Iglesia, a quienes pagaba rentas y tributos. El comercio crecía, sobre todo el colonial, y con él una <b>burguesía</b> rica pero sin privilegios. La sociedad se dividía en <b>estamentos</b>: nobleza y clero (privilegiados) y tercer estado.</p>'''),
        ('Absolutismo y parlamentarismo', r'''<p>En la monarquía absoluta el rey concentraba los poderes legislativo, ejecutivo y judicial, con origen divino. Inglaterra fue la excepción: tras la revolución de 1688 el Parlamento limitó el poder del rey (monarquía parlamentaria).</p>'''),
        ('La Ilustración', r'''<p>Movimiento intelectual del siglo XVIII que confía en la <b>razón</b> y la ciencia. Locke defiende los derechos naturales; <b>Montesquieu</b>, la separación de poderes; <b>Rousseau</b>, la soberanía nacional; Voltaire, la tolerancia. La <i>Enciclopedia</i> difundió estas ideas. Algunos reyes aplicaron reformas sin ceder poder: el <b>despotismo ilustrado</b>.</p>'''),
        ('Murcia en el siglo XVIII', r'''<p>Fue una época de crecimiento: en Cartagena se construyó el <b>Arsenal</b>, base de la Armada en el Mediterráneo, y la ciudad se amuralló. En Murcia, el conde de Floridablanca, murciano y ministro de Carlos III, impulsó obras públicas; se terminó la fachada barroca de la catedral y Francisco Salzillo realizó sus famosas imágenes.</p>
<div class="box trap"><b>Cuidado</b> «Burguesía» no es un estamento: formaba parte del tercer estado aunque fuera rica.</div>'''),
    ],
    reel='gh4-t1-antiguo', sim=('estamentos', '¿Qué estamento eres?', 'Elige un personaje del siglo XVIII y descubre sus derechos, sus impuestos y sus posibilidades.'),
    ejemplos=[
        dict(t='Fuente', enun='«Para que no se pueda abusar del poder, es preciso que el poder frene al poder.» ¿Qué pensador lo inspira y qué propone?',
             sol='<p>La idea de que unos poderes controlen a otros es de Montesquieu.</p><p class="sol-ok">Montesquieu: división de poderes.</p>'),
        dict(t='Estamentos', enun='Un rico comerciante de Cartagena en 1770, ¿a qué estamento pertenece?',
             sol='<p>No es noble ni clérigo, aunque tenga dinero.</p><p class="sol-ok">Al tercer estado (burguesía).</p>'),
        dict(t='Despotismo', enun='Explica el lema «Todo para el pueblo, pero sin el pueblo».',
             sol='<p>Los reyes hacían reformas para mejorar el país, pero sin dejar participar al pueblo en las decisiones.</p><p class="sol-ok">Reformas sin ceder poder.</p>'),
    ],
    test=[
        dict(q='¿Qué estamento pagaba la mayor parte de los impuestos?', o=[
            ('El tercer estado', True, 'Los privilegiados estaban exentos de muchos.'),
            ('La nobleza', False, 'Era privilegiada.'),
            ('El clero', False, 'Era privilegiado.'),
            ('El rey', False, 'No.')]),
        dict(q='La soberanía nacional la defendió sobre todo…', o=[
            ('Rousseau', True, 'El contrato social.'),
            ('Luis XIV', False, 'Era absolutista.'),
            ('Montesquieu', False, 'Defendió la división de poderes.'),
            ('Carlos III', False, 'Fue un déspota ilustrado.')]),
        dict(q='En el siglo XVIII, Cartagena destacó por…', o=[
            ('su Arsenal militar', True, 'Base naval del Mediterráneo.'),
            ('sus fábricas textiles', False, 'No principalmente.'),
            ('ser capital de España', False, 'No.'),
            ('sus minas de carbón', False, 'No.')]),
        dict(q='El despotismo ilustrado…', o=[
            ('hacía reformas sin ceder poder', True, 'Sin el pueblo.'),
            ('dio el voto a todos', False, 'No.'),
            ('acabó con la monarquía', False, 'No.'),
            ('fue un movimiento obrero', False, 'No.')]),
    ],
    trucos=['Asocia cada ilustrado con una idea.', 'Dibuja la pirámide estamental.', 'Busca restos del XVIII en tu ciudad.'],
    errores=['Considerar la burguesía un estamento.', 'Confundir despotismo ilustrado con democracia.', 'Pensar que todos los nobles eran ricos.'],
    videos=[('eqRZWAH--UA', 'El Antiguo Régimen: absolutismo, parlamentarismo y sociedad estamental', 'Clases Particulares en Ávila'), ('WLlWqCfIdcI', 'El Antiguo Régimen: características y política (4.º ESO)', 'elmosaicodelahistoria-Sergio Paredes')],
    mas=r'''<p>Visita (o busca en la web del museo) las obras de Salzillo en Murcia y el Arsenal de Cartagena: dos símbolos del siglo XVIII en la Región.</p>''',
)
