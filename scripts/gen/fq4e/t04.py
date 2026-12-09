from svgs import *
from ._fig import rejilla, tabla


def figs():
    filas = [('Enlaces', ['simples C−C', 'algún doble C=C', 'algún triple C≡C']), ('Terminación', ['-ano', '-eno', '-ino']),
             ('Ejemplo', ['propano C₃H₈', 'eteno C₂H₄', 'etino C₂H₂']), ('Uso', ['gas de bombona', 'plásticos', 'soldadura'])]
    f1 = rejilla(['Alcanos', 'Alquenos', 'Alquinos'], filas, w0=90, cw=125, rh=28, size=11.5, label='Hidrocarburos')
    rows = [('Alcohol −OH', 'etanol CH₃−CH₂OH', AC), ('Ácido −COOH', 'ácido acético (vinagre)', C4), ('Aldehído −CHO', 'metanal (formol)', C2),
            ('Cetona −CO−', 'propanona (acetona)', C5), ('Éster −COO−', 'aromas de frutas', C6), ('Amina −NH₂', 'metilamina', C3)]
    f2 = tabla(rows, x2=120, size=12.5, label='Grupos funcionales')
    return [('Hidrocarburos', f1, 'Solo carbono e hidrógeno.'),
            ('Grupos funcionales', f2, 'Un grupo de átomos que da propiedades características.')]


T = dict(
    n=4, id='carbono', titulo='La química del carbono', bloque='La materia', saberes=['B4'],
    objetivo='Explicar por qué el carbono forma tantos compuestos, nombrar y formular hidrocarburos sencillos e identificar los grupos funcionales principales, valorando la importancia de los compuestos orgánicos en la vida y la industria.',
    flash=[
        'El carbono forma 4 enlaces y cadenas largas: millones de compuestos.',
        'Prefijos: met (1), et (2), prop (3), but (4), pent (5), hex (6).',
        'Alcanos -ano, alquenos -eno, alquinos -ino.',
        'Grupos funcionales: alcohol (-ol), ácido (ácido …-oico), cetona (-ona)…',
        'Biomoléculas, plásticos, combustibles y medicamentos son orgánicos.',
    ],
    cero=[
        'El carbono es el elemento de la vida.',
        'Se une a otros carbonos formando cadenas y anillos.',
        'Con hidrógeno forma los hidrocarburos, como el gas butano.',
    ],
    fondo=[
        ('El átomo de carbono', r'''<p>Con 4 electrones de valencia, el carbono forma <b>4 enlaces covalentes</b>, consigo mismo y con H, O, N… Puede formar cadenas lineales, ramificadas y anillos, con enlaces simples, dobles o triples. Por eso existen millones de compuestos orgánicos.</p>'''),
        ('Hidrocarburos', r'''<p>Están formados solo por C y H. El nombre se forma con un prefijo según el número de carbonos y una terminación: <b>alcanos</b> (-ano, solo simples), <b>alquenos</b> (-eno, algún doble) y <b>alquinos</b> (-ino, algún triple). El metano (CH₄) es el gas natural; el butano (C₄H₁₀), el de las bombonas. En el valle de Escombreras (Cartagena) hay una refinería que separa el petróleo en sus fracciones.</p>'''),
        ('Grupos funcionales', r'''<p>Un <b>grupo funcional</b> da propiedades a la molécula: <b>alcoholes</b> (-OH, como el etanol), <b>ácidos carboxílicos</b> (-COOH, ácido acético del vinagre), <b>aldehídos</b> y <b>cetonas</b> (C=O, la acetona), <b>ésteres</b> (aromas), <b>aminas</b> (-NH₂). Las biomoléculas (glúcidos, lípidos, proteínas, ácidos nucleicos) y los plásticos (polímeros como el polietileno) son compuestos del carbono.</p>
<div class="box trap"><b>Cuidado</b> En la fórmula desarrollada, cada carbono tiene siempre 4 enlaces: cuéntalos.</div>'''),
    ],
    reel='fq4-t4-carbono', sim=('organica', 'Nombra el compuesto', 'Construye una cadena eligiendo nº de carbonos, tipo de enlace y grupo funcional: verás la fórmula y el nombre IUPAC. Luego ponte a prueba con el quiz.'),
    ejemplos=[
        dict(t='Nombrar', enun='Nombra CH₃−CH₂−CH₃ y CH₂=CH−CH₃.',
             sol='<p>Tres carbonos (prop-): propano (simples) y propeno (un doble).</p><p class="sol-ok">Propano y propeno.</p>'),
        dict(t='Fórmula', enun='Escribe la fórmula molecular del pentano.',
             sol='<p>Alcanos: CₙH₂ₙ₊₂ → C₅H₁₂.</p><p class="sol-ok">C₅H₁₂.</p>'),
        dict(t='Grupo funcional', enun='¿Qué grupo funcional tiene CH₃−CH₂−OH y cómo se llama?',
             sol='<p>Hidroxilo (−OH): es un alcohol, el etanol.</p><p class="sol-ok">Etanol.</p>'),
    ],
    test=[
        dict(q='El carbono forma…', o=[
            ('4 enlaces', True, 'Tetravalente.'),
            ('2 enlaces', False, 'Eso es el oxígeno.'),
            ('1 enlace', False, 'Eso es el hidrógeno.'),
            ('6 enlaces', False, 'No.')]),
        dict(q='El prefijo «but-» indica…', o=[
            ('4 carbonos', True, 'Butano: C₄H₁₀.'),
            ('2 carbonos', False, 'Es et-.'),
            ('3 carbonos', False, 'Es prop-.'),
            ('5 carbonos', False, 'Es pent-.')]),
        dict(q='Un compuesto acabado en -eno tiene…', o=[
            ('un doble enlace', True, 'Alqueno.'),
            ('solo enlaces simples', False, 'Alcano.'),
            ('un triple enlace', False, 'Alquino.'),
            ('un grupo -OH', False, 'Alcohol.')]),
        dict(q='El ácido acético es el ácido del…', o=[
            ('vinagre', True, 'Grupo -COOH.'),
            ('limón', False, 'Ácido cítrico.'),
            ('estómago', False, 'Ácido clorhídrico.'),
            ('butano', False, 'No.')]),
    ],
    trucos=['«Mi Elefante Prefiere Bailar»: met, et, prop, but.', 'Alcanos: CₙH₂ₙ₊₂.', 'Cuenta 4 enlaces por carbono.'],
    errores=['Poner 5 enlaces a un carbono.', 'Confundir -eno con -ino.', 'Pensar que «orgánico» significa «natural».'],
    videos=[('qGElymCjr1A', 'Química del carbono (Física y Química 4.º ESO)', 'AntonioProfe')],
    mas=r'''<p>Investiga qué fracciones se obtienen en la destilación del petróleo (gases, gasolina, queroseno, gasóleo, asfalto) y para qué sirve cada una.</p>''',
)
