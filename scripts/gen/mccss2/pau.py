"""PAU de Matemáticas Aplicadas a las CC. SS. II de la Región de Murcia (2025). Enunciados redactados con
palabras propias conservando los datos; soluciones propias. Resultados comprobados en scripts/verifica_mccss2.py."""

TITULO = 'PAU de Murcia 2025 resueltas'
INTRO = 'En 2026 el examen cambia: las dos primeras preguntas son obligatorias y en la 3 y la 4 eliges la opción A o la B; cada pregunta vale entre 2 y 3 puntos. En 2025 eran cuatro apartados (álgebra, análisis, integrales y estadística) con dos cuestiones cada uno: en cada apartado contestas solo una. Solo se permiten las tablas estadísticas y una calculadora no programable ni gráfica.'
VERIFICADO = ' y cada resultado está comprobado con Python (SymPy)'

FUENTES = [
    ('Examen oficial PAU 2026, junio', 'https://www.examenesdepau.com/examen/murcia-matematicas-aplicadas-ebau-2026-ordinaria/8jJtrP/'),
    ('Examen oficial PAU 2026, julio', 'https://www.examenesdepau.com/examen/murcia-matematicas-aplicadas-ebau-2026-extraordinaria/kvwQ6t/'),
    ('PAU 2025 ordinaria (PDF)', 'https://www.ebaumatematicas.com/wp-content/uploads/2025/06/2oBachCCSS_EBAU_Murcia_2025-Ordinaria.pdf'),
    ('PAU 2025 extraordinaria (PDF)', 'https://www.ebaumatematicas.com/wp-content/uploads/2025/07/2oBachCCSS_EBAU_Murcia_2025-Extraordinaria.pdf'),
    ('Exámenes anteriores (Universidad de Murcia)', 'https://um.es/web/vic-estudios/contenido/acceso/pau/ebau-materias-coordinadores/matematicas-aplicadas-a-las-ciencias-sociales-ii/examenes-anteriores'),
]

