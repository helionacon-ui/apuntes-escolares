from svgs import *
from ._fig import tabla


def figs():
    b = arrow_defs()
    b += f'<rect x="10" y="20" width="190" height="170" rx="16" fill="{C6}" opacity=".10" stroke="{C6}"/>' + txt(105, 40, 'Fase luminosa', C6, 13, 'middle', True) + txt(105, 56, 'membrana del tilacoide', MU, 10.5)
    b += f'<rect x="240" y="20" width="190" height="170" rx="16" fill="{C4}" opacity=".10" stroke="{C4}"/>' + txt(335, 40, 'Fase oscura (Calvin)', C4, 13, 'middle', True) + txt(335, 56, 'estroma', MU, 10.5)
    b += txt(105, 84, 'luz + H₂O', FG, 12, 'middle', True) + line(105, 90, 105, 112, FG, 1.5, arrow=True) + txt(105, 128, 'fotosistemas II y I', AC, 11.5, 'middle', True)
    b += line(105, 136, 105, 158, FG, 1.5, arrow=True) + txt(105, 176, 'O₂ (se libera)', C5, 11.5, 'middle', True)
    b += line(200, 92, 240, 92, C3, 2.5, arrow=True) + txt(220, 84, 'ATP', C3, 11, 'middle', True) + line(200, 120, 240, 120, C3, 2.5, arrow=True) + txt(220, 112, 'NADPH', C3, 10.5, 'middle', True)
    b += line(240, 150, 200, 150, MU, 1.5, '4 3', arrow=True) + txt(220, 166, 'ADP, NADP⁺', MU, 9.5, 'middle')
    b += txt(335, 84, 'CO₂ + RuBP', FG, 12, 'middle', True) + line(335, 90, 335, 112, FG, 1.5, arrow=True) + txt(335, 128, 'RuBisCO', AC, 11.5, 'middle', True)
    b += line(335, 136, 335, 158, FG, 1.5, arrow=True) + txt(335, 176, 'glúcidos (G3P → glucosa)', C5, 11, 'middle', True)
    f1 = svg(440, 200, b, 'Las dos fases de la fotosíntesis: la luminosa produce ATP, NADPH y oxígeno; la oscura los usa para fijar CO2 en el ciclo de Calvin')
    rows = [('Intensidad de luz', 'aumenta la velocidad hasta saturar', C3),
            ('Concentración de CO₂', 'aumenta hasta un máximo', AC),
            ('Temperatura', 'óptimo; con calor se desnaturalizan las enzimas', C4),
            ('Agua', 'si falta, se cierran los estomas y entra menos CO₂', C6),
            ('Concentración de O₂', 'mucho O₂ favorece la fotorrespiración', C5),
            ('Longitud de onda', 'más eficaz en azul y rojo; poco en verde', MU)]
    f2 = tabla(rows, x2=170, size=11.5, label='Factores que influyen en la velocidad de la fotosíntesis')
    return [('Dos fases conectadas', f1, 'La fase oscura no necesita luz directamente, pero depende del ATP y el NADPH de la fase luminosa.'),
            ('Factores limitantes', f2, 'La velocidad la marca el factor que está más lejos de su óptimo.')]


