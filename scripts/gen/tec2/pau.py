"""Examen tipo PAU de Tecnología e Ingeniería II (Región de Murcia). Enunciados y soluciones de elaboración propia,
con la estructura de los exámenes de Murcia de 2025: bloque I con dos apartados de cuestiones (IA e IB, se responde
una de cada uno, 1,25 p) y bloque II con cuatro problemas (se responden tres, 2,5 p). NO es un examen oficial."""

TITULO = 'Examen tipo PAU de Murcia resuelto'
INTRO = 'En la PAU de Tecnología e Ingeniería II de Murcia hay <b>8 preguntas</b> y respondes <b>5</b>. En el <b>bloque I</b> (2,5 p) hay dos apartados, <b>IA</b> e <b>IB</b>, con dos cuestiones cada uno: eliges <b>una de cada apartado</b> (1,25 p cada una). En el <b>bloque II</b> (7,5 p) hay <b>cuatro problemas</b> y resuelves <b>tres</b> (2,5 p cada uno). Si respondes más preguntas de las pedidas, solo se corrigen las primeras. Puedes usar calculadora no programable.'
AVISO = 'Los enunciados y las soluciones son <b>de elaboración propia</b>: siguen la estructura y los temas habituales de la PAU de Murcia, pero no son un examen oficial. Consulta en tu centro o en la web de la Universidad de Murcia los criterios del año en curso.'
VERIFICADO = ' y la estructura se ha contrastado con el examen de la convocatoria ordinaria de 2025'

FUENTES = [
    ('Examen oficial PAU 2026, junio', 'https://www.examenesdepau.com/examen/murcia-tecnologia-e-ingenieria-ebau-2026-ordinaria/7p10hV/'),
    ('Examen oficial PAU 2026, julio', 'https://www.examenesdepau.com/examen/murcia-tecnologia-e-ingenieria-ebau-2026-extraordinaria/U8Df4n/'),
    ('PAU 2025 ordinaria de Tecnología e Ingeniería II de Murcia (examenesdepau.com)', 'https://www.examenesdepau.com/examen/murcia-tecnologia-e-ingenieria-ebau-2025-ordinaria/FRArJt/'),
    ('Qué suele caer en Tecnología e Ingeniería II en Murcia (apren.ai)', 'https://apren.ai/selectividad-pau-3/pau-murcia-228/asignatura/tecnologia-e-ingenieria-ii-905372/que-cae'),
]

NOTA = 'Bloque I: una cuestión de IA y una de IB (1,25 p cada una) · Bloque II: tres problemas de cuatro (2,5 p cada uno).'

