from svgs import *
from ._fig import tabla


def _caja(x, y, w, t, s, c):
    return f'<rect x="{x}" y="{y}" width="{w}" height="38" rx="8" fill="{c}" opacity=".14" stroke="{c}" stroke-width="1.5"/>' + txt(x + w / 2, y + 17, t, c, 12, 'middle', True) + txt(x + w / 2, y + 31, s, FG, 10)


def figs():
    b = arrow_defs()
    b += f'<rect x="200" y="8" width="232" height="226" rx="14" fill="{C6}" opacity=".06" stroke="{C6}" stroke-dasharray="5 4"/>' + txt(424, 26, 'mitocondria', C6, 11, 'end', True)
    b += txt(20, 26, 'citosol', MU, 11, 'start', True)
    b += _caja(20, 40, 150, 'Glucólisis', 'glucosa → 2 piruvato', AC)
    b += line(170, 59, 214, 59, FG, 2, arrow=True)
    b += _caja(216, 40, 200, 'Descarboxilación oxidativa', 'piruvato → acetil-CoA + CO₂', C3)
    b += line(316, 78, 316, 98, FG, 2, arrow=True)
    b += _caja(236, 100, 160, 'Ciclo de Krebs', 'CO₂, NADH, FADH₂, GTP', C4)
    b += line(316, 138, 316, 158, FG, 2, arrow=True)
    b += _caja(216, 160, 200, 'Cadena respiratoria', 'O₂ → H₂O · ATP sintasa', C5)
    b += line(95, 78, 95, 150, MU, 2, '5 4', arrow=True) + txt(100, 118, 'sin O₂', MU, 10.5, 'start', True)
    b += _caja(20, 152, 150, 'Fermentación', 'láctica o alcohólica', MU)
    b += txt(95, 214, 'solo 2 ATP por glucosa', MU, 10.5) + txt(316, 220, '≈ 30-32 ATP por glucosa', C5, 11.5, 'middle', True)
    f1 = svg(440, 242, b, 'Esquema del catabolismo de la glucosa: glucólisis en el citosol y, con oxígeno, ciclo de Krebs y cadena respiratoria en la mitocondria; sin oxígeno, fermentación')
    rows = [('Glucólisis', 'citosol · 2 ATP netos + 2 NADH', AC),
            ('Piruvato → acetil-CoA', 'matriz · 2 NADH + 2 CO₂', C3),
            ('Krebs (2 vueltas)', 'matriz · 6 NADH + 2 FADH₂ + 2 GTP + 4 CO₂', C4),
            ('Cadena y ATP sintasa', 'crestas · NADH ≈ 2,5 ATP; FADH₂ ≈ 1,5 ATP', C5),
            ('Total aeróbico', '≈ 30-32 ATP (libros antiguos: 36-38)', C6),
            ('Fermentación', '2 ATP; regenera NAD⁺ sin O₂', MU)]
    f2 = tabla(rows, x2=170, size=11.5, label='Balance energético del catabolismo de una molécula de glucosa')
    return [('Del azúcar al ATP', f1, 'La glucólisis es común a la respiración y a la fermentación; el oxígeno decide el camino.'),
            ('El balance', f2, 'Casi todo el ATP de la respiración se forma en la cadena respiratoria, por fosforilación oxidativa.')]


