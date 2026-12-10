from svgs import *
from ._fig import tabla


def figs():
    rows = [('Autonomía', 'respetar las decisiones informadas del paciente', AC), ('Beneficencia', 'buscar su bien', C2), ('No maleficencia', 'no causar daño', C3), ('Justicia', 'repartir recursos con equidad', C4)]
    f1 = tabla(rows, x2=150, size=13, label='Principios de la bioética')
    rows = [('Bioética', 'eutanasia, edición genética, trasplantes', AC), ('Ética ambiental', 'cambio climático, Mar Menor, generaciones futuras', C2), ('Ética animal', 'Singer: el sufrimiento animal cuenta', C3),
            ('Ética de la empresa', 'responsabilidad social, consumo justo', C4), ('Ética del cuidado', 'Gilligan: atención a las relaciones y la vulnerabilidad', C5), ('Feminismo', 'igualdad, crítica de la desigualdad de género', C6)]
    f2 = tabla(rows, x2=150, size=12.5, label='Campos de la ética aplicada')
    return [('Bioética', f1, 'Los cuatro principios guían a los comités de ética de los hospitales.'),
            ('Ética aplicada', f2, 'La ética aplicada lleva las teorías a problemas concretos de hoy.')]


T = dict(
    n=9, id='aplicada', titulo='Ética aplicada: bioética, ambiente y cuidados', bloque='Acción y creación', saberes=['C2'],
    objetivo='Aplicar las teorías éticas a problemas actuales: bioética, ética ambiental y animal, ética del cuidado, feminismo y consumo responsable, argumentando con rigor.',
    flash=[
        'Bioética: autonomía, beneficencia, no maleficencia y justicia.',
        'Ética ambiental: responsabilidad con la naturaleza y las generaciones futuras (Hans Jonas).',
        'Singer: el sufrimiento de los animales tiene relevancia moral.',
        'Ética del cuidado (Gilligan): atención y relaciones, no solo reglas abstractas.',
        'Feminismo: igualdad de derechos y crítica de la desigualdad.',
    ],
    cero=[
        'La medicina, el medio ambiente o el consumo plantean dilemas morales nuevos.',
        'El Mar Menor es un caso cercano de responsabilidad ambiental.',
        'Decidir qué compramos o comemos también tiene dimensión ética.',
    ],
    fondo=[
        ('Bioética', r'''<p>Surgió en el siglo XX ante los avances médicos. Sus <b>cuatro principios</b>: <b>autonomía</b> (consentimiento informado), <b>beneficencia</b>, <b>no maleficencia</b> y <b>justicia</b>. Temas: eutanasia (regulada en España desde 2021), aborto, donación de órganos (España es líder mundial en trasplantes), edición genética (CRISPR), experimentación.</p>'''),
        ('Ética ambiental y animal', r'''<p>Hans <b>Jonas</b> formuló un principio de responsabilidad: actúa de modo que los efectos de tu acción sean compatibles con la permanencia de una vida humana auténtica en la Tierra. Debatimos sobre el cambio climático, la biodiversidad y casos como el del <b>Mar Menor</b>, al que una ley de 2022 reconoció personalidad jurídica, la primera en Europa para un ecosistema. Peter <b>Singer</b> defiende que el sufrimiento de cualquier ser sensible cuenta moralmente y critica el especismo.</p>'''),
        ('Ética del cuidado y feminismo', r'''<p>Carol <b>Gilligan</b> criticó que las teorías morales solo valoren la justicia abstracta y propuso una <b>ética del cuidado</b> centrada en las relaciones, la empatía y la vulnerabilidad. El <b>feminismo</b> denuncia la desigualdad entre hombres y mujeres: Mary Wollstonecraft (siglo XVIII) defendió la educación de las mujeres; Simone de <b>Beauvoir</b> escribió que «no se nace mujer: se llega a serlo», señalando el peso de la cultura.</p>'''),
        ('Consumo y empresa', r'''<p>Comprar es también votar: el comercio justo, la explotación laboral en otros países, la moda rápida o el desperdicio de alimentos son problemas éticos. Las empresas tienen una <b>responsabilidad social</b> más allá del beneficio.</p>
<div class="box trap"><b>Cuidado</b> En una disertación de ética aplicada no basta con opinar: identifica el principio en juego y da argumentos a favor y en contra.</div>'''),
    ],
    reel='fi1-t9-aplicada', sim=('bioetica', 'Comité de bioética', 'Analiza casos clínicos y ambientales: elige qué principio está en juego en cada uno.'),
    ejemplos=[
        dict(t='Principios', enun='Un paciente adulto rechaza una transfusión por sus creencias. ¿Qué principios chocan?',
             sol=r'''<p class="sol-ok">Autonomía (su decisión) frente a beneficencia (salvarle la vida). En adultos capaces suele prevalecer la autonomía.</p>'''),
        dict(t='Mar Menor', enun='¿Por qué reconocer personalidad jurídica al Mar Menor es un debate de ética ambiental?',
             sol=r'''<p>Supone que un ecosistema tiene valor propio y derechos que pueden defenderse en los tribunales, no solo valor para los humanos.</p><p class="sol-ok">Pasa de una visión antropocéntrica a otra que reconoce valor a la naturaleza.</p>'''),
        dict(t='Singer', enun='¿Qué es el especismo?',
             sol=r'''<p class="sol-ok">Discriminar a los seres solo por su especie, sin atender a su capacidad de sufrir (Singer lo compara con el racismo).</p>'''),
    ],
    test=[
        dict(q='El consentimiento informado protege el principio de…', o=[('autonomía', True, 'El paciente decide.'), ('justicia', False, 'Reparto.'), ('beneficencia', False, 'Bien.'), ('no maleficencia', False, 'No dañar.')]),
        dict(q='La ética del cuidado se asocia a…', o=[('Gilligan', True, 'Relaciones y empatía.'), ('Kant', False, 'No.'), ('Bentham', False, 'No.'), ('Jonas', False, 'Responsabilidad.')]),
        dict(q='El principio de responsabilidad hacia las generaciones futuras es de…', o=[('Hans Jonas', True, 'Ética ambiental.'), ('Singer', False, 'Animales.'), ('Beauvoir', False, 'Feminismo.'), ('Mill', False, 'No.')]),
        dict(q='«No se nace mujer: se llega a serlo» es de…', o=[('Simone de Beauvoir', True, 'El segundo sexo, 1949.'), ('Wollstonecraft', False, 'S. XVIII.'), ('Gilligan', False, 'No.'), ('Arendt', False, 'No.')]),
    ],
    trucos=['Identifica qué principios entran en conflicto.', 'Usa casos de Murcia: Mar Menor, agua, agricultura.', 'Da argumentos de ambos lados y concluye.'],
    errores=['Limitarse a opinar sin argumentos.', 'Confundir beneficencia y no maleficencia.', 'Olvidar a los afectados que no pueden hablar (animales, futuras generaciones).'],
    videos=[('R4AYJlQuVO4', '¿Qué es la bioética?', 'Top Doctors LATAM')],
    mas=r'''<p>Investiga la Iniciativa Legislativa Popular que dio personalidad jurídica al Mar Menor en 2022. ¿Qué argumentos se dieron a favor y en contra?</p>''',
)
