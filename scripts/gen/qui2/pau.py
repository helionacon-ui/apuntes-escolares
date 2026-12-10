"""Problemas tipo PAU de Química (Región de Murcia). Enunciados y datos propios, inspirados en los temas
de la PAU 2025; NO son los enunciados oficiales. Resultados comprobados en scripts/verifica_qui2.py."""

TITULO = 'Problemas tipo PAU de Murcia resueltos'
INTRO = 'El examen de Química de Murcia propone preguntas con contexto real (minería de la Sierra de Cartagena, calidad del agua, antiácidos, corrosión…) que mezclan varios temas. Aquí tienes dos bloques de problemas en ese estilo, con la solución paso a paso.'
AVISO = 'Estos problemas son <b>de elaboración propia</b>: se inspiran en los temas de la PAU 2025 de Murcia, pero los enunciados y los datos son nuestros, no los oficiales.'
VERIFICADO = ' y cada resultado está comprobado con Python'

FUENTES = [
    ('Examen oficial PAU 2026, junio', 'https://www.examenesdepau.com/examen/murcia-quimica-ebau-2026-ordinaria/7MyVru/'),
    ('Examen oficial PAU 2026, julio', 'https://www.examenesdepau.com/examen/murcia-quimica-ebau-2026-extraordinaria/iN6LNo/'),
    ('PAU 2025 ordinaria de Química (selectividad.academy)', 'https://www.selectividad.academy/examenes/murcia/quimica/2025-ordinaria'),
    ('PAU 2025 extraordinaria de Química (selectividad.academy)', 'https://www.selectividad.academy/examenes/murcia/quimica/2025-extraordinaria'),
]