T = dict(
    n=8, id='fotosintesis', titulo='Anabolismo: fotosíntesis y quimiosíntesis', bloque='Metabolismo', saberes=['D2'],
    objetivo='Explicar la fase luminosa (fotofosforilación acíclica y cíclica) y la fase oscura (ciclo de Calvin) de la fotosíntesis, los factores que influyen en ella y la quimiosíntesis.',
    flash=[
        'Ecuación global: 6 CO₂ + 12 H₂O + luz → C₆H₁₂O₆ + 6 O₂ + 6 H₂O.',
        'Fase luminosa (tilacoides): fotólisis del agua, liberación de O₂, ATP y NADPH. Fotosistemas I (P700) y II (P680).',
        'El O₂ que se libera procede del agua, no del CO₂.',
        'Ciclo de Calvin (estroma): la RuBisCO fija CO₂ a la ribulosa-1,5-bisfosfato; por cada CO₂, 3 ATP y 2 NADPH.',
        'Quimiosíntesis: bacterias que obtienen energía oxidando sustancias inorgánicas (nitrificantes, sulfobacterias).',
    ],
    cero=[
        'Las plantas fabrican su propia comida con luz, agua y el CO₂ del aire. De paso, sueltan el oxígeno que respiramos.',
        'Primero capturan la energía de la luz en forma de ATP; después usan esa energía para convertir el CO₂ en azúcar.',
        'Casi toda la materia orgánica del planeta, incluida la de tu bocadillo, empezó como CO₂ atrapado por una planta o un alga.',
    ],
    fondo=[
        ('La fase luminosa', r'''<p>Ocurre en la membrana de los <b>tilacoides</b>. Los pigmentos (clorofilas a y b, carotenoides) se agrupan en <b>fotosistemas</b> con una antena que capta la luz y un centro de reacción: <b>PSII (P680)</b> y <b>PSI (P700)</b>. En la <b>fotofosforilación acíclica</b> la luz excita el PSII, que cede electrones a una cadena de transporte; el PSII repone sus electrones rompiendo agua (<b>fotólisis</b>), y así se libera <b>O₂</b>. Los electrones llegan al PSI, que vuelve a excitarse y los cede al NADP⁺, que se reduce a <b>NADPH</b>. A la vez se bombean H⁺ al interior del tilacoide y la <b>ATP sintasa</b> fabrica ATP. En la <b>fotofosforilación cíclica</b> solo actúa el PSI: los electrones vuelven a él y se obtiene ATP, pero ni NADPH ni O₂; sirve para ajustar la proporción de ATP que necesita el ciclo de Calvin.</p>'''),
        ('La fase oscura o ciclo de Calvin', r'''<p>Ocurre en el <b>estroma</b>. La enzima <b>RuBisCO</b> une el CO₂ a la ribulosa-1,5-bisfosfato (5 C); el compuesto de 6 C se rompe en dos moléculas de 3-fosfoglicerato. Con ATP y NADPH se reducen a <b>gliceraldehído-3-fosfato</b> (G3P). Parte del G3P sale del ciclo para formar glucosa, sacarosa o almidón; el resto regenera la ribulosa-1,5-bisfosfato gastando más ATP. Para fabricar una glucosa hacen falta 6 vueltas: 18 ATP y 12 NADPH. Además de glúcidos, la planta usa la energía de la fase luminosa para incorporar nitrógeno (de los nitratos) y azufre a sus moléculas.</p>
<div class="box trap"><b>Cuidado</b> «Fase oscura» no significa que ocurra de noche: ocurre de día, a la vez que la luminosa, porque necesita su ATP y su NADPH.</div>'''),
        ('Factores, fotorrespiración y quimiosíntesis', r'''<p>La velocidad de la fotosíntesis depende de la <b>luz</b>, el <b>CO₂</b>, la <b>temperatura</b>, el <b>agua</b> y el <b>O₂</b>: cuando abunda el O₂ y escasea el CO₂, la RuBisCO fija O₂ (<b>fotorrespiración</b>) y se pierde eficacia. Las plantas C4 (maíz) y CAM (cactus, chumberas) tienen mecanismos que concentran CO₂ y ahorran agua, una ventaja en climas secos como el del sureste. La <b>quimiosíntesis</b> la hacen bacterias que oxidan compuestos inorgánicos para obtener ATP y NADH, y fijan CO₂ con el ciclo de Calvin: las <b>nitrificantes</b> (NH₃ → NO₂⁻ → NO₃⁻), imprescindibles en el ciclo del nitrógeno, las sulfobacterias o las ferrobacterias.</p>
<p>En el <b>Mar Menor</b> el exceso de nutrientes (nitratos) provocó en los últimos años una proliferación de fitoplancton que enturbió el agua; al morir y descomponerse esa materia orgánica se consumió el oxígeno del fondo y hubo episodios de mortandad de peces, como los de 2019 y 2021.</p>'''),
    ],
    reel='b-t8-fotosintesis', sim=('fotosintesis', 'Factores limitantes', 'Mueve la intensidad de luz, el CO₂ y la temperatura y observa la curva de velocidad de la fotosíntesis. El simulador te dice qué factor está limitando en cada momento.'),
    ejemplos=[
        dict(t='Experimento', enun=r'''<p>Se riegan plantas con agua marcada con ¹⁸O y se les da CO₂ normal. ¿Dónde aparecerá el isótopo? ¿Qué demuestra?</p>''',
             sol=r'''<p>Aparece en el <b>O₂ liberado</b>. Demuestra que el oxígeno procede de la <b>fotólisis del agua</b> en la fase luminosa, no del CO₂. Si se marcara el CO₂, el ¹⁸O aparecería en los glúcidos y en parte del agua producida.</p>'''),
        dict(t='Gráfica', enun=r'''<p>Una gráfica muestra que la velocidad de fotosíntesis aumenta con la luz hasta un valor y luego se mantiene constante; con más CO₂ la meseta es más alta. Interprétala.</p>''',
             sol=r'''<p>Al principio el factor limitante es la <b>luz</b>: más luz, más ATP y NADPH, más velocidad. En la meseta la luz ya no limita: el factor limitante pasa a ser el <b>CO₂</b> (o la temperatura). Por eso, al aumentar el CO₂ la meseta sube: se puede fijar más CO₂ en el ciclo de Calvin con el ATP y el NADPH disponibles.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>Compara la fotofosforilación acíclica y la cíclica.</p>''',
             sol=r'''<p>La <b>acíclica</b> usa los dos fotosistemas, rompe agua, libera O₂ y produce ATP y NADPH. La <b>cíclica</b> usa solo el PSI; los electrones vuelven al mismo fotosistema, así que no se rompe agua, no se libera O₂ ni se forma NADPH: solo se produce ATP. Sirve para aportar el ATP extra que necesita el ciclo de Calvin.</p>'''),
    ],
    test=[
        dict(q='El O₂ de la fotosíntesis procede…', o=[
            ('Del agua', True, 'Fotólisis.'),
            ('Del CO₂', False, 'Error clásico.'),
            ('De la glucosa', False, 'No.'),
            ('De la clorofila', False, 'No.')]),
        dict(q='La RuBisCO…', o=[
            ('Fija el CO₂ a la ribulosa-1,5-bisfosfato', True, 'Primer paso del ciclo de Calvin.'),
            ('Rompe el agua', False, 'Eso lo hace el PSII.'),
            ('Fabrica ATP', False, 'Eso es la ATP sintasa.'),
            ('Está en el tilacoide', False, 'Está en el estroma.')]),
        dict(q='En la fotofosforilación cíclica se produce…', o=[
            ('Solo ATP', True, 'Ni NADPH ni O₂.'),
            ('ATP, NADPH y O₂', False, 'Eso es la acíclica.'),
            ('Glucosa', False, 'No.'),
            ('NADPH', False, 'No.')]),
        dict(q='Las bacterias nitrificantes son…', o=[
            ('Quimiosintéticas', True, 'Oxidan amoniaco y nitritos.'),
            ('Fotosintéticas', False, 'No usan luz.'),
            ('Heterótrofas fermentadoras', False, 'No.'),
            ('Parásitas', False, 'No.')]),
    ],
    trucos=['Luminosa: entra luz y agua, sale O₂, ATP y NADPH.', 'Calvin: entra CO₂, ATP y NADPH, sale azúcar.', 'Factor limitante = el que más falta.'],
    errores=['Decir que la fase oscura ocurre de noche.', 'Afirmar que el O₂ viene del CO₂.', 'Olvidar que las plantas también respiran.'],
    videos=[('d2DB-kWxg-w', 'Fotosíntesis: fase luminosa y oscura, ciclo de Calvin', 'A Cierta Ciencia'), ('Dvm3hdlWr80', 'Fotosíntesis: ciclo de Calvin', 'KhanAcademyEspañol')],
    mas=r'''<p>El <a href="https://canalmarmenor.carm.es/" rel="noopener" target="_blank">Canal Mar Menor</a> de la Comunidad Autónoma publica datos de la laguna, como la clorofila y el oxígeno del agua. Busca cómo cambian después de las lluvias torrenciales.</p>''',
)
