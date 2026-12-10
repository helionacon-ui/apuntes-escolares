from svgs import *
from ._fig import tabla


def figs():
    P = Plot(460, 260, (0, 820), (-30, 130), pad=40)
    P.axes(xt=[200, 400, 600, 800], yt=[0, 50, 100], xl='Q (kJ)', yl='T (°C)')
    q = [0, 41.8, 375.8, 793.8, 820]
    T = [-20, 0, 0, 100, 100]
    for i in range(4):
        P.seg(q[i], T[i], q[i + 1], T[i + 1], [AC, C2, C4, C6][i], 3)
    P.label(210, 10, 'fusión (334 kJ)', C2, 12, 'middle')
    P.label(560, 42, 'agua líquida (418 kJ)', C4, 12, 'middle')
    P.label(800, 110, 'ebullición', C6, 12, 'end')
    f1 = P.render('Curva de calentamiento de 1 kg de hielo desde −20 °C')
    rows = [('Calor sensible', 'Q = m·c·ΔT ; c(agua) = 4180 J/(kg·K)', AC), ('Calor latente', 'Q = m·L ; L_f(hielo) = 334 kJ/kg', C2), ('Equilibrio térmico', 'Σ Q = 0 (el que cede = el que gana)', C3),
            ('Primer principio', 'ΔU = Q + W (criterio IUPAC)', C4), ('Trabajo de un gas', 'W = −p·ΔV (a p constante)', C5), ('Rendimiento', 'η = W útil / Q absorbido', C6)]
    f2 = tabla(rows, x2=150, size=12.5, label='Calor y termodinámica')
    return [('Cambios de estado', f1, '1 kg de hielo a −20 °C hasta vapor. Durante un cambio de estado la temperatura no cambia: la energía rompe las uniones.'),
            ('Fórmulas', f2, 'Criterio IUPAC: calor y trabajo que entran al sistema son positivos.')]


