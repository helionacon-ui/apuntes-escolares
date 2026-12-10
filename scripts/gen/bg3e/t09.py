from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Masculino', 'testículos (espermatozoides y testosterona), conductos, próstata, pene', AC), ('Femenino', 'ovarios (óvulos y hormonas), trompas, útero, vagina', C4),
            ('Gametos', 'células con la mitad de cromosomas (23)', C2), ('Pubertad', 'entre los 9 y los 15 años aprox.: cambios físicos y emocionales', C3)]
    f1 = tabla(rows, x2=110, size=12.5, label='Aparatos reproductores')
    f2 = flujo([('Fecundación', ['en la trompa', 'cigoto (46)'], AC), ('Implantación', ['en el útero', '≈ 1 semana'], C2), ('Embarazo', ['embrión → feto', '≈ 40 semanas'], C3),
                ('Parto', ['dilatación,', 'expulsión, alumbramiento'], C4), ('Lactancia', ['la leche', 'protege al bebé'], C5)], label='Del cigoto al nacimiento', bw=104, h=72)
    return [('Los aparatos reproductores', f1, 'Los ovarios y los testículos fabrican los gametos y las hormonas sexuales.'),
            ('Una nueva vida', f2, 'El embarazo se cuenta desde la última menstruación y dura unas 40 semanas.')]


T = dict(
    n=9, id='reproduccion', titulo='La reproducción humana', bloque='El cuerpo humano', saberes=['C4', 'D2'],
    objetivo='Describir los aparatos reproductores, los cambios de la pubertad, el ciclo menstrual, la fecundación, el embarazo y el parto, y conocer la salud sexual: métodos anticonceptivos, prevención de infecciones y respeto.',
    flash=[
        'Gametos: espermatozoides y óvulos, con 23 cromosomas.',
        'Ciclo menstrual: unos 28 días (variable); ovulación hacia la mitad.',
        'Fecundación en la trompa → cigoto → implantación en el útero.',
        'Embarazo: unas 40 semanas; la placenta alimenta al feto.',
        'El preservativo es el único método que también previene las infecciones de transmisión sexual.',
    ],
    cero=[
        'La reproducción permite que la especie continúe.',
        'En la pubertad el cuerpo madura y empieza a fabricar gametos.',
        'Cada persona cambia a su propio ritmo: no hay una edad «correcta».',
    ],
    fondo=[
        ('Pubertad y ciclo menstrual', r'''<p>La hipófisis activa las gónadas y aparecen los <b>caracteres sexuales secundarios</b>: vello, cambio de voz, desarrollo de las mamas, estirón… El <b>ciclo menstrual</b> prepara el útero para un posible embarazo: si no hay fecundación, el endometrio se desprende y se produce la <b>menstruación</b>. Los ciclos irregulares son normales en los primeros años.</p>'''),
        ('Fecundación y embarazo', r'''<p>Un espermatozoide se une al óvulo en la <b>trompa de Falopio</b> y se forma el <b>cigoto</b>, con 46 cromosomas. Se divide y se implanta en el útero. Hasta la semana 8 se llama <b>embrión</b>; después, <b>feto</b>. La <b>placenta</b> y el cordón umbilical aportan nutrientes y oxígeno. El tabaco, el alcohol y otras drogas atraviesan la placenta y dañan al feto. El <b>parto</b> tiene tres fases: dilatación, expulsión y alumbramiento (salida de la placenta).</p>'''),
        ('Salud sexual', r'''<p>La sexualidad incluye emociones, afectos y respeto, no solo reproducción. El <b>consentimiento</b> es imprescindible. Métodos anticonceptivos: de barrera (preservativo), hormonales, DIU… Solo el <b>preservativo</b> protege además de las infecciones de transmisión sexual (VIH, clamidia, VPH…). La vacuna del VPH se ofrece en la adolescencia. Ante dudas, los centros de salud tienen consultas para jóvenes.</p>
<div class="box trap"><b>Cuidado</b> Las píldoras anticonceptivas no protegen de las infecciones de transmisión sexual.</div>'''),
    ],
    reel='bg3-t9-reproduccion', sim=('embarazo', 'Semana a semana', 'Mueve la semana de embarazo: verás el tamaño aproximado del embrión o feto, una comparación con una fruta de la huerta y lo que se desarrolla.'),
    ejemplos=[
        dict(t='Cromosomas', enun='¿Cuántos cromosomas tienen un óvulo, un espermatozoide y un cigoto humanos?',
             sol='<p>Los gametos tienen la mitad.</p><p class="sol-ok">23, 23 y 46.</p>'),
        dict(t='Recorrido', enun='Ordena: implantación, ovulación, fecundación, formación del embrión.',
             sol='<p>Primero sale el óvulo.</p><p class="sol-ok">Ovulación → fecundación → implantación → embrión.</p>'),
        dict(t='Prevención', enun='¿Qué método previene a la vez el embarazo y las infecciones de transmisión sexual?',
             sol='<p>Solo los de barrera impiden el contacto.</p><p class="sol-ok">El preservativo.</p>'),
    ],
    test=[
        dict(q='¿Dónde se produce normalmente la fecundación?', o=[
            ('en la trompa de Falopio', True, 'Luego el cigoto baja al útero.'),
            ('en el útero', False, 'Ahí se implanta.'),
            ('en el ovario', False, 'Ahí madura el óvulo.'),
            ('en la vagina', False, 'No.')]),
        dict(q='La placenta…', o=[
            ('aporta nutrientes y oxígeno al feto', True, 'Y retira sus desechos.'),
            ('fabrica óvulos', False, 'Eso es el ovario.'),
            ('es un hueso', False, 'No.'),
            ('solo existe tras el parto', False, 'Se expulsa en el alumbramiento.')]),
        dict(q='La menstruación es…', o=[
            ('el desprendimiento del endometrio', True, 'Si no hay fecundación.'),
            ('la ovulación', False, 'No.'),
            ('la fecundación', False, 'No.'),
            ('una enfermedad', False, 'Es un proceso normal.')]),
        dict(q='Protege de las infecciones de transmisión sexual…', o=[
            ('el preservativo', True, 'Método de barrera.'),
            ('la píldora', False, 'Solo evita el embarazo.'),
            ('el DIU', False, 'Solo evita el embarazo.'),
            ('ninguno', False, 'El preservativo sí.')]),
    ],
    trucos=['Gametos = mitad; cigoto = completo.', 'Embrión hasta la semana 8, feto después.', 'Respeto y consentimiento siempre.'],
    errores=['Pensar que la fecundación ocurre en el útero.', 'Creer que cualquier anticonceptivo protege de las ITS.', 'Comparar tu ritmo de desarrollo con el de otros.'],
    videos=[('R5XutdqTt4E', 'La función de reproducción: la reproducción humana', 'Elisa Gómez')],
    mas=r'''<p>Busca información fiable (por ejemplo, en la web del Ministerio de Sanidad) sobre la vacuna del VPH: qué previene y a qué edad se administra en la Región de Murcia.</p>''',
)