A = dict(id='bloque1', nombre='Bloque 1: materiales, agua y salud', q=[
    dict(id='1', pre='Problema', t='Las pantallas táctiles y el ITO', temas='1, 2', enun=r'''<p>Las pantallas táctiles llevan una capa de óxido de indio y estaño (ITO). a) Escribe la configuración electrónica del indio (Z = 49) y del estaño (Z = 50) e indica su periodo y grupo. b) ¿Cuál tiene mayor radio atómico? ¿Y mayor primera energía de ionización? Razónalo.</p>''',
         sol=r'''<p>a) In: [Kr] 4d¹⁰ 5s² 5p¹, periodo 5, grupo 13. Sn: [Kr] 4d¹⁰ 5s² 5p², periodo 5, grupo 14.</p><p>b) En el mismo periodo, el Sn tiene un protón más con electrones en la misma capa: más carga nuclear efectiva, los electrones están más atraídos.</p><p class="sol-ok">Mayor radio: In. Mayor energía de ionización: Sn.</p>'''),
    dict(id='2', pre='Problema', t='El cloroformo', temas='3', enun=r'''<p>Para la molécula de triclorometano (CHCl₃): a) dibuja su estructura de Lewis; b) predice su geometría con la TRPECV y la hibridación del carbono; c) ¿es polar?</p>''',
         sol=r'''<p>a) C central con un enlace sencillo al H y a cada Cl; cada Cl con tres pares solitarios.</p><p>b) Cuatro pares enlazantes y ninguno solitario: tetraédrica, sp³.</p><p class="sol-ok">c) Sí: los enlaces C–Cl y C–H tienen polaridades distintas y no se anulan.</p>'''),
    dict(id='3', pre='Problema', t='Un antiácido de bicarbonato', temas='9, 4', enun=r'''<p>Un sobre de antiácido contiene 2,0 g de NaHCO₃. a) Escribe la reacción con el HCl del estómago. b) ¿Qué volumen de HCl 0,1 M neutraliza? c) ¿Qué volumen de CO₂ se forma a 37 °C y 1 atm? (Na = 23; C = 12; O = 16; H = 1; R = 0,082 atm·L/(mol·K))</p>''',
         sol=r'''<p>a) \(\mathrm{NaHCO_3+HCl\to NaCl+H_2O+CO_2}\).</p><p>b) \(n=2{,}0/84{,}0=0{,}0238\) mol; \(V=0{,}0238/0{,}1=0{,}238\) L.</p><p>c) \(V=\frac{nRT}{P}=0{,}0238\cdot0{,}082\cdot310=0{,}605\) L.</p><p class="sol-ok">238 mL de HCl; 0,61 L de CO₂.</p>'''),
    dict(id='4', pre='Problema', t='El ácido fórmico de las hormigas', temas='9', enun=r'''<p>Una disolución 0,05 M de ácido metanoico (HCOOH) tiene pH = 2,53. a) Calcula \(K_a\) y el grado de disociación. b) ¿La disolución de HCOONa será ácida, básica o neutra? Razónalo.</p>''',
         sol=r'''<p>a) \([H_3O^+]=10^{-2{,}53}=2{,}95\cdot10^{-3}\) M. \(K_a=\frac{(2{,}95\cdot10^{-3})^2}{0{,}05-2{,}95\cdot10^{-3}}=1{,}85\cdot10^{-4}\); \(\alpha=5{,}9\) %.</p><p>b) El HCOO⁻ es la base conjugada de un ácido débil: \(\mathrm{HCOO^-+H_2O\rightleftharpoons HCOOH+OH^-}\).</p><p class="sol-ok">\(K_a=1{,}85\cdot10^{-4}\); α ≈ 5,9 %; disolución básica.</p>'''),
    dict(id='5', pre='Problema', t='Oxígeno disuelto en el Mar Menor', temas='10', enun=r'''<p>Por el método Winkler, el oxígeno de 100 mL de agua acaba liberando yodo, que se valora con 6,5 mL de tiosulfato de sodio 0,01 M. Cada mol de O₂ equivale a 4 mol de tiosulfato. a) Calcula el oxígeno disuelto en mg/L. b) Ajusta \(\mathrm{I_2+S_2O_3^{2-}\to I^-+S_4O_6^{2-}}\).</p>''',
         sol=r'''<p>a) \(n(\mathrm{S_2O_3^{2-}})=6{,}5\cdot10^{-5}\) mol ⇒ \(n(\mathrm O_2)=1{,}625\cdot10^{-5}\) mol = 0,52 mg en 100 mL.</p><p>b) \(\mathrm{I_2+2e^-\to2I^-}\); \(\mathrm{2S_2O_3^{2-}\to S_4O_6^{2-}+2e^-}\).</p><p class="sol-ok">5,2 mg/L de O₂; \(\mathrm{I_2+2S_2O_3^{2-}\to2I^-+S_4O_6^{2-}}\).</p>'''),
    dict(id='6', pre='Problema', t='Velocidad de una reacción', temas='6', enun=r'''<p>Para \(\mathrm{2A+B\to C}\) se mide la velocidad inicial: [A] = 0,1, [B] = 0,1 → \(v=5\cdot10^{-4}\); [A] = 0,2, [B] = 0,1 → \(v=2\cdot10^{-3}\); [A] = 0,1, [B] = 0,3 → \(v=1{,}5\cdot10^{-3}\) (mol/L y mol·L⁻¹·s⁻¹). Halla los órdenes, la constante y sus unidades.</p>''',
         sol=r'''<p>Al duplicar [A], v ×4: orden 2. Al triplicar [B], v ×3: orden 1. \(k=\frac{5\cdot10^{-4}}{0{,}1^2\cdot0{,}1}=0{,}5\).</p><p class="sol-ok">\(v=0{,}5\,[A]^2[B]\); k = 0,5 L²·mol⁻²·s⁻¹.</p>'''),
])

