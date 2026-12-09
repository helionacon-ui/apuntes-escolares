"""Páginas fijas de la guía de Matemáticas Aplicadas a las CC. SS. I (1.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Porcentajes', '01', ['Aumento r %: × (1 + r/100) · disminución: × (1 − r/100) · encadenados: se multiplican', r'\(E_a=|x-\tilde x|\); \(E_r=E_a/|x|\)']),
    ('Financiera', '02', [r'Simple \(C_0(1+it)\) · compuesto \(C_0(1+i)^t\) · \(n\) periodos: \(C_0(1+\frac in)^{nt}\)', r'TAE \(=(1+\frac in)^n-1\) · cuota \(a=\frac{Ci}{1-(1+i)^{-n}}\)']),
    ('Polinomios', '03', ['Teorema del resto: P(a) · raíces enteras: divisores del término independiente', r'\((a\pm b)^2=a^2\pm2ab+b^2\); \((a+b)(a-b)=a^2-b^2\)']),
    ('Ecuaciones', '04', [r'\(x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}\) · bicuadradas \(t=x^2\) · comprobar irracionales', 'Gauss: 0 = 0 indeterminado; 0 = k incompatible']),
    ('Inecuaciones', '05', ['Por un negativo, cambia el sentido · tabla de signos · ceros del denominador fuera', 'Dos incógnitas: recta + punto de prueba · vértices = cortes dos a dos']),
    ('Funciones', '06', [r'Vértice \(x_v=-\frac b{2a}\) · exponencial \(C_0(1+r)^t\)', r'Interpolación \(y=y_1+\frac{y_2-y_1}{x_2-x_1}(x-x_1)\)']),
    ('Límites', '07', ['k/0 → ±∞ · 0/0 → factorizar · ∞/∞ → grados', 'Continua: lím = f(a) · salto: laterales distintos']),
    ('Derivadas', '08', [r"\((x^n)'=nx^{n-1}\) · \((e^x)'=e^x\) · \((\ln x)'=\frac1x\) · \((fg)'=f'g+fg'\)", r"Tangente \(y-f(a)=f'(a)(x-a)\) · máximo: \(f'=0\) y cambio de + a −"]),
    ('Descriptiva', '09', [r'\(\bar x=\frac{\sum x_if_i}N\) · \(\sigma^2=\frac{\sum x_i^2f_i}N-\bar x^2\) · \(CV=\frac\sigma{\bar x}\)', 'Mediana: dato central ordenado · cuartiles Q₁, Q₃']),
    ('Bidimensional', '10', [r'\(s_{xy}=\frac{\sum xy}n-\bar x\bar y\) · \(r=\frac{s_{xy}}{s_xs_y}\)', r'\(y-\bar y=\frac{s_{xy}}{s_x^2}(x-\bar x)\)']),
    ('Probabilidad', '11', [r'\(P(A\cup B)=P(A)+P(B)-P(A\cap B)\) · \(P(A|B)=\frac{P(A\cap B)}{P(B)}\)', r'Total \(\sum P(A_i)P(B|A_i)\) · Bayes \(\frac{P(A_i)P(B|A_i)}{P(B)}\)']),
    ('Distribuciones', '12', [r'\(B(n,p)\): \(\binom nk p^k(1-p)^{n-k}\), \(\mu=np\), \(\sigma=\sqrt{np(1-p)}\)', r'\(Z=\frac{X-\mu}\sigma\) · 68-95-99,7']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender las Matemáticas Aplicadas a las Ciencias Sociales I de 1.º de Bachillerato desde cero, con la base que pedirá 2.º y la PAU.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