M1 = dict(id='modelo1', nombre='Modelo 1', nota=NOTA, q=[
    dict(id='IA1', pre='Bloque I · IA · cuestión 1 (1,25 p)', t='Temple y revenido', temas='3',
         enun=r'''<p>Explica en qué consisten el <b>temple</b> y el <b>revenido</b> de un acero: qué se hace, qué estructura se obtiene y para qué sirve cada uno. ¿Por qué casi siempre se hacen uno detrás del otro?</p>''',
         sol=r'''<p><b>Temple</b>: se calienta el acero hasta la zona de austenita (unos 30-50 °C por encima de la temperatura crítica), se mantiene para que se homogeneice y se enfría <b>muy rápido</b> (agua, aceite). La austenita no tiene tiempo de transformarse en ferrita y perlita y se forma <b>martensita</b>: muy dura y resistente, pero frágil y con tensiones internas.</p>
<p><b>Revenido</b>: después del temple se calienta a una temperatura <b>inferior a la crítica</b> (entre unos 200 y 650 °C) y se enfría despacio. Reduce las tensiones y la fragilidad a cambio de perder algo de dureza: aumenta la <b>tenacidad</b>.</p>
<p>Se hacen juntos porque una pieza solo templada (un muelle, una herramienta) podría romperse con un golpe; el revenido busca el equilibrio entre dureza y tenacidad. Al conjunto se le llama <b>bonificado</b>.</p>'''),
    dict(id='IA2', pre='Bloque I · IA · cuestión 2 (1,25 p)', t='Ensayo Brinell', temas='2',
         enun=r'''<p>En un ensayo Brinell se usa una bola de 10 mm de diámetro y una carga de 3000 kp. La huella tiene 3,5 mm de diámetro. a) Calcula la dureza Brinell. b) ¿Por qué se elige la carga en función del material?</p>''',
         sol=r'''<p><b>a)</b> HB = 2F / [πD·(D − √(D² − d²))] = 6000 / [π·10·(10 − √(100 − 12,25))] = 6000 / [31,416·(10 − 9,367)] = 6000 / 19,87 ≈ <b>302 HB</b> (kp/mm²).</p>
<p><b>b)</b> Para que la huella tenga un tamaño adecuado (entre 0,25·D y 0,5·D): se usa la constante de ensayo K = F/D² (30 para aceros, 10 para cobres, 5 para aluminios…). Con una carga excesiva en un material blando la bola se hundiría demasiado; con una carga pequeña en uno duro la huella sería difícil de medir.</p>'''),
    dict(id='IB1', pre='Bloque I · IB · cuestión 1 (1,25 p)', t='Lazo abierto y lazo cerrado', temas='11',
         enun=r'''<p>Explica la diferencia entre un sistema de control en <b>lazo abierto</b> y en <b>lazo cerrado</b>. Dibuja el diagrama de bloques de un lazo cerrado nombrando cada elemento y pon un ejemplo de cada tipo.</p>''',
         sol=r'''<p>En <b>lazo abierto</b> la salida no influye en la acción de control: el sistema actúa según una consigna o un tiempo y no comprueba el resultado. Ejemplo: una tostadora con temporizador o un riego que se enciende a las 7 h dure lo que dure la lluvia.</p>
<p>En <b>lazo cerrado</b> un <b>sensor</b> mide la salida, el <b>comparador</b> la resta de la consigna (error), el <b>controlador</b> decide la acción y el <b>actuador</b> la aplica a la <b>planta</b>. Ejemplo: el termostato de un aire acondicionado o el control de crucero de un coche. Diagrama: consigna → (⊕) → controlador → actuador → planta → salida, con el sensor llevando la salida de vuelta al comparador con signo −.</p>
<p>El lazo cerrado corrige perturbaciones (una ventana abierta, una cuesta) y es más preciso, pero es más caro y puede volverse inestable si se ajusta mal.</p>'''),
    dict(id='IB2', pre='Bloque I · IB · cuestión 2 (1,25 p)', t='Simplificación de una función lógica', temas='10',
         enun=r'''<p>Simplifica por Karnaugh la función F(a, b, c) = Σm(1, 3, 5, 6, 7) e impleméntala con puertas lógicas.</p>''',
         sol=r'''<p>Unos en 001, 011, 101, 110 y 111. En el mapa se forman dos grupos: los cuatro minterms con <b>c = 1</b> (1, 3, 5, 7) dan <b>c</b>; la pareja 6-7 (a = 1, b = 1) da <b>a·b</b>.</p>
<p><b>F = c + a·b</b>. Se implementa con una puerta AND de dos entradas (a, b) y una OR que suma su salida con c. Comprobación: m6 = 110 → a·b = 1 → F = 1 ✓; m2 = 010 → 0 + 0 = 0 ✓.</p>'''),
    dict(id='P1', pre='Bloque II · problema 1 (2,5 p)', t='Barra de acero a tracción', temas='1, 2',
         enun=r'''<p>Una barra de acero de 12 mm de diámetro y 1,5 m de longitud soporta una carga de tracción de 20 kN. El acero tiene E = 210 GPa y límite elástico 275 MPa. Calcula: a) la tensión; b) el alargamiento; c) el coeficiente de seguridad; d) el diámetro mínimo para trabajar con un coeficiente de seguridad de 2.</p>''',
         sol=r'''<p><b>a)</b> S = π·12²/4 = 113,1 mm² → σ = 20 000/113,1 = <b>176,8 MPa</b>.</p>
<p><b>b)</b> ε = σ/E = 176,8/210 000 = 8,42·10⁻⁴ → ΔL = ε·L = 8,42·10⁻⁴·1500 = <b>1,26 mm</b>.</p>
<p><b>c)</b> n = 275/176,8 = <b>1,56</b>.</p>
<p><b>d)</b> σ_adm = 275/2 = 137,5 MPa → S ≥ 20 000/137,5 = 145,5 mm² → d ≥ √(4·145,5/π) = 13,6 mm: se elegiría una barra de <b>14 mm</b>.</p>'''),
    dict(id='P2', pre='Bloque II · problema 2 (2,5 p)', t='Motor de cuatro tiempos', temas='6',
         enun=r'''<p>Un motor de gasolina de cuatro tiempos y 4 cilindros tiene un calibre de 76 mm, una carrera de 88 mm y una relación de compresión de 10,5. A 4500 rpm da un par de 140 N·m. Calcula: a) la cilindrada unitaria y total; b) el volumen de la cámara de combustión; c) la potencia en kW y en CV; d) el rendimiento del ciclo Otto ideal (γ = 1,4) y las explosiones por minuto.</p>''',
         sol=r'''<p><b>a)</b> Vu = π·7,6²/4·8,8 = <b>399,2 cm³</b>; VT = 4·399,2 = <b>1597 cm³</b>.</p>
<p><b>b)</b> rc = (Vu + Vc)/Vc → Vc = Vu/(rc − 1) = 399,2/9,5 = <b>42,0 cm³</b>.</p>
<p><b>c)</b> ω = 2π·4500/60 = 471,2 rad/s → P = M·ω = 140·471,2 = <b>65,97 kW</b> = 65 973/736 = <b>89,6 CV</b>.</p>
<p><b>d)</b> η = 1 − 1/rc^(γ−1) = 1 − 1/10,5^0,4 = <b>0,610</b> (61 %). En cuatro tiempos cada cilindro explota una vez cada dos vueltas: 4·4500/2 = <b>9000 explosiones/min</b>.</p>'''),
    dict(id='P3', pre='Bloque II · problema 3 (2,5 p)', t='Cilindro neumático de doble efecto', temas='8',
         enun=r'''<p>Un cilindro de doble efecto tiene un émbolo de 63 mm, un vástago de 20 mm y una carrera de 250 mm. Trabaja a 6 bar (relativos) y hace 12 ciclos por minuto. Despreciando rozamientos, calcula: a) las fuerzas de avance y retroceso; b) el consumo de aire libre por minuto (presión atmosférica 1,013 bar); c) dibuja un circuito que lo gobierne con una válvula 5/2 accionada por pulsador y retorno por muelle.</p>''',
         sol=r'''<p><b>a)</b> 6 bar = 0,6 N/mm². A_avance = π·63²/4 = 3117 mm² → F = 0,6·3117 = <b>1870 N</b>. A_retroceso = π·(63² − 20²)/4 = 2803 mm² → F = <b>1682 N</b>.</p>
<p><b>b)</b> Volumen por ciclo (avance + retroceso) a 6 bar: (3117 + 2803)·250 = 1,48·10⁶ mm³ = 1,48 L. Expresado como aire libre: 1,48·(6 + 1,013)/1,013 = 10,25 L. Por minuto: 12·10,25 = <b>123 L/min</b>.</p>
<p><b>c)</b> Fuente de aire con unidad de mantenimiento → válvula 5/2 (pulsador / muelle) → sus dos salidas a las dos cámaras del cilindro. Al pulsar, el aire entra por detrás y el vástago avanza; al soltar, el muelle devuelve la válvula y el cilindro retrocede. Con reguladoras de caudal unidireccionales se controlaría la velocidad.</p>'''),
    dict(id='P4', pre='Bloque II · problema 4 (2,5 p)', t='Circuito RLC serie', temas='9',
         enun=r'''<p>Un circuito serie con R = 30 Ω, L = 0,2 H y C = 80 μF se conecta a 230 V y 50 Hz. Calcula: a) las reactancias y la impedancia; b) la intensidad y el factor de potencia; c) las potencias activa, reactiva y aparente; d) la frecuencia de resonancia.</p>''',
         sol=r'''<p><b>a)</b> ω = 314,16 rad/s. X_L = ωL = <b>62,83 Ω</b>; X_C = 1/(ωC) = <b>39,79 Ω</b>; X = 23,04 Ω (inductivo). Z = √(30² + 23,04²) = <b>37,83 Ω</b>.</p>
<p><b>b)</b> I = 230/37,83 = <b>6,08 A</b>. cos φ = R/Z = 30/37,83 = <b>0,793</b> (φ = 37,5°, la corriente va retrasada).</p>
<p><b>c)</b> P = I²R = <b>1109 W</b>; Q = I²X = <b>852 var</b>; S = V·I = <b>1398 VA</b>. Comprobación: √(1109² + 852²) ≈ 1398 ✓.</p>
<p><b>d)</b> f₀ = 1/(2π√(LC)) = 1/(2π√(0,2·80·10⁻⁶)) = <b>39,8 Hz</b>.</p>'''),
])

