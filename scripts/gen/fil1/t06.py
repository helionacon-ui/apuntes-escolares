from svgs import *
from ._fig import tabla


def figs():
    rows = [('Hominización', 'proceso biológico: bipedismo, cerebro mayor, mano', AC), ('Humanización', 'proceso cultural: lenguaje, técnica, normas', C2), ('Naturaleza', 'lo que viene dado: genes, instintos', C3),
            ('Cultura', 'lo aprendido y transmitido en sociedad', C4), ('Socialización', 'aprender a ser miembro de una sociedad', C6)]
    f1 = tabla(rows, x2=120, size=12.5, label='Naturaleza y cultura')
    rows = [('Dualismo', 'mente y cuerpo son sustancias distintas (Descartes)', AC), ('Materialismo / fisicalismo', 'la mente es actividad del cerebro', C2), ('Funcionalismo', 'la mente es lo que hace, como un programa', C3),
            ('Identidad personal', '¿qué hace que sigas siendo tú? memoria, cuerpo, relato', C4), ('Existencialismo', 'la existencia precede a la esencia (Sartre)', C6)]
    f2 = tabla(rows, x2=190, size=12.5, label='Mente, cuerpo e identidad')
    return [('Naturaleza y cultura', f1, 'Somos animales culturales: la biología nos da posibilidades que la cultura desarrolla.'),
            ('Mente y cuerpo', f2, 'Uno de los grandes problemas abiertos de la filosofía y la neurociencia.')]


T = dict(
    n=6, id='humano', titulo='El ser humano: naturaleza, cultura y mente', bloque='La filosofía y el ser humano', saberes=['A2'],
    objetivo='Explicar la evolución humana y la relación entre naturaleza y cultura, analizar el problema mente-cuerpo y la identidad personal, y valorar las principales concepciones filosóficas del ser humano.',
    flash=[
        'Hominización (biológica) y humanización (cultural).',
        'Somos seres bioculturales: ni solo genes ni solo cultura.',
        'Problema mente-cuerpo: dualismo frente a materialismo.',
        'Identidad personal: memoria, continuidad corporal, relato de uno mismo.',
        'Sartre: «estamos condenados a ser libres».',
    ],
    cero=[
        'Los humanos somos animales, pero con lenguaje, técnica y cultura.',
        'Nos preguntamos si la mente es algo más que el cerebro.',
        'Con los años cambiamos mucho: ¿somos la misma persona?',
    ],
    fondo=[
        ('Evolución y cultura', r'''<p>Darwin mostró que el ser humano procede de la evolución por selección natural. La <b>hominización</b> incluye el bipedismo, la liberación de las manos y el aumento del cerebro. La <b>humanización</b> es cultural: lenguaje simbólico, técnica, arte y normas. Los niños criados sin contacto humano (como el caso de Víctor de Aveyron) muestran que la cultura es imprescindible para desarrollar capacidades humanas.</p>'''),
        ('Concepciones del ser humano', r'''<p>Para Aristóteles, somos «animales racionales y políticos»; para el cristianismo, criaturas con alma inmortal; para Marx, seres que se hacen a sí mismos trabajando; para Freud, la razón convive con un inconsciente poderoso; para el <b>existencialismo</b> de Sartre, no tenemos una naturaleza fija: somos lo que hacemos con nuestra libertad.</p>'''),
        ('Mente y cuerpo', r'''<p><b>Descartes</b> distinguió la <i>res cogitans</i> (mente) y la <i>res extensa</i> (cuerpo), y tuvo que explicar cómo interactúan. El <b>materialismo</b> actual identifica los estados mentales con procesos cerebrales. El <b>funcionalismo</b> los define por su función, lo que abre la puerta a mentes artificiales. Sigue abierto el «problema difícil»: por qué hay experiencia subjetiva (qué se siente al ver el rojo).</p>'''),
        ('Identidad personal', r'''<p>¿Qué hace que seas la misma persona que a los 5 años? Locke propuso la <b>memoria</b>; otros, la continuidad del cuerpo o del cerebro; otros, el <b>relato</b> que construimos de nuestra vida. La paradoja del barco de Teseo (si cambias todas sus piezas, ¿es el mismo barco?) ilustra el problema.</p>
<div class="box trap"><b>Cuidado</b> Naturaleza y cultura no se oponen: la cultura es parte de la naturaleza humana.</div>'''),
    ],
    reel='fi1-t6-humano', sim=('mente', '¿Dualista o materialista?', 'Clasifica cada afirmación sobre la mente; después explora experimentos mentales sobre la identidad personal.'),
    ejemplos=[
        dict(t='Naturaleza o cultura', enun='Clasifica: a) la capacidad de aprender una lengua; b) hablar español; c) sentir hambre; d) comer con cubiertos.',
             sol=r'''<p class="sol-ok">a) naturaleza; b) cultura; c) naturaleza; d) cultura.</p>'''),
        dict(t='Barco de Teseo', enun='Aplica la paradoja de Teseo a las células de tu cuerpo, que se renuevan continuamente.',
             sol=r'''<p>Si la identidad dependiera solo de la materia, no serías la misma persona que hace años. Por eso muchos la basan en la continuidad psicológica (memoria, carácter) o en el relato vital.</p><p class="sol-ok">La identidad no se reduce a la materia.</p>'''),
        dict(t='Existencialismo', enun='Explica la frase de Sartre «la existencia precede a la esencia».',
             sol=r'''<p>Primero existimos y después, con nuestras elecciones, definimos quiénes somos. No hay una naturaleza humana previa que nos determine.</p><p class="sol-ok">Libertad y responsabilidad radicales.</p>'''),
    ],
    test=[
        dict(q='La humanización es un proceso…', o=[('cultural', True, 'Lenguaje, técnica, normas.'), ('biológico', False, 'Es la hominización.'), ('geológico', False, 'No.'), ('individual', False, 'Es colectivo.')]),
        dict(q='«Res cogitans» y «res extensa» son de…', o=[('Descartes', True, 'Dualismo.'), ('Aristóteles', False, 'No.'), ('Sartre', False, 'No.'), ('Darwin', False, 'No.')]),
        dict(q='Para el funcionalismo, la mente es…', o=[('lo que hace: sus funciones', True, 'Como un programa.'), ('un alma inmortal', False, 'No.'), ('una ilusión', False, 'No.'), ('el corazón', False, 'No.')]),
        dict(q='«Estamos condenados a ser libres» es de…', o=[('Sartre', True, 'Existencialismo.'), ('Marx', False, 'No.'), ('Freud', False, 'No.'), ('Platón', False, 'No.')]),
    ],
    trucos=['Distingue hominización y humanización.', 'Usa experimentos mentales (Teseo, el rojo).', 'Relaciona cada concepción con su autor.'],
    errores=['Oponer naturaleza y cultura de forma absoluta.', 'Atribuir el dualismo a la neurociencia actual.', 'Decir que la evolución tiene una meta.'],
    videos=[('aYR0wgRHzxM', 'Naturaleza y cultura desde la antropología', 'Alejandro Vazquez Antropología')],
    mas=r'''<p>Lee sobre el caso de Phineas Gage, cuya personalidad cambió tras una lesión cerebral. ¿Qué apoya: el dualismo o el materialismo?</p>''',
)
