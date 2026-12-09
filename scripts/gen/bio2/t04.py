from svgs import *
from ._fig import tabla


def figs():
    b = ''
    b += f'<circle cx="60" cy="80" r="26" fill="{C4}" opacity=".18" stroke="{C4}" stroke-width="2"/>' + txt(60, 85, 'fosfato', C4, 11.5, 'middle', True)
    b += f'<polygon points="140,58 180,58 192,92 160,112 128,92" fill="{AC}" opacity=".16" stroke="{AC}" stroke-width="2"/>' + txt(160, 88, 'pentosa', AC, 11.5, 'middle', True)
    b += f'<rect x="230" y="56" width="92" height="48" rx="8" fill="{C6}" opacity=".16" stroke="{C6}" stroke-width="2"/>' + txt(276, 80, 'base', C6, 12, 'middle', True) + txt(276, 96, 'nitrogenada', C6, 10.5)
    b += line(86, 80, 128, 80, FG, 2) + line(192, 80, 230, 80, FG, 2)
    b += txt(107, 70, "C5'", MU, 10) + txt(211, 70, "C1'", MU, 10)
    b += txt(107, 130, 'éster', MU, 10.5) + txt(211, 130, 'N-glucosídico', MU, 10.5)
    b += f'<rect x="120" y="148" width="212" height="26" rx="6" fill="{MU}" opacity=".08"/>' + txt(226, 166, 'pentosa + base = nucleósido', FG, 11.5, 'middle', True)
    b += txt(380, 60, 'Purinas', C3, 11.5, 'middle', True) + txt(380, 76, 'A, G', FG, 11.5) + txt(380, 104, 'Pirimidinas', C5, 11.5, 'middle', True) + txt(380, 120, 'C, T (ADN), U (ARN)', FG, 10.5)
    f1 = svg(440, 190, b, 'Estructura de un nucleótido: fosfato unido al carbono 5 de la pentosa y base nitrogenada unida al carbono 1')
    rows = [('ADN', 'doble hélice; guarda la información', C4),
            ('ARNm', 'copia de un gen para el ribosoma', AC),
            ('ARNt', 'trébol: anticodón + aminoácido', C6),
            ('ARNr', 'forma los ribosomas', C3),
            ('Otros ARN', 'regulan genes; ribozimas', MU),
            ('Nucleótidos libres', 'ATP, NAD⁺, FAD, AMPc', C5)]
    f2 = tabla(rows, x2=130, size=11.5, label='Tipos de ácidos nucleicos y nucleótidos con sus funciones')
    return [('El nucleótido', f1, 'Los nucleótidos se unen por enlaces fosfodiéster entre el carbono 3′ de uno y el 5′ del siguiente.'),
            ('ADN y ARN', f2, 'El ADN guarda la información; los ARN la expresan.')]