T = dict(
    n=12, id='calor', titulo='Calor y primer principio de la termodinámica', bloque='Física', saberes=['F2'],
    objetivo='Distinguir calor, temperatura y energía interna, calcular intercambios de calor con cambios de temperatura y de estado, y aplicar el primer principio de la termodinámica y el concepto de rendimiento de las máquinas térmicas.',
    flash=[
        'Temperatura: mide la energía cinética media de las partículas. Calor: energía que pasa por diferencia de temperatura.',
        'Q = m·c·ΔT ; en cambios de estado Q = m·L.',
        'Equilibrio térmico: calor cedido = calor absorbido.',
        'ΔU = Q + W (IUPAC): Q y W positivos si entran en el sistema.',
        'Ninguna máquina térmica tiene rendimiento del 100 % (segundo principio).',
    ],
    cero=[
        'El calor pasa siempre del cuerpo caliente al frío hasta igualar temperaturas.',
        'El agua tarda en calentarse porque tiene un calor específico muy alto.',
        'Mientras el hielo se funde, su temperatura sigue en 0 °C.',
    ],
    fondo=[
        ('Calor y temperatura', r'''<p>La <b>temperatura</b> está relacionada con la energía cinética media de las partículas; la <b>energía interna</b> es la suma de todas sus energías. El <b>calor</b> es energía en tránsito por una diferencia de temperatura, y el <b>trabajo</b>, energía transferida por fuerzas. Joule demostró que ambos son formas de transferir energía: su experimento con pesas y paletas calentaba el agua.</p>'''),
        ('Calor específico y latente', r'''<p>Para calentar 2 kg de agua de 20 a 80 °C: \(Q=2\cdot4180\cdot60=501{,}6\) kJ. El alto calor específico del agua suaviza el clima del litoral: el Mar Menor y el Mediterráneo hacen que Cartagena tenga inviernos más templados que el interior. En los <b>cambios de estado</b> la temperatura se mantiene: fundir 100 g de hielo a 0 °C exige \(0{,}1\cdot334=33{,}4\) kJ.</p>'''),
        ('Equilibrio térmico', r'''<p>Al mezclar cuerpos a distinta temperatura, el calor cedido por los calientes es igual al absorbido por los fríos: \(\sum m\,c\,(T_e-T_i)=0\). Mezclando 200 g de agua a 80 °C con 300 g a 20 °C: \(200(T_e-80)+300(T_e-20)=0\Rightarrow T_e=44\) °C. Con este método se mide el calor específico de un sólido en un calorímetro.</p>'''),
        ('Primer principio y máquinas térmicas', r'''<p>La energía interna de un sistema cambia por calor y trabajo: \(\Delta U=Q+W\) (criterio IUPAC). Si un gas absorbe 500 J y realiza un trabajo de 200 J al expandirse (\(W=-200\) J), \(\Delta U=300\) J. Una <b>máquina térmica</b> toma calor de un foco caliente, hace trabajo y cede el resto al foco frío; su rendimiento \(\eta=\frac{W}{Q_c}\) siempre es menor que 1. Un motor de gasolina ronda el 30 %.</p>
<div class="box trap"><b>Cuidado</b> Algunos libros usan \(\Delta U=Q-W\) con W el trabajo hecho <b>por</b> el gas. Comprueba qué criterio usa el enunciado.</div>'''),
    ],
    reel='f1-t12-calor', sim=('calor', 'Mezclas en el calorímetro', 'Mezcla dos masas de agua a distinta temperatura: verás la temperatura de equilibrio y las barras de calor cedido y absorbido.'),
    ejemplos=[
        dict(t='Temperatura de equilibrio', enun='Se mezclan 200 g de agua a 80 °C con 300 g a 20 °C. ¿Temperatura final?',
             sol=r'''<p>\(200(T-80)+300(T-20)=0\Rightarrow500T=22\,000\).</p><p class="sol-ok">44 °C.</p>'''),
        dict(t='Cambio de estado', enun='¿Qué calor hace falta para convertir 100 g de hielo a −10 °C en agua a 20 °C? (c_hielo = 2090 J/(kg·K))',
             sol=r'''<p>Calentar el hielo: \(0{,}1\cdot2090\cdot10=2090\) J. Fundir: 33 400 J. Calentar el agua: \(0{,}1\cdot4180\cdot20=8360\) J.</p><p class="sol-ok">43 850 J ≈ 43,9 kJ.</p>'''),
        dict(t='Primer principio', enun='Un gas absorbe 500 J de calor y se expande realizando 200 J de trabajo. ¿Cuánto varía su energía interna?',
             sol=r'''<p>\(Q=+500\) J, \(W=-200\) J (lo hace el gas).</p><p class="sol-ok">ΔU = +300 J.</p>'''),
    ],
    test=[
        dict(q='Durante la fusión del hielo a 1 atm, la temperatura…', o=[('se mantiene en 0 °C', True, 'Calor latente.'), ('sube', False, 'No hasta que se funde todo.'), ('baja', False, 'No.'), ('oscila', False, 'No.')]),
        dict(q='El calor fluye…', o=[('del cuerpo de mayor temperatura al de menor', True, 'Espontáneamente.'), ('del de más masa al de menos', False, 'No.'), ('del de más energía interna', False, 'No necesariamente.'), ('en ambos sentidos igual', False, 'No.')]),
        dict(q='Con el criterio IUPAC, si un gas se comprime, W es…', o=[('positivo', True, 'Se hace trabajo sobre él.'), ('negativo', False, 'Es al expandirse.'), ('cero', False, 'No.'), ('igual a Q', False, 'No.')]),
        dict(q='Un rendimiento del 100 % en una máquina térmica…', o=[('es imposible', True, 'Segundo principio.'), ('es posible sin rozamiento', False, 'No.'), ('es habitual', False, 'No.'), ('se da en los coches eléctricos', False, 'No son térmicas.')]),
    ],
    trucos=['ΔT en °C y en K es lo mismo.', 'Escribe ΔT siempre como final − inicial y la suma de calores igual a cero.', 'Separa cada tramo de la curva de calentamiento.'],
    errores=['Confundir calor con temperatura.', 'Olvidar el calor latente.', 'Mezclar criterios de signos del trabajo.'],
    videos=[('5YLAuJf6Ag8', 'Máquina térmica, rendimiento y ciclo de Carnot', 'Enrique Jemio')],
    mas=r'''<p>El segundo principio introduce la entropía. Busca qué es el ciclo de Carnot y por qué fija el máximo rendimiento posible entre dos temperaturas.</p>''',
)