ORD = dict(id='ord25', nombre='Junio 2025 (ordinaria)', nota='De la cuestión 3.2 recogemos solo el cálculo del área; el resto del enunciado puedes verlo en el examen original.', q=[
    dict(id='1.1', pre='Cuestión', t='Ecuación matricial y sistema', temas='1, 2', enun=r'''<p>Sean \(A=\begin{pmatrix}2&-1\\1&0\end{pmatrix}\), \(B=\begin{pmatrix}1&0\\-1&1\end{pmatrix}\), \(C=\begin{pmatrix}1&2\\0&-1\end{pmatrix}\).</p>
<p>a) Calcula \(A+B+C^2\) y \((A-B)^{-1}\). b) Resuelve \(AX-BX=A+B+C^2\). c) Resuelve el sistema \(3x+2y-z=3,\ x-y+2z=4,\ 2x+3y-z=3\).</p>''',
         sol=r'''<p>a) \(C^2=I\), así que \(A+B+C^2=\begin{pmatrix}4&-1\\0&2\end{pmatrix}\). \(A-B=\begin{pmatrix}1&-1\\2&-1\end{pmatrix}\), \(|A-B|=1\), \((A-B)^{-1}=\begin{pmatrix}-1&1\\-2&1\end{pmatrix}\).</p>
<p>b) Sacamos factor común por la izquierda: \((A-B)X=M\Rightarrow X=(A-B)^{-1}M=\begin{pmatrix}-1&1\\-2&1\end{pmatrix}\begin{pmatrix}4&-1\\0&2\end{pmatrix}\).</p>
<p>c) \(|A|=-10\neq0\): compatible determinado. Por Gauss o Cramer sale \((1,1,2)\).</p>
<p class="sol-ok">\(X=\begin{pmatrix}-4&3\\-8&4\end{pmatrix}\); sistema: \(x=1,\ y=1,\ z=2\).</p>'''),
    dict(id='1.2', pre='Cuestión', t='Programación lineal: tres fases de producción', temas='3', enun=r'''<p>Un taller fabrica dos productos, \(x\) e \(y\) unidades, que pasan por tres fases. Cada unidad de \(x\) necesita 2, 1 y 1 horas en las fases I, II y III; cada unidad de \(y\), 1, 4 y 2 horas. Hay 14, 16 y 10 horas disponibles. El beneficio es de 400 € por \(x\) y 500 € por \(y\). ¿Cuánto fabricar para maximizar el beneficio?</p>''',
         sol=r'''<p>Restricciones: \(2x+y\le14,\ x+4y\le16,\ x+2y\le10,\ x,y\ge0\). Vértices: \((0,0),(0,4),(4,3),(6,2),(7,0)\).</p>
<p>\(B=400x+500y\): 0, 2000, 3100, <b>3400</b>, 2800.</p><p class="sol-ok">6 unidades de \(x\) y 2 de \(y\): 3400 €.</p>'''),
    dict(id='2.1', pre='Cuestión', t='Estudio de una función racional', temas='4, 5', enun=r'''<p>Sea \(f(x)=\dfrac{x^2+3}{1-x}\). Halla dominio, asíntotas, intervalos de crecimiento y extremos relativos.</p>''',
         sol=r'''<p>Dominio \(\mathbb R\setminus\{1\}\). AV \(x=1\). Como \(f(x)=-x-1-\frac{4}{x-1}\), asíntota oblicua \(y=-x-1\).</p>
<p>\(f'(x)=\dfrac{-x^2+2x+3}{(1-x)^2}=0\Rightarrow x=-1,\ x=3\). Decrece en \((-\infty,-1)\cup(3,\infty)\) y crece en \((-1,1)\cup(1,3)\).</p>
<p class="sol-ok">Mínimo \((-1,2)\), máximo \((3,-6)\).</p>'''),
    dict(id='2.2', pre='Cuestión', t='Afluencia a un evento', temas='5', enun=r'''<p>El número de asistentes (en miles) a un evento \(t\) horas después de abrir es \(N(t)=\dfrac{20t}{(t+1)^2}\), \(0\le t\le5\). ¿Cuándo hay más gente y cuánta? ¿A qué ritmo cambia a las 2 horas? ¿Cuántos hay a las 3 horas?</p>''',
         sol=r'''<p>\(N'(t)=\dfrac{20(1-t)}{(t+1)^3}\): positiva antes de \(t=1\) y negativa después. Máximo en \(t=1\): \(N(1)=5\).</p>
<p>\(N'(2)=-\frac{20}{27}\approx-0{,}74\) miles por hora (baja). \(N(3)=\frac{60}{16}=3{,}75\).</p>
<p class="sol-ok">Máximo a la hora: 5000 personas; a las 2 h baja unas 740 personas/hora; a las 3 h hay 3750.</p>'''),
    dict(id='3.1', pre='Cuestión', t='Propiedades de la integral y área entre curvas', temas='6', enun=r'''<p>a) Si \(\int_0^2f(x)\,dx=4\), calcula \(\int_0^2(f(x)+3)\,dx\). b) Halla el área encerrada entre \(y=x^2\) y \(y=2x+3\).</p>''',
         sol=r'''<p>a) \(4+3\cdot2=10\). b) Cortes: \(x^2=2x+3\Rightarrow x=-1,\ 3\). Área \(=\int_{-1}^3(2x+3-x^2)\,dx=\left[x^2+3x-\frac{x^3}3\right]_{-1}^3=9+\frac53\).</p>
<p class="sol-ok">10 y \(\frac{32}{3}\) u².</p>'''),
    dict(id='3.2', pre='Cuestión', t='Área bajo una exponencial', temas='6', enun=r'''<p>Calcula el área entre \(f(x)=\frac12e^{x/2}\), el eje \(X\) y las rectas \(x=0\), \(x=4\).</p>''',
         sol=r'''<p>Una primitiva es \(e^{x/2}\) y la función es positiva: \(\left[e^{x/2}\right]_0^4=e^2-1\).</p><p class="sol-ok">\(e^2-1\approx6{,}39\) u².</p>'''),
    dict(id='4.1', pre='Cuestión', t='Encuesta con tabla de contingencia', temas='7', enun=r'''<p>En una encuesta a 1000 personas, 560 están a favor de una medida (390 mujeres y 170 hombres) y 440 en contra (160 mujeres y 280 hombres). Elegida una al azar, calcula \(P(\text{a favor})\), \(P(\text{mujer})\), \(P(\text{mujer o a favor})\) y \(P(\text{a favor}\mid\text{hombre})\).</p>''',
         sol=r'''<p>Mujeres 550, hombres 450. \(P(F)=0{,}56\), \(P(M)=0{,}55\), \(P(M\cup F)=0{,}55+0{,}56-0{,}39=0{,}72\), \(P(F|H)=\frac{170}{450}\approx0{,}3778\).</p><p class="sol-ok">0,56 · 0,55 · 0,72 · 0,3778.</p>'''),
    dict(id='4.2', pre='Cuestión', t='Intervalo de confianza y tamaño muestral', temas='8, 10', enun=r'''<p>Una variable sigue una normal con \(\sigma=12\). Una muestra de 64 da \(\bar x=70\). a) Intervalo de confianza del 95 % para \(\mu\). b) Tamaño mínimo para que, con un 98 % de confianza, el error sea menor que 4. c) Si \(\mu=71\), probabilidad de que un individuo supere 75.</p>''',
         sol=r'''<p>a) \(E=1{,}96\cdot\frac{12}{8}=2{,}94\): \((67{,}06;\ 72{,}94)\).</p><p>b) \(z=2{,}33\): \(n\ge\left(\frac{2{,}33\cdot12}{4}\right)^2=48{,}86\Rightarrow n=49\).</p>
<p>c) \(P(X&gt;75)=P(Z&gt;0{,}33)=1-0{,}6293=0{,}3707\).</p><p class="sol-ok">(67,06; 72,94) · 49 · ≈ 0,37.</p>'''),
])

