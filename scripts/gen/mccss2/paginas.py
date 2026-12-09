"""Páginas fijas de la guía de Matemáticas Aplicadas a las CC. SS. II."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('Matrices', '01', [r'\((AB)_{ij}\) = fila \(i\) de \(A\) · columna \(j\) de \(B\); en general \(AB\neq BA\)',
                        r'\(\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1}=\frac1{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}\)',
                        r'\(AX=B\Rightarrow X=A^{-1}B\); \(XA=B\Rightarrow X=BA^{-1}\); \(AX-BX=C\Rightarrow X=(A-B)^{-1}C\)']),
    ('Sistemas', '02', [r'Gauss: deja la matriz escalonada y despeja de abajo arriba',
                        r'Fila \(0\ 0\ 0\mid k\neq0\): incompatible; fila de ceros: indeterminado',
                        r'Con parámetro: \(|A|\neq0\Rightarrow\) SCD; estudia aparte los valores con \(|A|=0\)']),
    ('Programación lineal', '03', [r'Variables, función objetivo y restricciones (con \(x,y\ge0\))',
                                   r'El óptimo está en un vértice: calcula todos y evalúa',
                                   r'Si dos vértices empatan, son óptimos todos los puntos del lado que los une']),
    ('Funciones', '04', [r'AV: donde se anula el denominador (y el límite es \(\infty\))',
                         r'AH: \(\lim_{x\to\pm\infty}f\); oblicua \(y=mx+n\), \(m=\lim\frac fx\), \(n=\lim(f-mx)\)',
                         r'Continua en \(a\): límites laterales iguales a \(f(a)\)']),
    ('Derivadas', '05', [r'\((x^n)\'=nx^{n-1}\quad(e^u)\'=u\'e^u\quad(\ln u)\'=\frac{u\'}u\quad\left(\frac fg\right)\'=\frac{f\'g-fg\'}{g^2}\)',
                         r'Tangente: \(y-f(a)=f\'(a)(x-a)\)',
                         r'\(f\'&gt;0\) crece; \(f\'=0\) y cambio de signo: extremo. Optimizar: \(B\'=0\)']),
    ('Integrales', '06', [r'\(\int x^n=\frac{x^{n+1}}{n+1}\quad\int\frac1x=\ln|x|\quad\int e^{kx}=\frac{e^{kx}}k\)',
                          r'Barrow: \(\int_a^bf=F(b)-F(a)\)',
                          r'Área: busca los cortes; entre curvas \(\int(\text{arriba}-\text{abajo})\)']),
    ('Probabilidad', '07', [r'\(P(A\cup B)=P(A)+P(B)-P(A\cap B)\quad P(\bar A)=1-P(A)\)',
                            r'\(P(A|B)=\frac{P(A\cap B)}{P(B)}\); independientes: \(P(A\cap B)=P(A)P(B)\)',
                            r'Total: \(P(B)=\sum P(A_i)P(B|A_i)\); Bayes: \(P(A_k|B)=\frac{P(A_k)P(B|A_k)}{P(B)}\)']),
    ('Binomial y normal', '08', [r'\(B(n,p)\): \(P(X=k)=\binom nk p^k(1-p)^{n-k}\), \(\mu=np\), \(\sigma=\sqrt{np(1-p)}\)',
                                 r'\(Z=\frac{X-\mu}\sigma\); \(P(Z\ge a)=1-P(Z\le a)\); \(P(Z\le-a)=1-P(Z\le a)\)']),
    ('Muestreo', '09', [r'\(\bar X\sim N\left(\mu,\frac\sigma{\sqrt n}\right)\qquad\hat p\sim N\left(p,\sqrt{\frac{p(1-p)}n}\right)\)',
                        r'Estratificado proporcional: \(n_i=n\cdot\frac{N_i}N\)']),
    ('Intervalos de confianza', '10', [r'\(\bar x\pm z_{\alpha/2}\frac\sigma{\sqrt n}\qquad\hat p\pm z_{\alpha/2}\sqrt{\frac{\hat p(1-\hat p)}n}\)',
                                       r'90 % → 1,645 · 95 % → 1,96 · 98 % → 2,33 · 99 % → 2,575',
                                       r'\(n\ge\left(\frac{z_{\alpha/2}\sigma}E\right)^2\), siempre hacia arriba']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar Matemáticas Aplicadas a las Ciencias Sociales II desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 10 reels', '🎛 10 simuladores', '✎ 30 ejemplos + PAU 2025', '✔ Test en cada tema']))
