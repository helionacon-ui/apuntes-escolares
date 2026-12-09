"""Páginas fijas de la guía de Química (2.º Bachillerato)."""
from paginas_comunes import paginas
from . import curriculo, pau

CHULETA = [
    ('Átomo', '01', [r'\(E=h\nu=\frac{hc}\lambda\quad E_n=-\frac{13{,}6}{n^2}\) eV (H)',
                     r'Números cuánticos: \(n\ge1,\ 0\le l\le n-1,\ -l\le m_l\le l,\ m_s=\pm\frac12\)',
                     r'Aufbau (n + l), Pauli, Hund']),
    ('Tabla periódica', '02', [r'Radio: ↓ grupo, ← periodo · EI, AE, EN: ↑ grupo, → periodo',
                               r'Cationes menores y aniones mayores que su átomo']),
    ('Enlace', '03', [r'TRPECV: 2 lineal, 3 trigonal, 4 tetraédrica (piramidal, angular)',
                      r'Born-Haber: \(\Delta H_f=\Delta H_{sub}+EI+\frac12D+AE+U\)',
                      r'Fuerzas: puente de H &gt; dipolo-dipolo &gt; dispersión']),
    ('Termoquímica', '04', [r'\(\Delta H^\circ_r=\sum n\Delta H^\circ_f(p)-\sum n\Delta H^\circ_f(r)\)',
                            r'Con enlaces: \(\Delta H=\sum E(\text{rotos})-\sum E(\text{formados})\)',
                            r'\(Q_p=Q_v+\Delta n\,RT\)']),
    ('Espontaneidad', '05', [r'\(\Delta G=\Delta H-T\Delta S\quad T_{eq}=\frac{\Delta H}{\Delta S}\)',
                             r'ΔS en kJ/K antes de multiplicar por T']),
    ('Cinética', '06', [r'\(v=k[A]^\alpha[B]^\beta\quad t_{1/2}=\frac{\ln2}k\) (orden 1)',
                        r'\(\ln\frac{k_2}{k_1}=\frac{E_a}R\left(\frac1{T_1}-\frac1{T_2}\right)\)']),
    ('Equilibrio', '07', [r'\(K_p=K_c(RT)^{\Delta n}\quad K_c=\frac{c\alpha^2}{1-\alpha}\) (disociación)',
                          r'Le Chatelier: solo T cambia K']),
    ('Solubilidad', '08', [r'AB: \(K_s=s^2\) · AB₂: \(K_s=4s^3\)',
                           r'Precipita si \(Q&gt;K_s\) (tras mezclar)']),
    ('Ácido-base', '09', [r'\(pH=-\log[H_3O^+]\quad pH+pOH=14\quad K_aK_b=K_w\)',
                          r'Débil: \(K_a=\frac{x^2}{c-x}\) · Hidrólisis: \(K_h=K_w/K_a\)',
                          r'Valoración: \(n_{H^+}=n_{OH^-}\)']),
    ('Redox', '10', [r'Ion-electrón: O con H₂O, H con H⁺, carga con e⁻',
                     r'MnO₄⁻ → Mn²⁺ (5 e⁻) · Cr₂O₇²⁻ → 2Cr³⁺ (6 e⁻)']),
    ('Electroquímica', '11', [r'\(E^\circ=E^\circ_{cát}-E^\circ_{án}\quad\Delta G^\circ=-nFE^\circ\)',
                              r'\(m=\frac{ItM}{nF}\quad F=96\,485\) C/mol']),
    ('Orgánica', '12', [r'Adición (Markovnikov), sustitución, eliminación, condensación',
                        r'Isomería: cadena, posición, función, cis/trans, óptica (C quiral)']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=pau, chuleta=CHULETA,
                       para='Para preparar Química de 2.º de Bachillerato desde cero hasta el nivel de la PAU de la Región de Murcia.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos + 12 problemas tipo PAU', '✔ Test en cada tema']))
