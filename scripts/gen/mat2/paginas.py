"""Páginas fijas de la guía de Matemáticas II (usa las plantillas de paginas_comunes.py)."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('Matrices y determinantes', '01', [r'\((AB)_{ij}=\text{fila } i \text{ de } A\cdot\text{columna } j \text{ de } B\); en general \(AB\neq BA\)',
                                  r'\((AB)^t=B^tA^t\quad (AB)^{-1}=B^{-1}A^{-1}\)',
                                  r'\(\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc\); 3 × 3: Sarrus o adjuntos',
                                  r'\(|AB|=|A||B|\quad |kA|=k^n|A|\quad |A^t|=|A|\quad |A^{-1}|=1/|A|\)',
                                  r'\(A^{-1}=\frac{1}{|A|}(\operatorname{Adj}A)^t\) si \(|A|\neq0\)',
                                  r'Ecuaciones matriciales: \(AX=B\Rightarrow X=A^{-1}B\); \(XA=B\Rightarrow X=BA^{-1}\)']),
    ('Sistemas', '03', [r'Rouché: \(\operatorname{rg}A=\operatorname{rg}A^*=n\) SCD; \(=\,<n\) SCI; \(\operatorname{rg}A\neq\operatorname{rg}A^*\) SI',
                  r'Cramer: \(x_i=\frac{|A_i|}{|A|}\) (columna \(i\) cambiada por los términos independientes)',
                  r'Con parámetro: resuelve \(|A|=0\) y estudia aparte cada valor']),
    ('Vectores, rectas y planos', '04', [r'\(\vec u\cdot\vec v=|\vec u||\vec v|\cos\alpha=u_1v_1+u_2v_2+u_3v_3\)',
                                   r'\(|\vec u\times\vec v|\) = área del paralelogramo; triángulo: la mitad',
                                   r'\(|[\vec u,\vec v,\vec w]|\) = volumen del paralelepípedo; tetraedro: \(\frac16\)',
                                   r'Recta: \(P+\lambda\vec v\); plano: \(Ax+By+Cz+D=0\), normal \((A,B,C)\)',
                                   r'Rectas: \(\det(\vec u,\vec v,\vec{PQ})\neq0\) se cruzan; \(=0\) coplanarias',
                                   r'\(d(P,\pi)=\frac{|Ax_0+By_0+Cz_0+D|}{\sqrt{A^2+B^2+C^2}}\qquad d(r,s)=\frac{|[\vec{PQ},\vec u,\vec v]|}{|\vec u\times\vec v|}\)',
                                   r'Simétrico: \(P\'=2M-P\) con \(M\) la proyección',
                                   r'Ángulo recta-plano: \(\operatorname{sen}\alpha=\frac{|\vec v\cdot\vec n|}{|\vec v||\vec n|}\)']),
    ('Límites y derivadas', '07', [r'\(\lim\frac{f}{g}=\lim\frac{f\'}{g\'}\) (L’Hôpital, solo en \(\frac00\) o \(\frac\infty\infty\))',
                             r'\(1^\infty\): \(\lim f^g=e^{\lim (f-1)g}\)',
                             r'Continua en \(a\): \(\lim_{x\to a^-}f=\lim_{x\to a^+}f=f(a)\)',
                             r'Tangente: \(y-f(a)=f\'(a)(x-a)\)',
                             r'\((x^n)\'=nx^{n-1}\quad(e^u)\'=u\'e^u\quad(\ln u)\'=\frac{u\'}{u}\quad(\operatorname{sen}u)\'=u\'\cos u\quad(\operatorname{tg}u)\'=\frac{u\'}{\cos^2u}\)',
                             r'Producto \((fg)\'=f\'g+fg\'\); cociente \(\left(\frac fg\right)\'=\frac{f\'g-fg\'}{g^2}\); cadena \((f\circ g)\'=f\'(g)\,g\'\)',
                             r'Máximo: \(f\'=0,\ f\'\'<0\); mínimo: \(f\'=0,\ f\'\'>0\)',
                             r'Bolzano: \(f\) continua en \([a,b]\) y \(f(a)f(b)<0\Rightarrow\exists c:\ f(c)=0\)']),
    ('Integrales', '09', [r'Por partes: \(\int u\,dv=uv-\int v\,du\)',
                    r'Racionales: divide si hace falta y descompón en fracciones simples',
                    r'\(\int\frac{u\'}{u}=\ln|u|\quad\int u\'e^u=e^u\quad\int u\'\cos u=\operatorname{sen}u\quad\int\operatorname{tg}x=-\ln|\cos x|\)',
                    r'Barrow: \(\int_a^bf=F(b)-F(a)\)',
                    r'Área: busca los cortes y suma \(\left|\int\right|\) de cada trozo; entre curvas \(\int|f-g|\)']),
    ('Probabilidad', '11', [r'\(P(A\cup B)=P(A)+P(B)-P(A\cap B)\quad P(\bar A)=1-P(A)\)',
                      r'\(P(A|B)=\frac{P(A\cap B)}{P(B)}\); independientes: \(P(A\cap B)=P(A)P(B)\)',
                      r'Total: \(P(B)=\sum P(A_i)P(B|A_i)\); Bayes: \(P(A_k|B)=\frac{P(A_k)P(B|A_k)}{P(B)}\)',
                      r'Binomial: \(P(X=k)=\binom nk p^k(1-p)^{n-k}\), \(\mu=np\), \(\sigma=\sqrt{np(1-p)}\)',
                      r'Normal: \(Z=\frac{X-\mu}{\sigma}\); \(P(Z\le-a)=1-P(Z\le a)\)',
                      r'Aproximación: \(np\ge5\), \(n(1-p)\ge5\); corrección \(\pm0{,}5\)']),
]


PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar Matemáticas II desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos + PAU 2026 y 2025', '✔ Test en cada tema']))
