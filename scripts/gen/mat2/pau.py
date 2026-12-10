"""PAU de Matemáticas II de la Región de Murcia (2025). Enunciados redactados con palabras propias
conservando los datos; soluciones propias. Todos los resultados se comprueban en scripts/verifica_mat2.py."""

TITULO = 'PAU de Murcia 2026 y 2025 resueltas'
INTRO = 'Desde 2026 el examen tiene cinco problemas de 2 puntos: los tres primeros son obligatorios y en el 4 y el 5 eliges una de dos opciones. En 2025 eran cuatro cuestiones (una por bloque: álgebra, análisis, geometría y probabilidad) de 2,5 puntos cada una. En cada cuestión eliges la opción A o la B. Tiempo: 90 minutos.'
VERIFICADO = ' y cada resultado está comprobado con Python (SymPy)'

FUENTES = [
    ('PAU 2026 de Murcia, enunciados y soluciones (PDF, Marea Verde)', 'https://www.apuntesmareaverde.org.es/grupos/mat/Selectividad/2026/M%20143%202026%20Mat%20II%20Sel%20Murcia.pdf'),
    ('PAU 2025 ordinaria (PDF)', 'https://www.ebaumatematicas.com/wp-content/uploads/2025/06/2oBachCC_EBAU_Murcia_2025-Ordinaria_Resuelto_Oficial.pdf'),
    ('PAU 2025 extraordinaria (PDF)', 'https://www.ebaumatematicas.com/wp-content/uploads/2025/07/2oBachCC_EBAU_Murcia_2025-Extraordinaria.pdf'),
    ('Exámenes anteriores de Matemáticas II (Universidad de Murcia)', 'https://um.es/web/vic-estudios/contenido/acceso/pau/ebau-materias-coordinadores/matematicas-ii/examenes-anteriores'),
]