T = dict(
    n=7, id='catabolismo', titulo='Metabolismo y catabolismo: respiración y fermentación', bloque='Metabolismo', saberes=['D1'],
    objetivo='Definir metabolismo, catabolismo y anabolismo, explicar el papel del ATP y de los transportadores de electrones, y describir la glucólisis, el ciclo de Krebs, la cadena respiratoria, la β-oxidación y las fermentaciones.',
    flash=[
        'Catabolismo: degrada, oxida y libera energía. Anabolismo: construye, reduce y gasta energía.',
        'ATP: moneda energética. NAD⁺ y FAD: aceptan electrones (se reducen a NADH y FADH₂).',
        'Glucólisis (citosol): glucosa → 2 piruvato + 2 ATP + 2 NADH. No necesita O₂.',
        'Krebs (matriz) y cadena respiratoria (crestas): el O₂ es el aceptor final; la ATP sintasa usa el gradiente de H⁺ (quimiosmosis, Mitchell).',
        'Fermentación láctica (músculo, yogur) y alcohólica (levaduras, vino y pan): 2 ATP, regeneran NAD⁺.',
    ],
    cero=[
        'Comer es recargar baterías. La célula rompe la glucosa poco a poco y guarda la energía en pequeñas moléculas de ATP.',
        'Con oxígeno, la célula exprime la glucosa hasta el final y saca muchísimo ATP. Sin oxígeno solo saca un poco: fermenta.',
        'El vino de Jumilla, el pan y el yogur existen gracias a fermentaciones hechas por levaduras y bacterias.',
    ],
    fondo=[
        ('Conceptos básicos', r'''<p>El <b>metabolismo</b> es el conjunto de reacciones químicas de una célula, organizadas en <b>rutas</b> catalizadas por enzimas. El <b>catabolismo</b> degrada moléculas complejas en otras sencillas; son reacciones de oxidación que liberan energía. El <b>anabolismo</b> fabrica moléculas complejas; son reacciones de reducción que necesitan energía. El <b>ATP</b> almacena energía en sus enlaces fosfato: al hidrolizarse a ADP + Pi la libera. Se forma por <b>fosforilación a nivel de sustrato</b> (directamente en una reacción) o por <b>fosforilación oxidativa</b> (en la mitocondria, con la ATP sintasa). Según su fuente de carbono los organismos son <b>autótrofos</b> (CO₂) o <b>heterótrofos</b> (materia orgánica); según su fuente de energía, <b>fotótrofos</b> o <b>quimiótrofos</b>.</p>'''),
        ('La respiración celular', r'''<p><b>Glucólisis</b> (citosol): la glucosa (6 C) se rompe en 2 piruvatos (3 C); se gastan 2 ATP y se producen 4, con ganancia neta de <b>2 ATP y 2 NADH</b>. Con oxígeno, el piruvato entra en la mitocondria y sufre una <b>descarboxilación oxidativa</b>: se forma acetil-CoA, CO₂ y NADH. El <b>ciclo de Krebs</b> (matriz) oxida el acetilo a 2 CO₂ en cada vuelta y produce 3 NADH, 1 FADH₂ y 1 GTP. En la <b>cadena respiratoria</b> (membrana interna) los electrones del NADH y del FADH₂ pasan por una serie de transportadores hasta el <b>O₂</b>, que se reduce a agua. Esa energía bombea H⁺ al espacio intermembrana; los H⁺ vuelven a la matriz por la <b>ATP sintasa</b>, que fabrica ATP (<b>teoría quimiosmótica</b> de Mitchell). Balance: unos <b>30-32 ATP</b> por glucosa con las estimaciones actuales; muchos libros dan 36-38 con un cálculo antiguo. Usa el criterio de tu profesor.</p>
<p>Los ácidos grasos se degradan por <b>β-oxidación</b> en la matriz: cada vuelta corta dos carbonos y da acetil-CoA, NADH y FADH₂. Por eso las grasas dan más energía por gramo.</p>'''),
        ('Fermentaciones', r'''<p>Sin oxígeno, el NADH de la glucólisis no puede reoxidarse en la cadena y la glucólisis se pararía. La <b>fermentación</b> regenera el NAD⁺ usando como aceptor de electrones una molécula orgánica. En la <b>fermentación láctica</b> el piruvato se reduce a ácido láctico (bacterias del yogur, músculo con poco oxígeno). En la <b>alcohólica</b>, las levaduras (<i>Saccharomyces cerevisiae</i>) pasan el piruvato a etanol y CO₂: así se hacen el vino de las denominaciones de Jumilla, Yecla y Bullas, la cerveza y el pan (el CO₂ hace subir la masa). Solo se obtienen <b>2 ATP</b> por glucosa.</p>
<div class="box trap"><b>Cuidado</b> La fermentación no es «respiración sin oxígeno». La respiración anaerobia existe en algunas bacterias y usa una cadena de transporte con otro aceptor inorgánico (nitrato, sulfato).</div>'''),
    ],
    reel='b-t7-catabolismo', sim=('respiracion', 'Contador de energía', 'Elige el organismo y si hay oxígeno, y el simulador sigue el camino de una glucosa paso a paso: dónde ocurre cada etapa, qué produce y cuánto ATP se gana.'),
    ejemplos=[
        dict(t='Problema', enun=r'''<p>Calcula cuántos NADH y FADH₂ se obtienen en la oxidación completa de una glucosa y cuántos ATP darían en la cadena respiratoria (NADH = 2,5 ATP; FADH₂ = 1,5 ATP).</p>''',
             sol=r'''<p>NADH: 2 (glucólisis) + 2 (piruvato → acetil-CoA) + 6 (Krebs) = <b>10 NADH</b> → 25 ATP. FADH₂: <b>2</b> → 3 ATP. Más 2 ATP de la glucólisis y 2 GTP del Krebs: 25 + 3 + 4 = <b>32 ATP</b>. Si el NADH de la glucólisis entra en la mitocondria por la lanzadera del glicerol-fosfato, rinde menos y el total baja a 30.</p>'''),
        dict(t='Experimento', enun=r'''<p>Se ponen levaduras con glucosa en un recipiente cerrado. Al principio hay oxígeno y después se agota. ¿Qué productos aparecen en cada etapa? ¿Cuándo crecen más las levaduras?</p>''',
             sol=r'''<p>Con oxígeno respiran: producen <b>CO₂ y agua</b> y obtienen unos 30 ATP por glucosa, así que crecen mucho. Al agotarse el oxígeno fermentan: producen <b>etanol y CO₂</b> y solo 2 ATP por glucosa; consumen la glucosa mucho más deprisa y crecen menos. Así se hace el vino: la fermentación sigue hasta que se acaba el azúcar o el alcohol inhibe a las levaduras.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>¿Por qué se dice que el oxígeno es el aceptor final de electrones? ¿Qué pasa si falta?</p>''',
             sol=r'''<p>En la cadena respiratoria los electrones del NADH y FADH₂ pasan de un transportador a otro y al final se unen al <b>O₂</b>, que con H⁺ forma agua. Si falta oxígeno, la cadena se bloquea, no se bombean H⁺, la ATP sintasa se detiene y el NADH no se reoxida; el Krebs se para y la célula solo puede obtener ATP por glucólisis y fermentación. Algunos venenos, como el cianuro, bloquean el último complejo de la cadena con el mismo efecto.</p>'''),
    ],
    test=[
        dict(q='¿Dónde ocurre la glucólisis?', o=[
            ('En el citosol', True, 'En todas las células.'),
            ('En la matriz mitocondrial', False, 'Ahí ocurre el Krebs.'),
            ('En las crestas', False, 'Ahí está la cadena respiratoria.'),
            ('En el cloroplasto', False, 'No.')]),
        dict(q='En la fermentación alcohólica se produce…', o=[
            ('Etanol y CO₂', True, 'Levaduras.'),
            ('Ácido láctico', False, 'Eso es la láctica.'),
            ('Agua y CO₂', False, 'Eso es la respiración.'),
            ('Oxígeno', False, 'No.')]),
        dict(q='La ATP sintasa funciona gracias a…', o=[
            ('Un gradiente de protones', True, 'Teoría quimiosmótica.'),
            ('La luz', False, 'Eso es en el cloroplasto, y aun así usa un gradiente de H⁺.'),
            ('La glucólisis', False, 'No directamente.'),
            ('El CO₂', False, 'No.')]),
        dict(q='¿Para qué sirve la fermentación?', o=[
            ('Para regenerar NAD⁺ y que siga la glucólisis', True, 'Sin O₂.'),
            ('Para fabricar glucosa', False, 'No.'),
            ('Para obtener mucho ATP', False, 'Solo da 2 ATP.'),
            ('Para fijar CO₂', False, 'No.')]),
    ],
    trucos=['Sitio de cada etapa: citosol, matriz, crestas.', 'Cuenta por glucosa: multiplica por 2 desde el piruvato.', 'Sin O₂ → fermentación → 2 ATP.'],
    errores=['Decir que la glucólisis necesita oxígeno.', 'Olvidar multiplicar por dos las vueltas del ciclo de Krebs.', 'Confundir fosforilación oxidativa con fosforilación a nivel de sustrato.'],
    videos=[('614QiGdC5Io', 'Respiración celular', 'Es Ciencia')],
    mas=r'''<p>En <a href="https://es.khanacademy.org/science/biology" rel="noopener" target="_blank">Khan Academy en español</a> tienes lecciones y ejercicios sobre la respiración celular, con la glucólisis, el ciclo de Krebs y la fosforilación oxidativa paso a paso.</p>''',
)
