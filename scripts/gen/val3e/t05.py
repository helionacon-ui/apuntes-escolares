from svgs import *
from ._fig import tabla


def figs():
    rows = [('1789', 'Declaración de los Derechos del Hombre y del Ciudadano (Francia)', AC), ('1945', 'nace la ONU tras la Segunda Guerra Mundial', C2),
            ('1948', 'Declaración Universal de los Derechos Humanos (10 de diciembre)', C3), ('1950', 'Convenio Europeo de Derechos Humanos', C4),
            ('1989', 'Convención sobre los Derechos del Niño', C5), ('1978', 'la Constitución española los recoge (título I)', C6)]
    f1 = tabla(rows, x2=80, size=12.5, label='Historia de los derechos humanos')
    rows2 = [('Civiles y políticos', 'vida, libertad, expresión, voto (1.ª generación)', AC), ('Económicos y sociales', 'educación, sanidad, trabajo, vivienda (2.ª)', C2),
             ('De solidaridad', 'paz, medio ambiente sano, desarrollo (3.ª)', C6), ('Rasgos', 'universales, inalienables, indivisibles', C5)]
    f2 = tabla(rows2, x2=175, size=12.5, label='Generaciones de derechos')
    return [('Una conquista histórica', f1, 'Los derechos humanos se conquistaron tras siglos de luchas y guerras.'),
            ('Tres generaciones', f2, 'Inalienables: nadie puede renunciar a ellos ni quitárselos a otro.')]


T = dict(
    n=5, id='derechos-humanos', titulo='Los derechos humanos', bloque='Sociedad, justicia y democracia', saberes=['B1'],
    objetivo='Explicar qué son los derechos humanos, su historia y sus características, conocer los derechos de la infancia y analizar situaciones actuales en que se vulneran y cómo se protegen.',
    flash=[
        'Derechos humanos: derechos que tiene toda persona por el hecho de serlo.',
        'Declaración Universal: ONU, 10 de diciembre de 1948, 30 artículos.',
        'Universales, inalienables, indivisibles e interdependientes.',
        'Convención sobre los Derechos del Niño (1989).',
        'Protección: tribunales, Defensor del Pueblo, ONG.',
    ],
    cero=[
        'Tienes derechos solo por ser persona.',
        'Los derechos de uno terminan donde empiezan los del otro.',
        'Aún hoy se vulneran en muchos lugares.',
    ],
    fondo=[
        ('Qué son y de dónde vienen', r'''<p>Los <b>derechos humanos</b> son exigencias basadas en la dignidad de toda persona. Tienen precedentes en la Declaración de Independencia de EE. UU. (1776) y en la Declaración francesa de 1789. Tras los horrores de la Segunda Guerra Mundial, la ONU aprobó la <b>Declaración Universal</b> el 10 de diciembre de 1948; por eso ese día es el Día de los Derechos Humanos.</p>'''),
        ('Generaciones y características', r'''<p>Se habla de tres <b>generaciones</b>: derechos civiles y políticos (vida, libertad de expresión, voto), económicos y sociales (educación, sanidad, trabajo digno) y de solidaridad (paz, medio ambiente). Son <b>universales</b> (para todos), <b>inalienables</b> (nadie puede renunciar a ellos), <b>indivisibles</b> (no se pueden elegir unos y olvidar otros).</p>'''),
        ('Infancia y protección', r'''<p>La <b>Convención sobre los Derechos del Niño</b> (1989) protege a los menores de 18 años: derecho a la educación, al juego, a ser escuchados y a no trabajar ni ser explotados. Aún hoy hay trabajo infantil, niños soldado o matrimonios forzados. Los derechos se defienden en los tribunales (en Europa, el Tribunal Europeo de Derechos Humanos de Estrasburgo), con el <b>Defensor del Pueblo</b> y gracias a ONG como Amnistía Internacional, Unicef o Save the Children.</p>
<div class="box trap"><b>Cuidado</b> Que una declaración exista no garantiza que se cumpla: hace falta compromiso de los Estados y de la ciudadanía.</div>'''),
    ],
    reel='val3-t5-ddhh', sim=('ddhh', '¿Qué derecho está en juego?', 'Lee cada caso e identifica el derecho humano que se respeta o se vulnera.'),
    ejemplos=[
        dict(t='Identificar', enun='Una niña no puede ir a la escuela porque trabaja en un taller. ¿Qué derechos se vulneran?',
             sol='<p>Busca en la Declaración y en la Convención.</p><p class="sol-ok">El derecho a la educación y el derecho a no ser explotada laboralmente.</p>'),
        dict(t='Generaciones', enun='Clasifica: votar, recibir atención médica, vivir en un medio ambiente sano.',
             sol='<p>Civiles, sociales, solidaridad.</p><p class="sol-ok">Votar: 1.ª generación; sanidad: 2.ª; medio ambiente: 3.ª.</p>'),
        dict(t='Límites', enun='¿La libertad de expresión permite insultar o amenazar a alguien?',
             sol='<p>Los derechos tienen límites.</p><p class="sol-ok">No: termina donde empieza el derecho al honor y a la seguridad de los demás.</p>'),
    ],
    test=[
        dict(q='La Declaración Universal de los Derechos Humanos se aprobó en…', o=[
            ('1948', True, 'El 10 de diciembre, en la ONU.'),
            ('1789', False, 'Esa es la francesa.'),
            ('1978', False, 'Constitución española.'),
            ('1989', False, 'Derechos del Niño.')]),
        dict(q='Inalienable significa que…', o=[
            ('nadie puede renunciar a él ni arrebatarlo', True, 'Es inseparable de la persona.'),
            ('solo vale en un país', False, 'Es universal.'),
            ('se puede vender', False, 'No.'),
            ('caduca', False, 'No.')]),
        dict(q='El derecho a la educación es de…', o=[
            ('segunda generación', True, 'Económico, social y cultural.'),
            ('primera generación', False, 'No.'),
            ('tercera generación', False, 'No.'),
            ('ninguna', False, 'No.')]),
        dict(q='Defiende los derechos de la infancia…', o=[
            ('Unicef', True, 'Agencia de la ONU para la infancia.'),
            ('la OTAN', False, 'Es una alianza militar.'),
            ('el FMI', False, 'Es financiero.'),
            ('la FIFA', False, 'No.')]),
    ],
    trucos=['1789 → 1948 → 1989.', 'Generaciones: libertad, igualdad, solidaridad.', 'Universal, inalienable, indivisible.'],
    errores=['Pensar que los derechos no tienen límites.', 'Confundir la Declaración de 1948 con la de 1789.', 'Creer que en los países ricos no se vulneran.'],
    videos=[('AN4pfLBZFeI', 'La Declaración Universal de los Derechos Humanos en dos minutos', 'Amnistía Internacional España')],
    mas=r'''<p>Lee los 30 artículos de la Declaración Universal en la web de la ONU (naciones unidas, en español) y elige uno. Busca una noticia actual en la que se defienda o se vulnere.</p>''',
)