T = dict(
    n=4, id='acidos-nucleicos', titulo='Ácidos nucleicos', bloque='Biomoléculas', saberes=['A4'],
    objetivo='Describir los nucleótidos y el enlace fosfodiéster, el modelo de doble hélice del ADN y los tipos y funciones del ARN, y aplicar la complementariedad de bases.',
    flash=[
        'Nucleótido = fosfato + pentosa (ribosa o desoxirribosa) + base nitrogenada.',
        'Enlace fosfodiéster 5′→3′; enlace N-glucosídico entre pentosa y base.',
        'ADN (Watson y Crick, 1953): dos cadenas antiparalelas y complementarias; A=T (2 puentes de H), G≡C (3).',
        'Regla de Chargaff: en el ADN bicatenario A = T y G = C, así que A + G = T + C.',
        'ARN: monocatenario, ribosa y uracilo. Tipos: mensajero, transferente, ribosómico y reguladores.',
    ],
    cero=[
        'El ADN es el libro de instrucciones de la célula, escrito con solo cuatro letras: A, T, G y C.',
        'Las dos hebras del ADN encajan como una cremallera: frente a cada A hay una T y frente a cada G hay una C.',
        'El ARN es una copia de trabajo de un trozo del libro que sale del núcleo para fabricar proteínas.',
    ],
    fondo=[
        ('Nucleótidos', r'''<p>Un <b>nucleótido</b> tiene tres partes: una <b>pentosa</b> (ribosa en el ARN, desoxirribosa en el ADN), una <b>base nitrogenada</b> unida al carbono 1′ por enlace N-glucosídico, y uno o varios <b>grupos fosfato</b> unidos al carbono 5′ por enlace éster. Las bases son <b>púricas</b> (adenina y guanina, dos anillos) o <b>pirimidínicas</b> (citosina, timina y uracilo, un anillo). Pentosa + base = <b>nucleósido</b>. Algunos nucleótidos actúan solos: el <b>ATP</b> es la moneda energética, el NAD⁺, el NADP⁺ y el FAD transportan electrones, y el AMP cíclico es un segundo mensajero hormonal.</p>'''),
        ('El ADN', r'''<p>Los nucleótidos se unen por <b>enlaces fosfodiéster</b> entre el –OH del carbono 3′ de uno y el fosfato del carbono 5′ del siguiente, formando un esqueleto azúcar-fosfato con un extremo 5′ y otro 3′. El modelo de <b>doble hélice</b> (Watson y Crick, 1953, con los datos de difracción de Rosalind Franklin y las reglas de Chargaff) dice que el ADN tiene dos cadenas <b>antiparalelas</b> (una 5′→3′ y la otra 3′→5′) enrolladas en hélice dextrógira, con las bases hacia dentro unidas por puentes de hidrógeno según la <b>complementariedad</b> A–T y G–C. Cada vuelta mide unos 3,4 nm y contiene unos 10 pares de bases. En los eucariotas el ADN se asocia a <b>histonas</b> y forma nucleosomas (cromatina), que se compactan hasta formar los cromosomas. El calor separa las dos cadenas (<b>desnaturalización</b>); cuanto más G-C, más temperatura hace falta, porque G≡C tiene tres puentes de hidrógeno.</p>
<div class="box trap"><b>Cuidado</b> La regla de Chargaff (A = T, G = C) solo vale para ADN bicatenario. En el ARN o en virus de ADN monocatenario no se cumple.</div>'''),
        ('Los ARN', r'''<p>El ARN es casi siempre <b>monocatenario</b>, lleva ribosa y uracilo en lugar de timina, y puede plegarse sobre sí mismo formando zonas de doble cadena. El <b>ARN mensajero</b> copia la información de un gen; en eucariotas lleva una caperuza en 5′ y una cola de poli-A en 3′. El <b>ARN transferente</b> tiene forma de hoja de trébol, un <b>anticodón</b> y el extremo 3′ (CCA) donde se une el aminoácido. El <b>ARN ribosómico</b>, con proteínas, forma los ribosomas y cataliza el enlace peptídico (es una ribozima). Además hay ARN pequeños que regulan la expresión de los genes.</p>'''),
    ],
    reel='b-t4-nucleicos', sim=('complementaria', 'Taller de cadenas', 'Escribe un fragmento de ADN y el simulador construye la cadena complementaria, el ARN que se transcribiría, la proporción de G + C y comprueba la regla de Chargaff.'),
    ejemplos=[
        dict(t='Problema', enun=r'''<p>Un ADN bicatenario tiene un 22 % de adenina. Calcula el porcentaje de las otras bases.</p>''',
             sol=r'''<p>Por complementariedad, T = A = <b>22 %</b>. Entre las dos suman 44 %, así que G + C = 56 %, y como G = C, cada una es <b>28 %</b>. Comprobación: 22 + 22 + 28 + 28 = 100.</p>'''),
        dict(t='Problema', enun=r'''<p>Escribe la cadena complementaria de 5′-ATGCCGTTA-3′ e indica sus extremos.</p>''',
             sol=r'''<p>Se cambia cada base por su complementaria y se respeta el antiparalelismo: frente a 5′-ATGCCGTTA-3′ queda <b>3′-TACGGCAAT-5′</b>. Si se escribe, como es costumbre, de 5′ a 3′, se lee al revés: <b>5′-TAACGGCAT-3′</b>.</p>'''),
        dict(t='Interpreta', enun=r'''<p>Se analizan dos ácidos nucleicos: X tiene A = 30 %, T = 30 %, G = 20 %, C = 20 %; Y tiene A = 25 %, U = 35 %, G = 15 %, C = 25 %. ¿Qué son?</p>''',
             sol=r'''<p><b>X</b> tiene timina y cumple A = T y G = C: es <b>ADN bicatenario</b>. <b>Y</b> tiene uracilo, así que es <b>ARN</b>; además A ≠ U y G ≠ C, lo que confirma que es monocatenario.</p>'''),
    ],
    test=[
        dict(q='¿Qué base no está en el ADN?', o=[
            ('Uracilo', True, 'Es propia del ARN.'),
            ('Timina', False, 'Está en el ADN.'),
            ('Adenina', False, 'Está en los dos.'),
            ('Citosina', False, 'Está en los dos.')]),
        dict(q='En la doble hélice, G y C se unen por…', o=[
            ('Tres puentes de hidrógeno', True, 'A y T por dos.'),
            ('Dos puentes de hidrógeno', False, 'Eso es A-T.'),
            ('Un enlace fosfodiéster', False, 'Ese enlace une nucleótidos de la misma cadena.'),
            ('Un enlace peptídico', False, 'No.')]),
        dict(q='«Antiparalelas» significa que…', o=[
            ('Las dos cadenas van en sentidos opuestos (5′→3′ y 3′→5′)', True, 'Clave para la replicación.'),
            ('Las cadenas son idénticas', False, 'Son complementarias, no idénticas.'),
            ('No están enrolladas', False, 'No.'),
            ('Solo una tiene fosfato', False, 'No.')]),
        dict(q='El anticodón está en el…', o=[
            ('ARN transferente', True, 'Reconoce el codón del ARNm.'),
            ('ARN mensajero', False, 'El ARNm tiene codones.'),
            ('ARN ribosómico', False, 'No.'),
            ('ADN', False, 'No.')]),
    ],
    trucos=['Púricas: «Agua Pura» → A, G.', 'Complementaria: cambia las letras Y da la vuelta a los extremos.', 'Más G-C, más difícil separar las cadenas.'],
    errores=['Escribir la cadena complementaria con los extremos 5′ y 3′ en el mismo lado.', 'Aplicar Chargaff a un ARN.', 'Confundir nucleósido con nucleótido.'],
    videos=[('Po4A6piDhbM', 'ADN', 'KhanAcademyEspañol')],
    mas=r'''<p>El <a href="https://www.ncbi.nlm.nih.gov/" rel="noopener" target="_blank">NCBI</a> (en inglés) guarda las secuencias de ADN de miles de especies. Busca «insulin human» en su sección Nucleotide y verás un gen real escrito con A, T, G y C.</p>''',
)