ORD = dict(id='ord25', nombre='Junio 2025 (ordinaria)', q=[
    dict(id='1A', t='Sueldos de tres músicos', temas='3', enun=r'''<p>Daniel contrata a tres músicos: Darío, Hugo y José. Darío cobra \(m\) veces lo que cobra Hugo (\(m&gt;0\)); Hugo cobra el doble que José; y si sumamos \(m\) veces el sueldo de José con los sueldos de Darío y de Hugo, salen 600 €.</p>
<p>a) Plantea un sistema con \(x\) (Darío), \(y\) (Hugo) y \(z\) (José). [0,75] b) Justifica que cada sueldo queda determinado y solo depende de \(m\). [0,25] c) Calcula los sueldos en función de \(m\) y para \(m=2\). [1,5]</p>''',
         sol=r'''<p>a) \(\begin{cases}x-my=0\\ y-2z=0\\ x+y+mz=600\end{cases}\)</p>
<p>b) \(|A|=\begin{vmatrix}1&-m&0\\0&1&-2\\1&1&m\end{vmatrix}=3m+2\). Como \(m&gt;0\), \(|A|\neq0\): rango 3 = n.º de incógnitas, <b>sistema compatible determinado</b> para cada \(m\).</p>
<p>c) De la segunda, \(y=2z\); de la primera, \(x=2mz\). En la tercera: \(2mz+2z+mz=600\Rightarrow z=\frac{600}{3m+2}\).</p>
<p class="sol-ok">\(x=\frac{1200m}{3m+2},\ y=\frac{1200}{3m+2},\ z=\frac{600}{3m+2}\). Con \(m=2\): Darío 300 €, Hugo 150 €, José 75 €.</p>'''),
    dict(id='1B', t='Ecuación matricial', temas='1, 2', enun=r'''<p>Sean \(A=\begin{pmatrix}2&1\\1&3\end{pmatrix}\), \(B=\begin{pmatrix}1&0\\2&1\end{pmatrix}\), \(C=\begin{pmatrix}5&0\\5&0\end{pmatrix}\).</p>
<p>a) Comprueba que \(A\) y \(B\) tienen inversa y calcúlalas. [1,25] b) Resuelve \(A^tXB=C\). [1,25]</p>''',
         sol=r'''<p>a) \(|A|=5\neq0\), \(|B|=1\neq0\): las dos son invertibles. \(A^{-1}=\frac15\begin{pmatrix}3&-1\\-1&2\end{pmatrix}\), \(B^{-1}=\begin{pmatrix}1&0\\-2&1\end{pmatrix}\).</p>
<p>b) Multiplicamos por \((A^t)^{-1}\) a la izquierda y por \(B^{-1}\) a la derecha (¡el orden importa!): \(X=(A^t)^{-1}CB^{-1}\). Como \(A\) es simétrica, \(A^t=A\).</p>
<p>\(A^{-1}C=\frac15\begin{pmatrix}10&0\\5&0\end{pmatrix}=\begin{pmatrix}2&0\\1&0\end{pmatrix}\), y \(\begin{pmatrix}2&0\\1&0\end{pmatrix}B^{-1}=\begin{pmatrix}2&0\\1&0\end{pmatrix}\).</p>
<p class="sol-ok">\(X=\begin{pmatrix}2&0\\1&0\end{pmatrix}\). Comprobación: \(A^tXB=C\) ✓.</p>'''),
    dict(id='2A', t='Triángulo rectángulo de área máxima', temas='8', enun=r'''<p>Un triángulo rectángulo tiene catetos \(x\) e \(y\) e hipotenusa \(7\sqrt2\) cm.</p>
<p>a) Comprueba que su área es \(f(x)=\frac12x\sqrt{98-x^2}\). [0,5] b) Halla las dimensiones de área máxima y esa área. [2]</p>''',
         sol=r'''<p>a) Pitágoras: \(x^2+y^2=98\Rightarrow y=\sqrt{98-x^2}\). Área \(=\frac{xy}{2}=\frac12x\sqrt{98-x^2}\), con \(0&lt;x&lt;7\sqrt2\).</p>
<p>b) \(f'(x)=\frac12\left(\sqrt{98-x^2}-\frac{x^2}{\sqrt{98-x^2}}\right)=\frac{98-2x^2}{2\sqrt{98-x^2}}=0\Rightarrow x=7\).</p>
<p>Signo: \(f'&gt;0\) si \(x&lt;7\) y \(f'&lt;0\) si \(x&gt;7\): máximo.</p>
<p class="sol-ok">Catetos de 7 cm y 7 cm (triángulo isósceles). Área máxima 24,5 cm².</p>'''),
    dict(id='2B', t='Primitiva con logaritmo y área', temas='9, 10', enun=r'''<p>Sea \(f(x)=\ln\frac{x+1}{x}\). a) Calcula \(\int f(x)\,dx\). [1,5] b) Comprueba que el área entre la gráfica, el eje \(X\) y las rectas \(x=1\), \(x=2\) es \(\ln\frac{27}{16}\). [1]</p>''',
         sol=r'''<p>a) \(\ln\frac{x+1}{x}=\ln(x+1)-\ln x\). Por partes (\(u=\ln x\), \(dv=dx\)): \(\int\ln x\,dx=x\ln x-x\); igual, \(\int\ln(x+1)dx=(x+1)\ln(x+1)-x\).</p>
<p>\(\int f=(x+1)\ln(x+1)-x\ln x+C=x\ln\frac{x+1}{x}+\ln(x+1)+C\).</p>
<p>b) En \([1,2]\), \(\frac{x+1}{x}&gt;1\Rightarrow f&gt;0\). Barrow con \(F=(x+1)\ln(x+1)-x\ln x\): \(F(2)-F(1)=(3\ln3-2\ln2)-2\ln2=3\ln3-4\ln2\).</p>
<p class="sol-ok">\(3\ln3-4\ln2=\ln\frac{27}{16}\approx0{,}523\) u².</p>'''),
    dict(id='3A', t='Rectas que se cruzan', temas='5, 6', enun=r'''<p>\(r:(x,y,z)=(1,\,5+\lambda,\,\lambda)\) y \(s:(x,y,z)=(7+3\mu,\,-5+\mu,\,7)\).</p>
<p>a) Comprueba que se cruzan. [0,5] b) Halla la recta perpendicular común. [1,5] c) Calcula la distancia entre ellas. [0,5]</p>''',
         sol=r'''<p>a) \(P=(1,5,0)\), \(\vec u=(0,1,1)\); \(Q=(7,-5,7)\), \(\vec v=(3,1,0)\); \(\vec{PQ}=(6,-10,7)\). \(\det(\vec u,\vec v,\vec{PQ})=-57\neq0\): <b>se cruzan</b>.</p>
<p>b) Puntos genéricos \(R=(1,5+\lambda,\lambda)\), \(S=(7+3\mu,-5+\mu,7)\). Imponemos \(\vec{RS}\perp\vec u\) y \(\vec{RS}\perp\vec v\):</p>
<p>\(\mu-2\lambda-3=0\) y \(10\mu-\lambda+8=0\Rightarrow\lambda=-2,\ \mu=-1\). \(R=(1,3,-2)\), \(S=(4,-6,9)\), \(\vec{RS}=(3,-9,9)\).</p>
<p>Perpendicular común: \((x,y,z)=(1,3,-2)+\gamma(1,-3,3)\).</p>
<p class="sol-ok">c) \(d=|\vec{RS}|=\sqrt{171}=3\sqrt{19}\approx13{,}08\). (También \(\frac{|-57|}{|\vec u\times\vec v|}=\frac{57}{\sqrt{19}}\).)</p>'''),
    dict(id='3B', t='Dos planos y un punto', temas='5, 6', enun=r'''<p>\(\pi_1:x-y+z=0\) y \(\pi_2:x+y-z=2\).</p>
<p>a) Ecuaciones paramétricas de la recta en que se cortan. [1] b) Recta que pasa por \(P(1,2,3)\) y no corta a ninguno de los dos planos. [0,75] c) Proyección ortogonal de \(P\) sobre \(\pi_1\). [0,75]</p>''',
         sol=r'''<p>a) Sumando: \(2x=2\Rightarrow x=1\); queda \(y-z=1\). Con \(z=\lambda\): \(r:\ x=1,\ y=1+\lambda,\ z=\lambda\).</p>
<p>b) No cortar a ninguno = ser paralela a los dos = dirección de \(r\), \((0,1,1)\). Como \(P\) no está en ningún plano: \((x,y,z)=(1,2+\lambda,3+\lambda)\).</p>
<p>c) Recta por \(P\) con dirección \(\vec n_1=(1,-1,1)\): \((1+t,2-t,3+t)\). En \(\pi_1\): \(3t+2=0\Rightarrow t=-\frac23\).</p>
<p class="sol-ok">Proyección \(P'=\left(\frac13,\frac83,\frac73\right)\).</p>'''),
    dict(id='4A', t='Pasar una bola de urna', temas='11', enun=r'''<p>La urna \(U_1\) tiene 2 bolas rojas y 3 verdes; \(U_2\), 6 rojas y 3 verdes. Se pasa una bola al azar de \(U_1\) a \(U_2\) y después se saca una bola de \(U_2\). Calcula:</p>
<p>a) P(roja de \(U_2\) | roja de \(U_1\)). [0,5] b) P(verde de \(U_2\) | roja de \(U_1\)). [0,5] c) P(verde de \(U_2\)). [0,75] d) P(roja de \(U_1\) | roja de \(U_2\)). [0,75]</p>''',
         sol=r'''<p>Si pasa roja, \(U_2\) queda con 7R y 3V; si pasa verde, con 6R y 4V.</p>
<p>a) \(\frac{7}{10}=0{,}7\). b) \(\frac{3}{10}=0{,}3\).</p>
<p>c) Probabilidad total: \(P(V_2)=\frac25\cdot\frac{3}{10}+\frac35\cdot\frac{4}{10}=0{,}12+0{,}24=0{,}36\).</p>
<p>d) Bayes: \(P(R_2)=1-0{,}36=0{,}64\); \(P(R_1|R_2)=\dfrac{\frac25\cdot\frac7{10}}{0{,}64}=\dfrac{0{,}28}{0{,}64}\).</p>
<p class="sol-ok">a) 0,7 · b) 0,3 · c) 9/25 = 0,36 · d) 7/16 = 0,4375.</p>'''),
    dict(id='4B', t='Piezas defectuosas', temas='12', enun=r'''<p>Una máquina fabrica un 2 % de piezas defectuosas.</p>
<p>a) En un lote de 10 piezas, ¿qué distribución sigue el número de piezas buenas? Da su media y desviación típica y la probabilidad de que haya exactamente una defectuosa. [1] b) Lo mismo para un lote de 2000 piezas, y la probabilidad de que haya menos de 50 defectuosas. [1,5]</p>''',
         sol=r'''<p>a) \(X\) = n.º de buenas \(\sim B(10;\,0{,}98)\). \(\mu=9{,}8\), \(\sigma=\sqrt{10\cdot0{,}98\cdot0{,}02}=\sqrt{0{,}196}\approx0{,}4427\).</p>
<p>Una defectuosa = 9 buenas: \(P(X=9)=\binom{10}{9}0{,}98^9\cdot0{,}02\approx0{,}1667\).</p>
<p>b) \(Y\sim B(2000;\,0{,}98)\): \(\mu=1960\), \(\sigma=\sqrt{39{,}2}\approx6{,}261\). Como \(np\) y \(n(1-p)\) son \(\ge5\), \(Y\approx N(1960;\,6{,}261)\).</p>
<p>Menos de 50 defectuosas \(\iff\) más de 1950 buenas \(\iff Y\ge1951\). Con corrección: \(P(Y'\ge1950{,}5)=P\left(Z\ge\frac{1950{,}5-1960}{6{,}261}\right)=P(Z\ge-1{,}52)=P(Z\le1{,}52)\).</p>
<p class="sol-ok">a) 0,1667 · b) ≈ 0,9357 con la tabla. (Por ordenador, la binomial exacta da 0,9317: con \(p\) tan pequeño la campana es algo asimétrica.)</p>'''),
])

