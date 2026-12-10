from svgs import *
from ._fig import tabla


def figs():
    b = arrow_defs()
    b += line(10, 70, 60, 70, FG, 2, arrow=True) + txt(30, 60, 'r(t)', FG, 13)
    b += f'<circle cx="74" cy="70" r="14" fill="none" stroke="{FG}" stroke-width="2"/>' + txt(74, 75, 'Σ', FG, 14) + txt(56, 92, '−', C4, 16, 'middle', True) + txt(62, 58, '+', C6, 14)
    b += line(88, 70, 120, 70, FG, 2, arrow=True) + txt(104, 60, 'e', FG, 12)
    b += f'<rect x="120" y="50" width="100" height="40" rx="5" fill="{AC}" opacity=".15" stroke="{AC}"/>' + txt(170, 75, 'Controlador', AC, 12, 'middle', True)
    b += line(220, 70, 250, 70, FG, 2, arrow=True)
    b += f'<rect x="250" y="50" width="90" height="40" rx="5" fill="{C2}" opacity=".15" stroke="{C2}"/>' + txt(295, 75, 'Actuador', C2, 12, 'middle', True)
    b += line(340, 70, 370, 70, FG, 2, arrow=True)
    b += f'<rect x="370" y="50" width="80" height="40" rx="5" fill="{C3}" opacity=".15" stroke="{C3}"/>' + txt(410, 75, 'Planta', C3, 12, 'middle', True)
    b += line(450, 70, 500, 70, FG, 2, arrow=True) + txt(490, 60, 'c(t)', FG, 13)
    b += line(475, 70, 475, 140, FG, 2) + line(475, 140, 330, 140, FG, 2, arrow=True)
    b += f'<rect x="220" y="122" width="110" height="36" rx="5" fill="{C4}" opacity=".15" stroke="{C4}"/>' + txt(275, 145, 'Sensor (H)', C4, 12, 'middle', True)
    b += line(220, 140, 74, 140, FG, 2) + line(74, 140, 74, 86, FG, 2, arrow=True)
    f1 = svg(510, 170, b, 'Sistema de control en lazo cerrado')
    rows = [('Serie', 'G = G₁·G₂', AC), ('Paralelo', 'G = G₁ ± G₂', C2), ('Realimentación negativa', 'M = G/(1 + G·H)', C3),
            ('Estabilidad', 'todos los polos con parte real negativa', C4), ('Error a escalón (tipo 0)', 'e = 1/(1 + Kp), Kp = G(0)·H(0)', C5), ('Controlador PID', 'proporcional + integral + derivativo', C6)]
    f2 = tabla(rows, x2=150, size=12, label='Álgebra de bloques')
    return [('Lazo cerrado', f1, 'El sensor mide la salida y el comparador la resta de la consigna: el controlador actúa según el error.'),
            ('Álgebra de bloques', f2, 'Simplificar un diagrama de bloques es aplicar estas tres reglas paso a paso.')]