B = dict(id='bloque2', nombre='Bloque 2: minería, energía y corrosión', q=[
    dict(id='1', pre='Problema', t='Tostación de la pirita', temas='4, 10', enun=r'''<p>En la Sierra Minera se tostaba pirita: \(\mathrm{4FeS_2+11O_2\to2Fe_2O_3+8SO_2}\). a) Calcula ΔH° con \(\Delta H_f^\circ\) (kJ/mol): FeS₂ −178,2; Fe₂O₃ −824,2; SO₂ −296,8. b) ¿Qué masa de SO₂ se obtiene de 1 t de mineral con un 80 % de FeS₂? (Fe = 55,85; S = 32,07; O = 16)</p>''',
         sol=r'''<p>a) \(\Delta H^\circ=2(-824{,}2)+8(-296{,}8)-4(-178{,}2)=-3310\) kJ (por cada 4 mol de FeS₂).</p><p>b) \(n(\mathrm{FeS_2})=800\,000/119{,}98=6668\) mol ⇒ 13 336 mol de SO₂ × 64,06 g/mol.</p><p class="sol-ok">ΔH° = −3310 kJ; 854 kg de SO₂.</p>'''),
    dict(id='2', pre='Problema', t='La galena', temas='8', enun=r'''<p>La galena (PbS) es la mena de plomo de la Sierra de Cartagena. Con \(K_s(\mathrm{PbS})=8\cdot10^{-28}\): a) calcula su solubilidad en mol/L; b) explica por qué es todavía menos soluble en una disolución de Na₂S.</p>''',
         sol=r'''<p>a) \(s=\sqrt{8\cdot10^{-28}}=2{,}83\cdot10^{-14}\) M.</p><p class="sol-ok">b) Efecto del ion común: el S²⁻ añadido desplaza \(\mathrm{PbS\rightleftharpoons Pb^{2+}+S^{2-}}\) hacia el sólido.</p>'''),
    dict(id='3', pre='Problema', t='Bombona de butano', temas='4', enun=r'''<p>Para quemar 1 kg de butano (C₄H₁₀): a) escribe la combustión ajustada; b) calcula el volumen de O₂ y de aire (21 % de O₂) en condiciones normales. (C = 12,01; H = 1,008)</p>''',
         sol=r'''<p>a) \(\mathrm{C_4H_{10}+\tfrac{13}{2}O_2\to4CO_2+5H_2O}\).</p><p>b) \(n=1000/58{,}12=17{,}2\) mol ⇒ 111,8 mol de O₂ × 22,4 L/mol = 2505 L.</p><p class="sol-ok">2,5 m³ de O₂; unos 11,9 m³ de aire.</p>'''),
    dict(id='4', pre='Problema', t='Aluminio y corrosión', temas='11', enun=r'''<p>\(E^\circ(\mathrm{Al^{3+}/Al})=-1{,}66\) V; \(E^\circ(\mathrm{Cu^{2+}/Cu})=+0{,}34\) V; \(E^\circ(\mathrm{Fe^{2+}/Fe})=-0{,}44\) V. a) Calcula la fem de la pila Al–Cu y ΔG° de \(\mathrm{2Al+3Cu^{2+}\to2Al^{3+}+3Cu}\). b) ¿Serviría el aluminio como ánodo de sacrificio para el hierro? ¿Por qué no se corroe el aluminio al aire?</p>''',
         sol=r'''<p>a) \(E^\circ=0{,}34-(-1{,}66)=2{,}00\) V. Se transfieren 6 e⁻: \(\Delta G^\circ=-6\cdot96485\cdot2{,}00\).</p><p>b) Sí, porque es más reductor que el hierro. Al aire se cubre de Al₂O₃, una capa fina e impermeable que lo protege (pasivación).</p><p class="sol-ok">2,00 V; ΔG° = −1158 kJ.</p>'''),
    dict(id='5', pre='Problema', t='Ácido benzoico como conservante', temas='9', enun=r'''<p>El ácido benzoico (E-210) tiene \(K_a=6{,}3\cdot10^{-5}\). Calcula el pH de una disolución 0,02 M y el porcentaje disociado.</p>''',
         sol=r'''<p>\(\frac{x^2}{0{,}02-x}=6{,}3\cdot10^{-5}\Rightarrow x=1{,}09\cdot10^{-3}\) M.</p><p class="sol-ok">pH = 2,96; α ≈ 5,5 %.</p>'''),
    dict(id='6', pre='Problema', t='Dióxido de nitrógeno', temas='7', enun=r'''<p>En un matraz de 1 L a 25 °C se introducen 0,1 mol de N₂O₄. Para \(\mathrm{N_2O_4\rightleftharpoons2NO_2}\), \(K_c=4{,}6\cdot10^{-3}\). a) Calcula las concentraciones en el equilibrio y α. b) ¿Qué ocurre si se reduce el volumen a la mitad?</p>''',
         sol=r'''<p>a) \(\frac{(2x)^2}{0{,}1-x}=4{,}6\cdot10^{-3}\Rightarrow x=0{,}0102\). [NO₂] = 0,0203 M; [N₂O₄] = 0,0898 M; α = 10,2 %.</p><p class="sol-ok">b) Aumenta la presión: se desplaza hacia N₂O₄ (menos moles de gas) y α disminuye.</p>'''),
])

EXAMENES = [A, B]