EXT = dict(id='ext25', nombre='Julio 2025 (extraordinaria)', nota='Del apartado 2A b) no incluimos solución porque la expresión admite dos lecturas en el PDF disponible; consulta el examen original.', q=[
    dict(id='1A', t='Sistema con parámetro', temas='3', enun=r'''<p>\(\begin{cases}x+y+z=1\\2x+2y+kz=2\\x+ky+3z=0\end{cases}\)</p>
<p>a) Discútelo según \(k\). [1] b) Resuélvelo cuando sea compatible indeterminado. [0,5] c) Resuélvelo, en función de \(k\), cuando sea compatible determinado. [1]</p>''',
         sol=r'''<p>a) \(|A|=\begin{vmatrix}1&1&1\\2&2&k\\1&k&3\end{vmatrix}=-k^2+3k-2=-(k-1)(k-2)\).</p>
<ul><li>\(k\neq1,2\): rg \(A\) = rg \(A^*\) = 3: <b>SCD</b>.</li>
<li>\(k=2\): la 2.ª ecuación es el doble de la 1.ª (también el término independiente). rg \(A\) = rg \(A^*\) = 2: <b>SCI</b>.</li>
<li>\(k=1\): rg \(A=2\) (menor \(\begin{vmatrix}1&1\\2&1\end{vmatrix}=-1\)), pero el menor de \(A^*\) con columnas 2.ª, 3.ª y términos independientes vale \(1\neq0\): rg \(A^*=3\): <b>SI</b>.</li></ul>
<p>b) \(k=2\): \(x+y+z=1\), \(x+2y+3z=0\). Restando, \(y=-1-2z\), y \(x=2+z\): \((2+\lambda,\,-1-2\lambda,\,\lambda)\).</p>
<p>c) 2.ª − 2·1.ª: \((k-2)z=0\Rightarrow z=0\). Queda \(x+y=1\), \(x+ky=0\Rightarrow(k-1)y=-1\).</p>
<p class="sol-ok">\(x=\frac{k}{k-1},\ y=\frac{-1}{k-1},\ z=0\) (para \(k\neq1,2\)).</p>'''),
    dict(id='1B', t='Matriz con cuadrado nulo', temas='1, 2', enun=r'''<p>\(A\) es una matriz 3 × 3 con \(A^2=O\).</p>
<p>a) Demuestra que \((A+I)^2=2A+I\) y \((A+I)^3=3A+I\). [0,75] b) Demuestra que \(I-A\) es la inversa de \(I+A\). [0,75] c) Despeja \(X\) en \(X+AX=A\). [1]</p>''',
         sol=r'''<p>a) \(A\) e \(I\) conmutan: \((A+I)^2=A^2+2A+I=2A+I\). \((A+I)^3=(2A+I)(A+I)=2A^2+3A+I=3A+I\).</p>
<p>b) \((I+A)(I-A)=I-A^2=I\) (y en el otro orden igual), luego \((I+A)^{-1}=I-A\).</p>
<p>c) \(X+AX=(I+A)X=A\Rightarrow X=(I+A)^{-1}A=(I-A)A=A-A^2\).</p>
<p class="sol-ok">\(X=A\). Comprobación: \(A+A\cdot A=A+O=A\) ✓.</p>'''),
    dict(id='2A', t='Límites (apartados a y c)', temas='7', enun=r'''<p>a) \(\displaystyle\lim_{x\to0^+}\left(\frac1x-\frac1{\operatorname{sen}x}\right)\). [1] c) \(\displaystyle\lim_{x\to+\infty}x\left(e^{1/x}-1\right)\). [1]</p>''',
         sol=r'''<p>a) Es \(\infty-\infty\). Operando: \(\frac{\operatorname{sen}x-x}{x\operatorname{sen}x}\to\frac00\). L’Hôpital: \(\frac{\cos x-1}{\operatorname{sen}x+x\cos x}\to\frac00\). Otra vez: \(\frac{-\operatorname{sen}x}{2\cos x-x\operatorname{sen}x}\to\frac02=0\).</p>
<p>c) Es \(\infty\cdot0\). Con \(t=1/x\to0^+\): \(\frac{e^t-1}{t}\to\frac00\); L’Hôpital: \(e^t\to1\).</p>
<p class="sol-ok">a) 0 · c) 1.</p>'''),
    dict(id='2B', t='Integral de la tangente al cubo', temas='9, 10', enun=r'''<p>Sea \(f(x)=\operatorname{tg}^3x\). a) Calcula \(\int f(x)\,dx\). [1,5] b) Calcula el área entre la gráfica, el eje \(X\) y las rectas \(x=0\), \(x=\pi/4\). [1]</p>''',
         sol=r'''<p>a) \(\operatorname{tg}^3x=\operatorname{tg}x\,(1+\operatorname{tg}^2x)-\operatorname{tg}x\). La primera parte es \(u\,u'\) con \(u=\operatorname{tg}x\); la segunda, \(\int\operatorname{tg}x=-\ln|\cos x|\).</p>
<p>\(\int\operatorname{tg}^3x\,dx=\frac{\operatorname{tg}^2x}{2}+\ln|\cos x|+C\).</p>
<p>b) En \([0,\pi/4]\), \(\operatorname{tg}x\ge0\). Barrow: \(\left(\frac12+\ln\frac{\sqrt2}{2}\right)-(0+0)=\frac12-\frac{\ln2}{2}\).</p>
<p class="sol-ok">Área \(=\frac{1-\ln2}{2}\approx0{,}153\) u².</p>'''),
    dict(id='3A', t='Plano que contiene una recta', temas='5', enun=r'''<p>Plano \(\pi:2x+y+az=b\) y recta \(r:\begin{cases}x+y+z=1\\x-2y+z=0\end{cases}\).</p>
<p>a) Halla \(a\) y \(b\) para que \(\pi\) contenga a \(r\). [1,25] b) ¿Para qué valores corta \(r\) a \(\pi\) en un punto? Halla ese punto si \(a=0\), \(b=7\). [1,25]</p>''',
         sol=r'''<p>Dirección de \(r\): \((1,1,1)\times(1,-2,1)=(3,0,-3)\parallel(1,0,-1)\). Punto (con \(z=0\)): \(P=\left(\frac23,\frac13,0\right)\).</p>
<p>a) Hace falta \(\vec v\perp\vec n\): \((2,1,a)\cdot(1,0,-1)=2-a=0\Rightarrow a=2\); y \(P\in\pi\): \(\frac43+\frac13=b\Rightarrow b=\frac53\).</p>
<p>b) Se cortan en un punto si \(\vec v\cdot\vec n\neq0\), es decir, \(a\neq2\) (con cualquier \(b\)). Con \(a=0,b=7\): \(r=\left(\frac23+t,\frac13,-t\right)\); \(2\left(\frac23+t\right)+\frac13=7\Rightarrow t=\frac83\).</p>
<p class="sol-ok">a) \(a=2,\ b=\frac53\). b) \(a\neq2\); punto \(\left(\frac{10}3,\frac13,-\frac83\right)\).</p>'''),
    dict(id='3B', t='Aterrizaje de un helicóptero', temas='6', enun=r'''<p>Un helicóptero en \(P(1,2,1)\) debe aterrizar en el punto más cercano del plano \(x+y+3z=0\).</p>
<p>a) Ecuación continua de su trayectoria. [1] b) Punto de aterrizaje. [0,75] c) Distancia recorrida. [0,75]</p>''',
         sol=r'''<p>a) El camino más corto es perpendicular al plano: dirección \(\vec n=(1,1,3)\). \(\frac{x-1}{1}=\frac{y-2}{1}=\frac{z-1}{3}\).</p>
<p>b) \((1+t,2+t,1+3t)\) en el plano: \(11t+6=0\Rightarrow t=-\frac6{11}\).</p>
<p class="sol-ok">b) \(\left(\frac5{11},\frac{16}{11},-\frac7{11}\right)\). c) \(d=\frac{|1+2+3|}{\sqrt{11}}=\frac{6}{\sqrt{11}}\approx1{,}809\) u.</p>'''),
    dict(id='4A', t='Tres salas de cine', temas='11', enun=r'''<p>En tres salas hay 240, 180 y 80 espectadores; la película gustó al 40 %, 50 % y 90 % de cada sala. Se elige un espectador al azar.</p>
<p>a) P(le gustó). [1] b) P(le gustó | estaba en la sala 3). [0,5] c) P(estaba en la sala 3 | le gustó). [1]</p>''',
         sol=r'''<p>Total 500: \(P(S_1)=0{,}48\), \(P(S_2)=0{,}36\), \(P(S_3)=0{,}16\).</p>
<p>a) \(P(G)=0{,}48\cdot0{,}4+0{,}36\cdot0{,}5+0{,}16\cdot0{,}9=0{,}192+0{,}18+0{,}144=0{,}516\).</p>
<p>b) Es un dato: 0,9. c) Bayes: \(\frac{0{,}144}{0{,}516}=\frac{12}{43}\).</p>
<p class="sol-ok">a) 0,516 · b) 0,9 · c) ≈ 0,2791.</p>'''),
    dict(id='4B', t='Overbooking en un avión', temas='12', enun=r'''<p>Un avión tiene 260 plazas y se han vendido 280 billetes. Cada pasajero se presenta con probabilidad 0,95, independientemente de los demás.</p>
<p>a) Distribución del número de pasajeros que se presentan, media y desviación típica. [0,5] b) P(no hay plazas para todos). [0,75] c) P(hay plazas para todos). [0,5] d) P(se llenan exactamente las plazas). [0,75]</p>''',
         sol=r'''<p>a) \(X\sim B(280;\,0{,}95)\): \(\mu=266\), \(\sigma=\sqrt{13{,}3}\approx3{,}647\). Como \(np\ge5\) y \(n(1-p)=14\ge5\), \(X\approx N(266;\,3{,}647)\).</p>
<p>b) Faltan plazas si \(X\ge261\): \(P(X'\ge260{,}5)=P(Z\ge-1{,}51)=P(Z\le1{,}51)=0{,}9345\).</p>
<p>c) \(1-0{,}9345=0{,}0655\).</p>
<p>d) \(P(X=260)\approx P(259{,}5\le X'\le260{,}5)=P(-1{,}78\le Z\le-1{,}51)=0{,}9625-0{,}9345=0{,}0280\).</p>
<p class="sol-ok">b) ≈ 0,93 · c) ≈ 0,066 · d) ≈ 0,028. (Exactos por ordenador: 0,9287, 0,0713 y 0,0277.)</p>'''),
])

