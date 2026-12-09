from svgs import *
from ._fig import tabla


def figs():
    rows = [('1.ª generación', 'civiles y políticos: vida, libertad, voto', AC), ('2.ª generación', 'económicos y sociales: educación, salud, trabajo', C2), ('3.ª generación', 'solidaridad: paz, medio ambiente, desarrollo', C3)]
    f1 = tabla(rows, x2=140, size=13, label='Generaciones de derechos humanos')
    rows = [('Igual libertad', 'las mayores libertades compatibles con las de los demás', AC), ('Igualdad de oportunidades', 'cargos abiertos a todos', C2), ('Principio de diferencia', 'desigualdades solo si benefician a los peor situados', C3),
            ('Nozick', 'Estado mínimo: justicia como respeto a lo adquirido', C4), ('Democracia deliberativa', 'decidir tras dialogar con razones', C6)]
    f2 = tabla(rows, x2=190, size=12.5, label='Teorías de la justicia')
    return [('Derechos humanos', f1, 'Declaración Universal de 1948, ONU.'),
            ('Justicia', f2, 'Rawls: elegir principios tras un velo de ignorancia.')]


T = dict(
    n=11, id='justicia', titulo='Justicia, derechos humanos y democracia', bloque='Acción y creación', saberes=['C4'],
    objetivo='Analizar las teorías de la justicia (Rawls, Nozick), el fundamento de los derechos humanos y los modelos de democracia, aplicándolos a problemas actuales.',
    flash=[
        'Rawls: velo de ignorancia y justicia como equidad.',
        'Principio de diferencia: desigualdades solo si mejoran a los peor situados.',
        'Nozick: libertarismo, Estado mínimo.',
        'DUDH 1948: derechos universales, inalienables e indivisibles.',
        'Democracia: representativa, participativa, deliberativa.',
    ],
    cero=[
        '¿Es justo que todos paguen los mismos impuestos?',
        'Los derechos humanos protegen a cualquier persona por el hecho de serlo.',
        'La democracia es más que votar cada cuatro años.',
    ],
    fondo=[
        ('Rawls', r'''<p>John <b>Rawls</b> (1971) propone un experimento: imagina que eliges las reglas de la sociedad tras un <b>velo de ignorancia</b>, sin saber si serás rico o pobre, hombre o mujer, sano o enfermo. Elegirías dos principios: <b>igual libertad</b> para todos, e <b>igualdad de oportunidades</b> junto con el <b>principio de diferencia</b>: las desigualdades solo son justas si benefician a los menos favorecidos. Es la base teórica del Estado del bienestar.</p>'''),
        ('Nozick y otras visiones', r'''<p>Robert <b>Nozick</b> responde que lo justo es respetar lo adquirido legítimamente; redistribuir con impuestos sería forzar a trabajar para otros. Defiende un Estado mínimo. El comunitarismo (Sandel, MacIntyre) critica que ambos olvidan los valores compartidos de la comunidad. Amartya Sen y Martha Nussbaum hablan de <b>capacidades</b>: lo que cada persona puede realmente ser y hacer.</p>'''),
        ('Derechos humanos', r'''<p>La <b>Declaración Universal</b> de la ONU (1948), tras la Segunda Guerra Mundial, recoge derechos <b>universales</b>, <b>inalienables</b> e <b>indivisibles</b>. Se fundamentan en la dignidad humana (Kant). Se agrupan en generaciones: civiles y políticos, económicos y sociales, y de solidaridad. El debate entre universalismo y relativismo cultural sigue vivo.</p>'''),
        ('Democracia', r'''<p>Puede ser <b>representativa</b> (elegimos representantes), <b>participativa</b> (consultas, presupuestos participativos) y <b>deliberativa</b> (Habermas: decisiones tras un diálogo racional). Amenazas: populismo, desinformación, polarización. Hannah <b>Arendt</b> advirtió de la «banalidad del mal»: personas corrientes que colaboran con el totalitarismo sin pensar.</p>
<div class="box trap"><b>Cuidado</b> El principio de diferencia no exige igualdad total: admite desigualdades si mejoran a los peor situados.</div>'''),
    ],
    reel='fi1-t11-justicia', sim=('rawls', 'Tras el velo de ignorancia', 'Elige cómo repartir la riqueza en una sociedad sin saber qué lugar ocuparás; luego descubre tu suerte.'),
    ejemplos=[
        dict(t='Velo de ignorancia', enun='¿Por qué tras el velo de ignorancia nadie elegiría una sociedad con esclavitud?',
             sol=r'''<p class="sol-ok">Porque podría resultar ser esclavo: la imparcialidad obliga a pensar desde el lugar de todos.</p>'''),
        dict(t='Rawls frente a Nozick', enun='¿Qué opinaría cada uno de una beca pagada con impuestos?',
             sol=r'''<p class="sol-ok">Rawls: justa, iguala oportunidades. Nozick: cuestionable si obliga a otros a pagar sin su consentimiento.</p>'''),
        dict(t='Generaciones', enun='Clasifica: derecho a voto, derecho a la educación, derecho a un medio ambiente sano.',
             sol=r'''<p class="sol-ok">1.ª, 2.ª y 3.ª generación.</p>'''),
    ],
    test=[
        dict(q='El velo de ignorancia es de…', o=[('Rawls', True, 'Teoría de la justicia, 1971.'), ('Nozick', False, 'No.'), ('Habermas', False, 'No.'), ('Arendt', False, 'No.')]),
        dict(q='El principio de diferencia admite desigualdades si…', o=[('benefician a los peor situados', True, 'Rawls.'), ('las elige la mayoría', False, 'No.'), ('son naturales', False, 'No.'), ('nunca', False, 'Sí las admite.')]),
        dict(q='La Declaración Universal de Derechos Humanos es de…', o=[('1948', True, 'ONU.'), ('1789', False, 'Declaración francesa.'), ('1978', False, 'Constitución.'), ('1945', False, 'Fundación de la ONU.')]),
        dict(q='La «banalidad del mal» es un concepto de…', o=[('Hannah Arendt', True, 'Eichmann en Jerusalén.'), ('Beauvoir', False, 'No.'), ('Rawls', False, 'No.'), ('Kant', False, 'No.')]),
    ],
    trucos=['Rawls = imparcialidad + atención a los débiles.', 'Contrasta siempre con Nozick.', 'Ejemplo real: becas, sanidad pública.'],
    errores=['Decir que Rawls quiere igualdad absoluta.', 'Confundir la DUDH con la Declaración de 1789.', 'Reducir la democracia al voto.'],
    videos=[('31HzHaufQ3w','John Rawls: el velo de la ignorancia y la posición original','Carlos Esteban Fernández Gómez')],
    mas=r'''<p>Busca los presupuestos participativos de tu ayuntamiento. ¿Qué modelo de democracia representan?</p>''',
)