M2 = dict(id='modelo2', nombre='Modelo 2', nota=NOTA, q=[
    dict(id='IA1', pre='Bloque I · IA · cuestión 1 (1,25 p)', t='Regla de la palanca', temas='3',
         enun=r'''<p>Una aleación A-B con un 40 % de B está a una temperatura en la que coexisten líquido y sólido α. A esa temperatura el líquido tiene un 30 % de B y el sólido un 55 % de B. a) Calcula el porcentaje de cada fase. b) Si la aleación pesa 2 kg, ¿cuántos kilos de B hay en el sólido?</p>''',
         sol=r'''<p><b>a)</b> %L = (C_α − C₀)/(C_α − C_L) = (55 − 40)/(55 − 30) = 15/25 = <b>60 %</b>; %α = (40 − 30)/25 = <b>40 %</b>.</p>
<p><b>b)</b> Sólido: 0,40·2 = 0,8 kg, con un 55 % de B → <b>0,44 kg de B</b>. Comprobación: en el líquido hay 1,2·0,30 = 0,36 kg; 0,44 + 0,36 = 0,80 kg = 40 % de 2 kg ✓.</p>'''),
    dict(id='IA2', pre='Bloque I · IA · cuestión 2 (1,25 p)', t='Ensayo Charpy', temas='2',
         enun=r'''<p>En un ensayo Charpy el péndulo, de 20 kg, se suelta desde 1 m de altura y, tras romper la probeta, sube hasta 0,45 m. La sección de la probeta en la entalla es de 0,8 cm². Calcula la energía absorbida y la resiliencia. ¿Qué indica un valor bajo?</p>''',
         sol=r'''<p>E = m·g·(h₀ − h₁) = 20·9,81·0,55 = <b>107,9 J</b>. Resiliencia ρ = E/S = 107,9/0,8 = <b>134,9 J/cm²</b>.</p>
<p>Un valor bajo indica un material <b>frágil</b>: absorbe poca energía antes de romper por un golpe. Por eso se mide a varias temperaturas: algunos aceros pasan a comportarse como frágiles con el frío.</p>'''),
    dict(id='IB1', pre='Bloque I · IB · cuestión 1 (1,25 p)', t='Sensores, actuadores e histéresis', temas='11, 12',
         enun=r'''<p>En un invernadero del Campo de Cartagena se quiere automatizar la ventilación. Indica qué sensor y qué actuador usarías, explica por qué conviene usar <b>histéresis</b> y propón unos umbrales razonables.</p>''',
         sol=r'''<p><b>Sensor</b>: de temperatura (una sonda NTC, un termopar o un sensor digital tipo DHT/DS18B20). <b>Actuador</b>: un motor que abre las ventanas cenitales o un ventilador, mandados por un relé o un PLC.</p>
<p>Con un solo umbral (por ejemplo, 26 °C) el sistema encendería y apagaría continuamente en torno a ese valor, desgastando motores y relés. Con <b>histéresis</b> se usan dos umbrales: abrir por encima de <b>28 °C</b> y cerrar por debajo de <b>24 °C</b>. Entre ambos valores el actuador mantiene su estado anterior.</p>'''),
    dict(id='IB2', pre='Bloque I · IB · cuestión 2 (1,25 p)', t='Alarma con puertas lógicas', temas='10',
         enun=r'''<p>Una alarma (F) suena si la puerta está abierta (a = 1) con el sistema conectado (b = 1), o si se detecta humo (c = 1) en cualquier caso. Escribe la tabla de verdad y la función, e impleméntala solo con puertas NAND.</p>''',
         sol=r'''<p>F = 1 en las filas 001, 011, 101, 110 y 111: <b>F = a·b + c</b>.</p>
<p>Con NAND: por De Morgan, F = <span style="text-decoration:overline">(a·b)̄ · c̄</span>. Se necesita una NAND con a y b, una NAND usada como inversor para c (sus dos entradas unidas) y una NAND final con las dos salidas: <b>3 puertas NAND</b>.</p>'''),
    dict(id='P1', pre='Bloque II · problema 1 (2,5 p)', t='Viga biapoyada', temas='4',
         enun=r'''<p>Una viga biapoyada de 6 m soporta una carga repartida de 4 kN/m en toda su longitud y una carga puntual de 18 kN a 2 m del apoyo A. Calcula: a) las reacciones; b) los esfuerzos cortantes y dibuja su diagrama; c) el momento flector máximo y dónde se produce.</p>''',
         sol=r'''<p><b>a)</b> ΣM_A = 0: R_B·6 = 18·2 + 4·6·3 = 36 + 72 → <b>R_B = 18 kN</b>. ΣF = 0: R_A = 18 + 24 − 18 = <b>24 kN</b>.</p>
<p><b>b)</b> Tramo 0 ≤ x &lt; 2: V = 24 − 4x (de 24 a 16 kN). En x = 2 la carga puntual baja el cortante a −2 kN. Tramo 2 &lt; x ≤ 6: V = 6 − 4x (de −2 a −18 kN = −R_B ✓).</p>
<p><b>c)</b> El cortante cambia de signo en x = 2 m → M_máx = 24·2 − 4·2²/2 = 48 − 8 = <b>40 kN·m</b> en <b>x = 2 m</b>, bajo la carga puntual.</p>'''),
    dict(id='P2', pre='Bloque II · problema 2 (2,5 p)', t='Bomba de calor', temas='7',
         enun=r'''<p>Una vivienda en Murcia se calienta con una bomba de calor que debe aportar 8 kW cuando el exterior está a 3 °C y el interior a 21 °C. La máquina real tiene un COP igual al 40 % del de Carnot. Calcula: a) el COP ideal y el real; b) la potencia eléctrica; c) el coste de 10 horas de funcionamiento a 0,15 €/kWh; d) el calor tomado del aire exterior.</p>''',
         sol=r'''<p><b>a)</b> T₁ = 294,15 K, T₂ = 276,15 K. COP ideal = T₁/(T₁ − T₂) = 294,15/18 = <b>16,3</b>; COP real = 0,4·16,34 = <b>6,54</b>.</p>
<p><b>b)</b> W = Q₁/COP = 8/6,54 = <b>1,22 kW</b>.</p>
<p><b>c)</b> E = 1,22·10 = 12,2 kWh → coste = 12,2·0,15 ≈ <b>1,84 €</b>.</p>
<p><b>d)</b> Q₂ = Q₁ − W = 8 − 1,22 = <b>6,78 kW</b>: la mayor parte del calor sale gratis del aire de fuera.</p>'''),
    dict(id='P3', pre='Bloque II · problema 3 (2,5 p)', t='Central térmica', temas='5',
         enun=r'''<p>Una central de ciclo de vapor trabaja entre una caldera a 540 °C y un condensador a 40 °C. Da 200 MW eléctricos con un rendimiento global del 38 %. a) ¿Qué rendimiento máximo permitiría el segundo principio? b) Calcula el calor aportado y el cedido al foco frío. c) Si quema gas natural (poder calorífico 50 MJ/kg), ¿cuántos kilos por segundo consume?</p>''',
         sol=r'''<p><b>a)</b> η_Carnot = 1 − 313,15/813,15 = <b>0,615</b> (61,5 %). El real (38 %) es bastante menor por las irreversibilidades.</p>
<p><b>b)</b> Q₁ = P/η = 200/0,38 = <b>526,3 MW</b>; Q₂ = 526,3 − 200 = <b>326,3 MW</b>, que se lleva el agua de refrigeración.</p>
<p><b>c)</b> ṁ = 526,3 MJ/s / 50 MJ/kg = <b>10,5 kg/s</b> (unas 38 toneladas por hora).</p>'''),
    dict(id='P4', pre='Bloque II · problema 4 (2,5 p)', t='Sistema de control', temas='11',
         enun=r'''<p>Un sistema tiene la función de transferencia G(s) = 8/(s + 2) en la cadena directa y un sensor H(s) = 0,5 en la realimentación negativa. a) Calcula la función de transferencia en lazo cerrado. b) ¿Es estable? c) Calcula el valor final de la salida ante un escalón unitario. d) Repite a) y c) con realimentación unitaria y compara el error.</p>''',
         sol=r'''<p><b>a)</b> M = G/(1 + G·H) = [8/(s + 2)] / [1 + 4/(s + 2)] = <b>8/(s + 6)</b>.</p>
<p><b>b)</b> Polo en s = −6, con parte real negativa: <b>estable</b>.</p>
<p><b>c)</b> Teorema del valor final: y(∞) = lím s·M(s)·(1/s) = M(0) = 8/6 = <b>1,33</b>.</p>
<p><b>d)</b> Con H = 1: M = 8/(s + 10) → y(∞) = 0,8 → error = 1 − 0,8 = <b>0,2</b> (20 %). En el caso a) el sensor mide la mitad de la salida, así que el sistema la lleva a un valor mayor que la consigna: lo que se iguala a la consigna es H·y = 0,67, no y.</p>'''),
])

EXAMENES = [M1, M2]
