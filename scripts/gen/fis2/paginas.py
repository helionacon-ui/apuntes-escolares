"""Páginas fijas de la guía de Física (2.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('Gravitación', '01', [r'\(F=G\frac{Mm}{r^2}\quad g=G\frac M{r^2}\quad G=6{,}67\cdot10^{-11}\)',
                           r'Campo nulo entre dos masas: \(x=\frac d{1+\sqrt{M_2/M_1}}\)',
                           r'Kepler: \(T^2=\frac{4\pi^2}{GM}r^3\); \(r_Pv_P=r_Av_A\)']),
    ('Satélites', '02', [r'\(E_p=-\frac{GMm}r\quad V=-\frac{GM}r\quad W=-\Delta E_p\)',
                         r'\(v_o=\sqrt{\frac{GM}r}\quad T=2\pi\sqrt{\frac{r^3}{GM}}\quad E=-\frac{GMm}{2r}\)',
                         r'\(v_e=\sqrt{\frac{2GM}R}\)']),
    ('Campo eléctrico', '03', [r'\(F=k\frac{q_1q_2}{r^2}\quad E=k\frac q{r^2}\quad V=k\frac qr\quad k=9\cdot10^9\)',
                               r'\(W_{A\to B}=q(V_A-V_B)\quad |q|\Delta V=\frac12mv^2\)']),
    ('Campo magnético', '04', [r'\(\vec F=q\vec v\times\vec B\quad r=\frac{mv}{|q|B}\quad T=\frac{2\pi m}{|q|B}\)',
                               r'Hilo \(\frac{\mu_0I}{2\pi d}\) · espira \(\frac{\mu_0I}{2R}\) · solenoide \(\mu_0\frac NLI\)',
                               r'\(\vec F=I\vec L\times\vec B\quad\frac FL=\frac{\mu_0I_1I_2}{2\pi d}\)']),
    ('Inducción', '05', [r'\(\Phi=BS\cos\theta\quad\varepsilon=-N\frac{d\Phi}{dt}\)',
                         r'\(\varepsilon=BLv\quad\varepsilon_{max}=NBS\omega\quad\frac{V_2}{V_1}=\frac{N_2}{N_1}\)']),
    ('MAS', '06', [r'\(x=A\sin(\omega t+\varphi_0)\quad v=\pm\omega\sqrt{A^2-x^2}\quad a=-\omega^2x\)',
                   r'\(\omega=\sqrt{k/m}\quad T_{péndulo}=2\pi\sqrt{L/g}\quad E=\frac12kA^2\)']),
    ('Ondas', '07', [r'\(y=A\sin(\omega t-kx)\quad k=\frac{2\pi}\lambda\quad v=\lambda f=\frac\omega k\)',
                     r'\(I=\frac P{4\pi r^2}\quad\beta=10\log\frac I{I_0}\quad I_0=10^{-12}\ \mathrm{W/m^2}\)']),
    ('Luz', '08', [r'\(n=\frac cv\quad n_1\sin\theta_1=n_2\sin\theta_2\quad\sin\theta_L=\frac{n_2}{n_1}\)',
                   r'γ &gt; X &gt; UV &gt; visible &gt; IR &gt; microondas &gt; radio (frecuencia)']),
    ('Óptica geométrica', '09', [r"Lente: \(\frac1{s'}-\frac1s=\frac1{f'}\), \(A=\frac{s'}s\), \(P=\frac1{f'}\)",
                                 r"Espejo: \(\frac1{s'}+\frac1s=\frac2R\), \(A=-\frac{s'}s\)",
                                 r'Miopía: divergente · hipermetropía y presbicia: convergente']),
    ('Relatividad', '10', [r'\(\gamma=\frac1{\sqrt{1-v^2/c^2}}\quad\Delta t=\gamma\Delta t_0\quad L=\frac{L_0}\gamma\)',
                           r'\(E=\gamma mc^2\quad E_c=(\gamma-1)mc^2\)']),
    ('Cuántica', '11', [r'\(E=hf=\frac{hc}\lambda\quad hf=W_0+E_c\quad E_c=eV_0\)',
                        r'\(\lambda=\frac h{mv}\quad\Delta x\Delta p\ge\frac h{4\pi}\quad h=6{,}63\cdot10^{-34}\)']),
    ('Nuclear', '12', [r'\(\Delta m=Zm_p+Nm_n-m\quad E=\Delta mc^2\quad1\ \mathrm u\to931{,}5\) MeV',
                       r'\(N=N_0e^{-\lambda t}\quad T_{1/2}=\frac{\ln2}\lambda\quad A=\lambda N\)']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar Física de 2.º de Bachillerato desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos + PAU 2025', '✔ Test en cada tema']))