ORD26 = dict(id='ord26', nombre='Junio 2026 (ordinaria)', q=[
    dict(id='1', t='Inversión de dos socios', temas='3', enun=r'''<p>Darío y Cayetana invierten \(x\) (publicidad), \(y\) (materiales) y \(z\) (logística), en miles de euros, con un parámetro \(k&gt;0\). En total invierten 12 mil euros. Darío propone que publicidad más el doble de materiales sea igual a logística más \(k\). Cayetana quiere que el doble de publicidad menos materiales más logística sea 4 mil euros.</p>
<p>a) Plantea el sistema. [0,75] b) Discútelo y, si tiene solución única, hállala en función de \(k\). [1,25]</p>''',
         sol=r'''<p>a) \(\begin{cases}x+y+z=12\\ x+2y-z=k\\ 2x-y+z=4\end{cases}\)</p>
<p>b) \(|A|=\begin{vmatrix}1&1&1\\1&2&-1\\2&-1&1\end{vmatrix}=-7\neq0\): rango 3 para cualquier \(k\), <b>sistema compatible determinado</b>.</p>
<p class="sol-ok">\(x=\frac{2k}{7},\ y=4+\frac{k}{7},\ z=8-\frac{3k}{7}\) (miles de euros).</p>'''),
    dict(id='2', t='Rectángulo inscrito de área máxima', temas='8', enun=r'''<p>El punto \(P=(a,b)\) está en el primer cuadrante, sobre la circunferencia de centro el origen y radio 10. Sea \(x\) el ángulo (en radianes) entre \(OP\) y el eje horizontal.</p>
<p>a) Comprueba que el área del rectángulo de vértices \(O\), \((a,0)\), \((0,b)\) y \(P\) es \(f(x)=100\,\text{sen}\,x\cos x\). [0,75] b) Halla el ángulo de área máxima. [1,25]</p>''',
         sol=r'''<p>a) \(a=10\cos x\), \(b=10\,\text{sen}\,x\): área \(=ab=100\,\text{sen}\,x\cos x\), con \(0&lt;x&lt;\frac{\pi}{2}\).</p>
<p>b) \(f(x)=50\,\text{sen}\,2x\), \(f'(x)=100\cos 2x=0\Rightarrow x=\frac{\pi}{4}\). \(f''(\frac{\pi}{4})=-200&lt;0\): máximo.</p>
<p class="sol-ok">\(x=\frac{\pi}{4}\) (un cuadrado de lado \(5\sqrt2\)), con área 50.</p>'''),
    dict(id='3', t='Recta y plano', temas='5, 6', enun=r'''<p>Sean el plano \(\pi:\ 2x-y+3z-5=0\) y la recta \(r\) que pasa por \((1,-1,2)\) con vector director \((2,1,-1)\).</p>
<p>a) Estudia la posición relativa de \(r\) y \(\pi\). [0,75] b) Si se cortan, halla el punto y el ángulo; si son paralelos, la distancia. [1,25]</p>''',
         sol=r'''<p>a) \(\vec n\cdot\vec v=(2,-1,3)\cdot(2,1,-1)=4-1-3=0\): la recta es paralela al plano o está contenida. El punto \((1,-1,2)\) da \(2+1+6-5=4\neq0\): no está en el plano. <b>Paralelos.</b></p>
<p class="sol-ok">b) \(d(r,\pi)=\frac{|4|}{\sqrt{4+1+9}}=\frac{4}{\sqrt{14}}\approx1{,}07\).</p>'''),
    dict(id='4.1', t='Teorema de Rolle', temas='8', enun=r'''<p>Justifica que la derivada de \(f(x)=e^x(x-1)+1-x\) se anula en algún punto de \((0,1)\). [2]</p>''',
         sol=r'''<p>\(f\) es continua y derivable en todo \(\mathbb R\). \(f(0)=-1+1=0\) y \(f(1)=0+1-1=0\).</p>
<p class="sol-ok">Por el teorema de Rolle existe \(c\in(0,1)\) con \(f'(c)=0\).</p>'''),
    dict(id='4.2', t='Integral por cambio de variable', temas='9', enun=r'''<p>a) Calcula \(\int\frac{dx}{x\ln x}\). [1,5] b) Halla la primitiva de \(f(x)=\frac{1}{x\ln^2x}\) que pasa por \((e,1)\). [0,5]</p>''',
         sol=r'''<p>a) Con \(t=\ln x\), \(dt=\frac{dx}{x}\): \(\int\frac{dt}{t}=\ln|\ln x|+C\).</p>
<p>b) \(\int t^{-2}dt=-\frac1t\): \(F(x)=-\frac{1}{\ln x}+C\); \(F(e)=-1+C=1\Rightarrow C=2\).</p>
<p class="sol-ok">a) \(\ln|\ln x|+C\) · b) \(F(x)=2-\frac{1}{\ln x}\)</p>'''),
    dict(id='5.1', t='Tres máquinas y piezas defectuosas', temas='11', enun=r'''<p>La máquina A fabrica el 50 % de las piezas (3 % defectuosas), la B el 30 % (4 %) y la C el 20 % (5 %). Se elige una pieza al azar.</p>
<p>a) Probabilidad de que sea defectuosa. [0,75] b) Si es defectuosa, probabilidad de que venga de B. [0,75] c) Probabilidad de que no sea defectuosa si viene de C. [0,5]</p>''',
         sol=r'''<p>a) Probabilidad total: \(0{,}5\cdot0{,}03+0{,}3\cdot0{,}04+0{,}2\cdot0{,}05=0{,}037\).</p>
<p>b) Bayes: \(\frac{0{,}012}{0{,}037}\approx0{,}324\). c) \(1-0{,}05=0{,}95\).</p>
<p class="sol-ok">a) 0,037 · b) ≈ 0,324 · c) 0,95</p>'''),
    dict(id='5.2', t='Bombillas defectuosas', temas='12', enun=r'''<p>El 5 % de las bombillas de una fábrica son defectuosas.</p>
<p>a) Probabilidad de que, de 9 bombillas, exactamente 3 sean defectuosas. [0,75] b) Probabilidad de que, de 200, al menos 10 sean defectuosas. [1,25]</p>''',
         sol=r'''<p>a) \(X\sim B(9;\,0{,}05)\): \(P(X=3)=\binom93 0{,}05^3\,0{,}95^6\approx0{,}0077\).</p>
<p>b) \(X\sim B(200;\,0{,}05)\), \(\mu=10\), \(\sigma=\sqrt{9{,}5}\approx3{,}08\). Aproximamos por la normal con corrección de continuidad: \(P(X\ge10)\approx P(Z\ge\frac{9{,}5-10}{3{,}08})=P(Z\ge-0{,}16)\approx0{,}564\).</p>
<p class="sol-ok">a) ≈ 0,0077 · b) ≈ 0,564</p>'''),
])

EXAMENES = [ORD26, ORD, EXT]
