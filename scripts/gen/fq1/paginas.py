"""Páginas fijas de la guía de Física y Química (1.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Mol', '01', [r'\(n=\frac mM\); \(N=n\,N_A\); \(N_A=6{,}022\cdot10^{23}\)', 'Fórmula empírica: % / masa atómica → dividir por el menor']),
    ('Gases y disoluciones', '02', [r'\(pV=nRT\); \(R=0{,}082\) atm·L/(mol·K); \(T(K)=T(°C)+273\)', r'\(p_i=x_i\,p\); \(M=\frac{n}{V}\); \(M_1V_1=M_2V_2\)']),
    ('Átomo', '03', ['Orden: 1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p 6s…', 'Radio ↓ a la derecha, ↑ hacia abajo; energía de ionización y electronegatividad, al revés']),
    ('Enlace', '04', ['Iónico (metal + no metal), covalente (no metales), metálico', 'TRPECV: 2 pares lineal, 3 trigonal, 4 tetraédrica; puente de H: H–F, H–O, H–N']),
    ('Estequiometría', '05', ['Ajustar → moles → proporción → magnitud pedida', 'Limitante: menor n/coeficiente · rendimiento = real/teórico·100']),
    ('Orgánica', '06', ['-ano, -eno, -ino, -ol, -al, -ona, -oico, -oato, -amina, -amida', 'Isómeros: cadena, posición, función, geométrica']),
    ('Cinemática', '07', [r'\(v=v_0+at\); \(x=x_0+v_0t+\tfrac12at^2\); \(v^2-v_0^2=2a\Delta x\)', r'Caída libre: \(a=-g=-9{,}8\) m/s²']),
    ('Tiro y circular', '08', [r'\(x=v_0\cos\alpha\,t\); \(y=y_0+v_0\,\mathrm{sen}\,\alpha\,t-\tfrac12gt^2\)', r'\(v=\omega R\); \(a_n=\frac{v^2}R\); \(\omega=\frac{2\pi}T\)']),
    ('Dinámica', '09', [r'\(\sum\vec F=m\vec a\); \(F_r=\mu N\); plano: \(P_x=mg\,\mathrm{sen}\,\alpha\), \(N=mg\cos\alpha\)', r'\(\vec p=m\vec v\); \(\vec F\Delta t=\Delta\vec p\)']),
    ('Fuerzas', '10', [r'\(F=G\frac{Mm}{r^2}\); \(g=\frac{GM}{R^2}\); \(v_{orb}=\sqrt{\frac{GM}r}\)', r'\(F=k\Delta x\); \(\sum F_n=m\frac{v^2}R\); equilibrio \(\sum F=0,\ \sum M=0\)']),
    ('Energía', '11', [r'\(W=F\Delta r\cos\alpha\); \(E_c=\tfrac12mv^2\); \(E_p=mgh\); \(E_{pe}=\tfrac12kx^2\)', r'\(W_{total}=\Delta E_c\); \(P=\frac Wt=Fv\)']),
    ('Calor', '12', [r'\(Q=mc\Delta T\); \(Q=mL\); \(\sum Q=0\)', r'\(\Delta U=Q+W\) (IUPAC); \(\eta=\frac W{Q_c}\)']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para aprender la Física y Química de 1.º de Bachillerato desde cero, con la base que pedirán la Física y la Química de 2.º.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
