from svgs import *
from ._fig import tabla


def figs():
    rows = [('Meristemos', 'crecimiento: células que se dividen', C6), ('Protectores', 'epidermis, súber (corcho)', MU), ('Parénquima', 'fotosíntesis, reserva', C3),
            ('Xilema', 'savia bruta: agua y sales, hacia arriba', AC), ('Floema', 'savia elaborada: azúcares, a toda la planta', C5), ('Sostén', 'colénquima y esclerénquima', C4)]
    f1 = tabla(rows, x2=120, size=13, label='Tejidos vegetales')
    rows = [('Absorción', 'raíz: pelos absorbentes', C2), ('Transporte', 'transpiración-cohesión-tensión', AC), ('Fotosíntesis', '6 CO₂ + 6 H₂O + luz → glucosa + 6 O₂', C6),
            ('Intercambio de gases', 'estomas', C3), ('Hormonas', 'auxinas, giberelinas, etileno', C4)]
    f2 = tabla(rows, x2=170, size=13, label='Fisiología vegetal')
    return [('Tejidos', f1, 'Xilema y floema forman los haces vasculares.'),
            ('Funciones', f2, 'La transpiración tira del agua desde las raíces.')]


T = dict(
    n=11, id='plantas', titulo='Histología y fisiología vegetal', bloque='Fisiología e histología vegetal', saberes=['F1'],
    objetivo='Identificar los tejidos vegetales y explicar la nutrición (absorción, transporte, fotosíntesis), la relación (hormonas y tropismos) y la reproducción de las plantas.',
    flash=[
        'Savia bruta por el xilema (raíz → hojas); savia elaborada por el floema.',
        'Fotosíntesis: fase luminosa (tilacoides) y fase oscura o ciclo de Calvin (estroma).',
        'Estomas: regulan el intercambio de gases y la transpiración.',
        'Hormonas: auxinas (crecimiento, fototropismo), giberelinas, citoquininas, etileno, ácido abscísico.',
        'Reproducción: alternancia de generaciones; en angiospermas, flor, doble fecundación, fruto y semilla.',
    ],
    cero=[
        'Las plantas fabrican su propio alimento con luz, agua y CO₂.',
        'Tienen «tuberías» para mover el agua y los azúcares.',
        'Responden a la luz, la gravedad o el contacto.',
    ],
    fondo=[
        ('Tejidos', r'''<p>Los <b>meristemos</b> (apicales y laterales) se dividen y permiten crecer. Los <b>protectores</b> (epidermis con cutícula y estomas; súber) recubren. El <b>parénquima</b> realiza la fotosíntesis (clorofílico) o almacena. Los <b>conductores</b>: <b>xilema</b>, de células muertas lignificadas que llevan la savia bruta; <b>floema</b>, de células vivas (tubos cribosos) que llevan la elaborada. Los de <b>sostén</b>: colénquima y esclerénquima.</p>'''),
        ('Nutrición', r'''<p>La raíz absorbe agua y sales por los <b>pelos absorbentes</b>. La savia bruta sube por el xilema gracias a la <b>transpiración</b> de las hojas, que tira de la columna de agua (cohesión-tensión), y a la presión radicular. En la <b>fotosíntesis</b>, la fase luminosa capta energía, rompe el agua y libera O₂; la fase oscura (ciclo de Calvin) fija el CO₂ en azúcares. La savia elaborada se reparte por el floema. Las plantas también respiran.</p>'''),
        ('Relación', r'''<p>Las plantas responden con <b>tropismos</b> (crecimiento orientado: fototropismo, gravitropismo) y <b>nastias</b> (movimientos no orientados, como el cierre de la mimosa). Las <b>fitohormonas</b> los regulan: auxinas (alargamiento, dominancia apical), giberelinas (germinación, tallo), citoquininas (división), etileno (maduración del fruto), ácido abscísico (cierre de estomas ante la sequía).</p>'''),
        ('Reproducción', r'''<p>Asexual: esquejes, estolones, tubérculos. Sexual: alternancia de generaciones (esporofito y gametofito). En las <b>angiospermas</b>, la flor produce polen y óvulos; tras la polinización (viento, insectos) ocurre la <b>doble fecundación</b> (embrión y endospermo); el ovario forma el <b>fruto</b> y el óvulo, la <b>semilla</b>. En la huerta de Murcia, el limonero se propaga por injerto.</p>
<div class="box trap"><b>Cuidado</b> Las plantas también respiran, de día y de noche; la fotosíntesis solo ocurre con luz.</div>'''),
    ],
    reel='bg1-t11-plantas', sim=('fotosintesis', 'Factores de la fotosíntesis', 'Cambia la luz, el CO₂ y la temperatura: verás la velocidad de la fotosíntesis y cuál es el factor limitante.'),
    ejemplos=[
        dict(t='Factor limitante', enun='Una planta de invernadero recibe mucha luz pero el CO₂ está bajo. ¿Qué conviene aumentar?',
             sol=r'''<p class="sol-ok">El CO₂: es el factor limitante; más luz no aumentaría la velocidad.</p>'''),
        dict(t='Etileno', enun='¿Por qué un plátano maduro hace madurar antes a los demás si se guardan juntos?',
             sol=r'''<p class="sol-ok">Libera etileno, una hormona gaseosa que acelera la maduración.</p>'''),
        dict(t='Transporte', enun='¿Qué ocurre con el transporte de savia bruta si se cierran los estomas por la sequía?',
             sol=r'''<p class="sol-ok">Disminuye la transpiración, que es el motor principal, y el ascenso de agua se ralentiza.</p>'''),
    ],
    test=[
        dict(q='La savia bruta circula por…', o=[('el xilema', True, 'De la raíz a las hojas.'), ('el floema', False, 'Elaborada.'), ('el súber', False, 'Protector.'), ('el parénquima', False, 'No.')]),
        dict(q='El oxígeno de la fotosíntesis procede…', o=[('del agua', True, 'Fotólisis.'), ('del CO₂', False, 'No.'), ('de la glucosa', False, 'No.'), ('del aire', False, 'No.')]),
        dict(q='La hormona que cierra los estomas en la sequía es…', o=[('el ácido abscísico', True, 'ABA.'), ('la auxina', False, 'No.'), ('el etileno', False, 'No.'), ('la giberelina', False, 'No.')]),
        dict(q='El fruto se forma a partir…', o=[('del ovario', True, 'Tras la fecundación.'), ('del óvulo', False, 'Semilla.'), ('del polen', False, 'No.'), ('del sépalo', False, 'No.')]),
    ],
    trucos=['Xilema = agua «x» arriba; floema = «f» de fotosintatos.', 'Fase luminosa: luz y O₂; Calvin: CO₂ y azúcares.', 'Ovario → fruto; óvulo → semilla.'],
    errores=['Decir que las plantas no respiran.', 'Confundir xilema y floema.', 'Pensar que el O₂ sale del CO₂.'],
    videos=[('KeYODX4wIZA','Así circula la vida dentro de una planta','Aprende y estudia fácil')],
    mas=r'''<p>Pon un tallo de apio en agua con colorante durante unas horas y córtalo: verás los haces de xilema teñidos.</p>''',
)
