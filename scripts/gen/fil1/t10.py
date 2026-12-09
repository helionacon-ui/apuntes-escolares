from svgs import *
from ._fig import tabla


def figs():
    rows = [('Hobbes (1651)', 'estado de naturaleza: guerra de todos contra todos → soberano absoluto', AC), ('Locke (1689)', 'derechos naturales (vida, libertad, propiedad) → gobierno limitado', C2),
            ('Rousseau (1762)', 'voluntad general → soberanía popular', C3), ('Rawls (1971)', 'velo de ignorancia → principios de justicia', C4)]
    f1 = tabla(rows, x2=140, size=12.5, label='Teorías del contrato social')
    rows = [('Poder', 'capacidad de imponer la voluntad', AC), ('Autoridad', 'poder reconocido como legítimo', C2), ('Legitimidad', 'Weber: tradicional, carismática, legal-racional', C3),
            ('Estado', 'monopolio de la violencia legítima en un territorio', C4), ('Separación de poderes', 'Montesquieu: legislativo, ejecutivo, judicial', C6)]
    f2 = tabla(rows, x2=170, size=12.5, label='Conceptos políticos')
    return [('Contractualismo', f1, 'El poder se justifica por un acuerdo entre individuos.'),
            ('Conceptos', f2, 'Montesquieu: «que el poder frene al poder».')]


T = dict(
    n=10, id='politica', titulo='Filosofía política: poder, Estado y contrato social', bloque='Acción y creación', saberes=['C3'],
    objetivo='Comprender el origen y la legitimidad del poder político comparando las teorías del contrato social de Hobbes, Locke y Rousseau, y el pensamiento político clásico.',
    flash=[
        'Aristóteles: el ser humano es un animal político.',
        'Hobbes: sin Estado, la vida sería «solitaria, pobre, desagradable, brutal y breve».',
        'Locke: el gobierno protege derechos naturales; si los viola, cabe resistir.',
        'Rousseau: la soberanía reside en la voluntad general del pueblo.',
        'Weber: tres tipos de legitimidad.',
    ],
    cero=[
        '¿Por qué obedecemos las leyes?',
        '¿Qué hace legítimo a un gobierno?',
        'La Constitución de 1978 es un pacto que organiza el poder en España.',
    ],
    fondo=[
        ('Naturalismo y convencionalismo', r'''<p>Para <b>Aristóteles</b>, la sociedad es natural: el ser humano es un «animal político» que solo se realiza en la polis. Los sofistas pensaban que las leyes eran convenciones. En la Modernidad triunfa el <b>contractualismo</b>: la sociedad nace de un pacto entre individuos libres.</p>'''),
        ('Hobbes y Locke', r'''<p><b>Hobbes</b> imagina un estado de naturaleza en el que, sin ley, «el hombre es un lobo para el hombre». Por miedo a la muerte, los individuos ceden todo su poder a un soberano absoluto (el Leviatán) a cambio de seguridad. <b>Locke</b> parte de un estado de naturaleza más pacífico, con derechos naturales a la vida, la libertad y la propiedad. El gobierno existe para protegerlos, tiene poder limitado y, si se vuelve tiránico, el pueblo puede resistir. Inspira el liberalismo.</p>'''),
        ('Rousseau', r'''<p><b>Rousseau</b> cree que el ser humano es bueno por naturaleza y que la sociedad lo corrompe. Propone un contrato en el que cada uno se somete a la <b>voluntad general</b>, que busca el bien común, de modo que al obedecer la ley se obedece a sí mismo. Es la base de la soberanía popular y la democracia.</p>'''),
        ('Poder y legitimidad', r'''<p><b>Weber</b> define el Estado como el monopolio de la violencia física legítima. La legitimidad puede ser tradicional (monarquías antiguas), carismática (un líder) o legal-racional (leyes y procedimientos). <b>Montesquieu</b> propuso la separación de poderes, presente en la Constitución española.</p>
<div class="box trap"><b>Cuidado</b> «El hombre es un lobo para el hombre» describe el estado de naturaleza en Hobbes, no la sociedad con Estado.</div>'''),
    ],
    reel='fi1-t10-politica', sim=('contrato', 'Firma el contrato social', 'Compara el estado de naturaleza y el pacto de Hobbes, Locke y Rousseau, y clasifica afirmaciones según el autor.'),
    ejemplos=[
        dict(t='Comparar', enun='¿Qué cede el individuo en el pacto según Hobbes y según Locke?',
             sol=r'''<p class="sol-ok">Hobbes: todo su poder al soberano. Locke: solo el poder de juzgar y castigar; conserva sus derechos naturales.</p>'''),
        dict(t='Legitimidad', enun='Clasifica: un rey por herencia, un líder revolucionario admirado, un alcalde de Cartagena elegido según la ley.',
             sol=r'''<p class="sol-ok">Tradicional, carismática y legal-racional.</p>'''),
        dict(t='Voluntad general', enun='¿Es lo mismo la voluntad general que la suma de lo que quiere cada uno?',
             sol=r'''<p>No: Rousseau distingue la voluntad general (bien común) de la «voluntad de todos» (suma de intereses privados).</p><p class="sol-ok">No; la voluntad general mira al interés común.</p>'''),
    ],
    test=[
        dict(q='El Leviatán es obra de…', o=[('Hobbes', True, '1651.'), ('Locke', False, 'No.'), ('Rousseau', False, 'No.'), ('Montesquieu', False, 'No.')]),
        dict(q='Locke defiende…', o=[('un gobierno limitado que protege derechos naturales', True, 'Liberalismo.'), ('un soberano absoluto', False, 'Hobbes.'), ('la voluntad general', False, 'Rousseau.'), ('la anarquía', False, 'No.')]),
        dict(q='La separación de poderes se asocia a…', o=[('Montesquieu', True, 'El espíritu de las leyes.'), ('Weber', False, 'No.'), ('Aristóteles', False, 'No.'), ('Hobbes', False, 'No.')]),
        dict(q='Para Aristóteles, el ser humano es…', o=[('un animal político', True, 'Zoon politikon.'), ('un lobo', False, 'Hobbes.'), ('bueno por naturaleza', False, 'Rousseau.'), ('una máquina', False, 'No.')]),
    ],
    trucos=['Tabla: estado de naturaleza, pacto, tipo de gobierno.', 'Relaciona con la Constitución de 1978.', 'Cita bien cada frase con su autor.'],
    errores=['Atribuir la voluntad general a Locke.', 'Confundir poder y autoridad.', 'Creer que el contrato fue un hecho histórico (es una hipótesis).'],
    videos=[('pavVan0s6D0','Filosofía política: teorías contractualistas','Lourdes Cardenal')],
    mas=r'''<p>Lee el artículo 1 de la Constitución española. ¿Qué ideas de Locke, Rousseau y Montesquieu reconoces?</p>''',
)