T = dict(
    n=11, id='control', titulo='Sistemas de control', bloque='Sistemas automáticos', saberes=['F1'],
    objetivo='Distinguir sistemas de control en lazo abierto y cerrado, identificar sus elementos, obtener la función de transferencia de diagramas de bloques, analizar la estabilidad de sistemas sencillos y calcular el error en régimen permanente.',
    flash=[
        'Lazo abierto: la salida no influye en la acción (tostadora). Lazo cerrado: se mide la salida y se corrige (termostato).',
        'Función de transferencia: G(s) = Salida(s)/Entrada(s), con condiciones iniciales nulas.',
        'Realimentación negativa: M(s) = G(s)/(1 + G(s)·H(s)).',
        'Estable si todos los polos (raíces del denominador de M) tienen parte real negativa.',
        'Ganancia estática: M(0). Error a escalón unitario con H = 1: e = 1 − M(0).',
    ],
    cero=[
        'Un sistema de control hace que algo (temperatura, velocidad, nivel) alcance el valor que queremos.',
        'Si mide lo que pasa y corrige, es de lazo cerrado; si no, de lazo abierto.',
        'Los bloques se combinan como piezas: en serie se multiplican; con realimentación, una fórmula.',
    ],
    fondo=[
        ('Elementos de un sistema de control', r'''<p><b>Consigna</b> o referencia r(t) (lo que queremos), <b>comparador</b> (calcula el error e = r − b), <b>controlador</b> (decide la acción), <b>actuador</b> (motor, válvula, resistencia), <b>planta</b> o proceso (lo que se controla), <b>sensor o transductor</b> (mide la salida y la convierte en señal) y <b>perturbaciones</b>. En <b>lazo abierto</b> no hay sensor ni comparación: es sencillo y barato, pero no corrige perturbaciones (lavadora por tiempo, semáforo programado). En <b>lazo cerrado</b> la salida se realimenta: más preciso y robusto (climatización, control de crucero, riego por humedad del suelo en los invernaderos del Campo de Cartagena).</p>'''),
        ('Función de transferencia y bloques', r'''<p>Con la transformada de Laplace, las ecuaciones diferenciales del sistema se convierten en algebraicas y cada bloque se describe con su <b>función de transferencia</b> G(s) = C(s)/R(s). Reglas: bloques en <b>serie</b> se multiplican; en <b>paralelo</b> se suman (o restan); un lazo de <b>realimentación negativa</b> con G en la cadena directa y H en la de realimentación equivale a M = G/(1 + G·H) (con realimentación positiva, G/(1 − G·H)). Para simplificar diagramas complejos se trasladan puntos de suma y de bifurcación y se aplican estas reglas hasta tener un único bloque.</p>'''),
        ('Estabilidad', r'''<p>Un sistema es <b>estable</b> si ante una entrada acotada la salida queda acotada. Basta mirar los <b>polos</b> de la función de transferencia en lazo cerrado (raíces de la ecuación característica 1 + G·H = 0): si todos tienen <b>parte real negativa</b>, es estable; si alguno es positivo, inestable; si hay polos imaginarios puros, oscila (críticamente estable). La realimentación puede estabilizar un proceso inestable eligiendo bien la ganancia K, o desestabilizar uno estable si la ganancia es excesiva.</p>'''),
        ('Respuesta y controladores', r'''<p>Para un sistema de primer orden M(s) = K/(τs + 1), la respuesta a un escalón unitario es c(t) = K(1 − e^(−t/τ)): llega al 63 % del valor final en t = τ y prácticamente al 100 % en 4-5τ. El <b>valor final</b> es M(0) (teorema del valor final). El <b>error estacionario</b> con H = 1 es e = 1 − M(0). Controladores: <b>P</b> (proporcional: reduce el error pero no lo anula en sistemas tipo 0), <b>PI</b> (el término integral anula el error), <b>PD</b> (anticipa y amortigua), <b>PID</b> (combina los tres; es el más usado en la industria).</p>
<div class="box trap"><b>Cuidado</b> El signo del comparador importa: con realimentación negativa el denominador es 1 + GH. Y los polos se calculan en lazo cerrado, no en G.</div>'''),
    ],
    reel='t-t11-control', sim=('lazo', 'Respuesta de un lazo cerrado', 'Ajusta la ganancia K y la constante de tiempo τ de una planta de primer orden y compara la respuesta en lazo abierto y en lazo cerrado.'),
    ejemplos=[
        dict(t='Realimentación', enun=r'''<p>Una planta G(s) = 10/(s + 2) se realimenta con H(s) = 1. Calcula M(s), la ganancia estática, el error ante un escalón unitario y la estabilidad.</p>''',
             sol=r'''<p>M = G/(1 + G) = 10/(s + 2 + 10) = <b>10/(s + 12)</b>. M(0) = 10/12 = <b>0,833</b>. Error = 1 − 0,833 = <b>0,167</b> (16,7 %). Polo en s = −12: <b>estable</b>, con constante de tiempo 1/12 s.</p>'''),
        dict(t='Bloques', enun=r'''<p>Dos bloques en serie G₁ = 2 y G₂ = 5/(s + 1), con realimentación negativa H = 0,2. Calcula la función de transferencia.</p>''',
             sol=r'''<p>Serie: G = 10/(s + 1). M = G/(1 + G·H) = [10/(s + 1)] / [1 + 2/(s + 1)] = <b>10/(s + 3)</b>. Ganancia estática 10/3 = 3,33.</p>'''),
        dict(t='Estabilizar', enun=r'''<p>Una planta inestable G(s) = K/(s − 1) se realimenta con H = 1. ¿Para qué valores de K es estable el lazo cerrado?</p>''',
             sol=r'''<p>M = K/(s − 1 + K). Polo en s = 1 − K. Estable si 1 − K &lt; 0 → <b>K &gt; 1</b>. La realimentación estabiliza la planta si la ganancia es suficiente.</p>'''),
    ],
    test=[
        dict(q='Un termostato de calefacción es un sistema…', o=[
            ('De lazo cerrado', True, 'Mide la temperatura y corrige.'),
            ('De lazo abierto', False, 'Tiene realimentación.'),
            ('Sin control', False, 'No.'),
            ('Inestable', False, 'No tiene por qué.')]),
        dict(q='Con realimentación negativa, M =', o=[
            ('G/(1 + GH)', True, 'Fórmula fundamental.'),
            ('G/(1 − GH)', False, 'Realimentación positiva.'),
            ('G·H', False, 'Lazo abierto.'),
            ('G + H', False, 'No.')]),
        dict(q='Un sistema es estable si sus polos en lazo cerrado…', o=[
            ('Tienen todos parte real negativa', True, 'Semiplano izquierdo.'),
            ('Son positivos', False, 'Inestable.'),
            ('Son imaginarios puros', False, 'Oscila.'),
            ('Son nulos', False, 'No.')]),
        dict(q='El término integral de un PID sirve para…', o=[
            ('Anular el error en régimen permanente', True, 'Acumula el error.'),
            ('Anticiparse a los cambios', False, 'Derivativo.'),
            ('Medir la salida', False, 'Sensor.'),
            ('Aumentar la perturbación', False, 'No.')]),
    ],
    trucos=['Simplifica primero lo que esté en serie, después los lazos.', 'Valor final = M(0): sustituye s = 0.', 'Para la estabilidad, iguala a cero el denominador de M.'],
    errores=['Calcular los polos de G en lugar de los de M.', 'Olvidar H en el denominador.', 'Confundir el sensor con el actuador.'],
    videos=[('zJ5TP_kkT2E', 'Tipos de sistemas de control automático', 'Guillermo A. Pennesi')],
    mas=r'''<p>Lee el artículo <a href="https://es.wikipedia.org/wiki/Sistema_de_control" rel="noopener" target="_blank">Sistema de control</a> de Wikipedia y busca ejemplos en tu casa: nevera, cisterna, horno.</p>''',
)