EXT = dict(id='ext25', nombre='Julio 2025 (extraordinaria)', nota='Incluimos las cuestiones cuyo enunciado se lee sin ambigüedad en el PDF disponible (faltan la 1.1, la 2.1 y las primitivas de la 3.x); consulta el examen original para el resto.', q=[
    dict(id='1.2', pre='Cuestión', t='Programación lineal: una creadora de contenido', temas='3', enun=r'''<p>Una creadora de contenido publica \(x\) vídeos largos e \(y\) cortos a la semana. Gana 40 € por vídeo largo y 20 € por corto. Limitaciones: \(4x+y\le36\), \(x+2y\le20\), \(x+y\le12\), \(x,y\ge0\). Maximiza sus ingresos.</p>''',
         sol=r'''<p>Vértices: \((0,0),(9,0),(8,4),(4,8),(0,10)\). \(I=40x+20y\): 0, 360, <b>400</b>, 320, 200.</p><p class="sol-ok">8 largos y 4 cortos: 400 €.</p>'''),
    dict(id='2.2', pre='Cuestión', t='Beneficio cuadrático', temas='5', enun=r'''<p>El beneficio por vender \(x\) unidades es \(B(x)=-0{,}1x^2+144x-50000\) €. a) Calcula \(B(750)\) y \(B'(750)\) e interprétalos. b) ¿Dónde crece \(B\)? ¿Cuál es el beneficio máximo?</p>''',
         sol=r'''<p>a) \(B(750)=1750\) €; \(B'(x)=-0{,}2x+144\), \(B'(750)=-6\): vender una unidad más reduce el beneficio en unos 6 €.</p>
<p>b) \(B'=0\Rightarrow x=720\). Crece en \((0,720)\) y decrece después.</p><p class="sol-ok">Máximo con 720 unidades: \(B(720)=1840\) €.</p>'''),
    dict(id='3.1', pre='Cuestión', t='Área de una parábola', temas='6', enun=r'''<p>b) Halla el área entre \(f(x)=-x^2+4x\) y el eje \(X\).</p>''',
         sol=r'''<p>Cortes en 0 y 4, función positiva entre ellos: \(\int_0^4(-x^2+4x)\,dx=\left[-\frac{x^3}3+2x^2\right]_0^4=-\frac{64}3+32\).</p><p class="sol-ok">\(\frac{32}{3}\) u².</p>'''),
    dict(id='3.2', pre='Cuestión', t='Área en un intervalo', temas='6', enun=r'''<p>b) Halla el área entre \(f(x)=4-x^2\), el eje \(X\) y las rectas \(x=-1\), \(x=1\).</p>''',
         sol=r'''<p>Positiva en \([-1,1]\): \(\left[4x-\frac{x^3}3\right]_{-1}^1=\frac{11}3-\left(-\frac{11}3\right)\).</p><p class="sol-ok">\(\frac{22}{3}\) u².</p>'''),
    dict(id='4.1', pre='Cuestión', t='Estudios universitarios', temas='7', enun=r'''<p>De 100 estudiantes, 30 estudian Veterinaria, 25 Economía, 20 Química, 15 Biología y 10 Matemáticas; las mujeres son 10, 12, 13, 8 y 6 respectivamente. Elegido uno al azar, calcula: \(P(\text{mujer})\), \(P(\text{hombre y Veterinaria})\), \(P(\text{Química o Veterinaria})\), \(P(\text{ni Biología ni Matemáticas})\), \(P(\text{Química}\mid\text{mujer})\) y \(P(\text{Economía}\mid\text{hombre})\).</p>''',
         sol=r'''<p>Mujeres 49, hombres 51. \(P(M)=0{,}49\); hombres en Veterinaria 20: \(0{,}20\); \(\frac{20+30}{100}=0{,}50\); \(1-\frac{25}{100}=0{,}75\); \(\frac{13}{49}\approx0{,}2653\); hombres en Economía 13: \(\frac{13}{51}\approx0{,}2549\).</p><p class="sol-ok">0,49 · 0,20 · 0,50 · 0,75 · 0,2653 · 0,2549.</p>'''),
    dict(id='4.2', pre='Cuestión', t='Intervalo y tamaño de muestra', temas='8, 10', enun=r'''<p>Una variable normal tiene \(\sigma=2\). Una muestra de 100 da \(\bar x=8\). a) Intervalo del 95 %. b) Tamaño mínimo para un error menor que 0,5 con el 99 %. c) Si \(\mu=8{,}2\), probabilidad de que un individuo supere 9.</p>''',
         sol=r'''<p>a) \(E=1{,}96\cdot\frac2{10}=0{,}392\): \((7{,}608;\ 8{,}392)\). b) \(n\ge\left(\frac{2{,}575\cdot2}{0{,}5}\right)^2=106{,}09\Rightarrow107\). c) \(P(Z&gt;0{,}4)=1-0{,}6554=0{,}3446\).</p><p class="sol-ok">(7,608; 8,392) · 107 · 0,3446.</p>'''),
])

EXAMENES = [ORD, EXT]
