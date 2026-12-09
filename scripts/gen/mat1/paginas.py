"""Páginas fijas de la guía de Matemáticas I (1.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Reales', '01', [r'\(|x-a|<r\iff a-r<x<a+r\)', r'\(\sqrt[n]{a^m}=a^{m/n}\); conjugado: \((\sqrt a-\sqrt b)(\sqrt a+\sqrt b)=a-b\)',
                      r'\(\log_a(xy)=\log_ax+\log_ay\); \(\log_ax^n=n\log_ax\); \(\log_ax=\frac{\ln x}{\ln a}\)']),
    ('Complejos', '02', [r'\(i^2=-1\); \(\bar z=a-bi\); \(|z|=\sqrt{a^2+b^2}\)', r'\(r_\alpha\cdot s_\beta=(rs)_{\alpha+\beta}\); \((r_\alpha)^n=(r^n)_{n\alpha}\)',
                         r'Raíces: \(\sqrt[n]{r}_{\,(\alpha+360^\circ k)/n}\), \(k=0..n-1\)']),
    ('Ecuaciones', '03', [r'\(x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}\); bicuadrada: \(t=x^2\)', 'Irracionales y logarítmicas: comprobar · inecuaciones: tabla de signos · Gauss']),
    ('Triángulos', '04', [r'\(\frac{a}{\mathrm{sen}\,\alpha}=\frac{b}{\mathrm{sen}\,\beta}=\frac{c}{\mathrm{sen}\,\gamma}\)', r'\(a^2=b^2+c^2-2bc\cos\alpha\); \(S=\frac12bc\,\mathrm{sen}\,\alpha\)',
                          r'\(\mathrm{sen}^2\alpha+\cos^2\alpha=1\); \(180^\circ=\pi\) rad']),
    ('Fórmulas', '05', [r'\(\mathrm{sen}(a\pm b)=\mathrm{sen}\,a\cos b\pm\cos a\,\mathrm{sen}\,b\)', r'\(\cos(a\pm b)=\cos a\cos b\mp\mathrm{sen}\,a\,\mathrm{sen}\,b\)',
                        r'\(\mathrm{sen}\,2a=2\,\mathrm{sen}\,a\cos a\); \(\cos2a=\cos^2a-\mathrm{sen}^2a\)']),
    ('Vectores', '06', [r'\(\vec{AB}=B-A\); \(|\vec u|=\sqrt{u_1^2+u_2^2}\)', r'\(\vec u\cdot\vec v=u_1v_1+u_2v_2=|\vec u||\vec v|\cos\alpha\); perpendiculares si \(\vec u\cdot\vec v=0\)']),
    ('Rectas', '07', [r'\(Ax+By+C=0\): \(\vec n=(A,B)\), \(\vec v=(-B,A)\), \(m=-A/B\)', r"\(d(P,r)=\frac{|Ax_0+By_0+C|}{\sqrt{A^2+B^2}}\); perpendiculares \(m\cdot m'=-1\)"]),
    ('Cónicas', '08', [r'\((x-a)^2+(y-b)^2=r^2\)', r"Elipse \(\frac{x^2}{a^2}+\frac{y^2}{b^2}=1\), \(a^2=b^2+c^2\); hipérbola \(\frac{x^2}{a^2}-\frac{y^2}{b^2}=1\), \(c^2=a^2+b^2\)",
                       r'Parábola \(y^2=2px\), foco \((p/2,0)\); \(e=c/a\)']),
    ('Funciones', '09', ['Dominio: denominador ≠ 0, raíz par ≥ 0, logaritmo > 0', r'\(a\,f(x-h)+k\); \((g\circ f)(x)=g(f(x))\); inversa: despejar e intercambiar']),
    ('Límites', '10', [r'0/0: factorizar · ∞/∞: grados · ∞ − ∞: operar o conjugado · \(1^\infty\): \(e^{\lim g(f-1)}\)', 'Continua: lím = f(a) · discontinuidad evitable, de salto, infinita']),
    ('Derivadas', '11', [r"\((x^n)'=nx^{n-1}\); \((e^x)'=e^x\); \((\ln x)'=\frac1x\); \((\mathrm{sen}\,x)'=\cos x\)", r"\((uv)'=u'v+uv'\); \(\left(\frac uv\right)'=\frac{u'v-uv'}{v^2}\); cadena",
                         r"Tangente \(y-f(a)=f'(a)(x-a)\)"]),
    ('Bidimensional', '12', [r'\(s_{xy}=\frac{\sum xy}{n}-\bar x\bar y\); \(r=\frac{s_{xy}}{s_xs_y}\)', r'\(y-\bar y=\frac{s_{xy}}{s_x^2}(x-\bar x)\)']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender las Matemáticas I de 1.º de Bachillerato desde cero, con la base que pedirá 2.º y la PAU.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
