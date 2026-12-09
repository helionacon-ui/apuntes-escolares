from svgs import *
from ._fig import tabla


def figs():
    P = Plot(460, 260, (0, 10), (0, 22), pad=38)
    P.axes(xt=[2, 4, 6, 8], yt=[5, 10, 15, 20], xl='posición', yl='h (m)')
    import math
    f = lambda x: 20 - 18 * (1 - math.cos(x * math.pi / 5)) / 2 if x < 5 else 2 + 8 * (1 - math.cos((x - 5) * math.pi / 5)) / 2
    P.curve(f, 0, 10, c=FG, w=3)
    P.dot(0.05, 20, AC, 6, 'A: Eₚ máx, v = 0', 14, 12)
    P.dot(5, 2, C2, 6, 'B: v = 18,8 m/s', 8, 16)
    P.dot(10, 10, C4, 6, 'C: v = 14 m/s', -100, -10)
    f1 = P.render('Montaña rusa sin rozamiento: la energía mecánica se conserva')
    rows = [('Trabajo', 'W = F·Δx·cos α (J)', AC), ('Energía cinética', 'E_c = ½ m v²', C2), ('Energía potencial', 'E_p = m g h', C3), ('Potencial elástica', 'E_pe = ½ k Δx²', C4),
            ('Fuerzas vivas', 'W_total = ΔE_c', C5), ('Potencia', 'P = W/t = F·v (W)', C6)]
    f2 = tabla(rows, x2=190, size=13, label='Trabajo, energía y potencia')
    return [('Conservación', f1, 'La energía potencial se convierte en cinética al bajar y al revés al subir.'),
            ('Fórmulas', f2, 'Con rozamiento, la energía mecánica disminuye: se transforma en calor.')]


T = dict(
    n=11, id='energia', titulo='Trabajo, energía y potencia', bloque='Física', saberes=['F1'],
    objetivo='Calcular trabajo y potencia, aplicar el teorema de la energía cinética y el principio de conservación de la energía mecánica, e incluir el trabajo del rozamiento como disipación.',
    flash=[
        'W = F·d·cos α; si la fuerza es perpendicular al desplazamiento, W = 0.',
        'E_c = ½mv²; E_p = mgh; E_pe = ½kx².',
        'Sin rozamiento: E_c + E_p = constante.',
        'Con rozamiento: E_m,final = E_m,inicial − |W_roz|.',
        'Potencia P = W/t; 1 kW·h = 3,6·10⁶ J.',
    ],
    cero=[
        'La energía ni se crea ni se destruye: se transforma.',
        'Al subir una cuesta ganas energía potencial; al bajar la conviertes en velocidad.',
        'La potencia dice lo rápido que se hace un trabajo.',
    ],
    fondo=[
        ('Trabajo', r'''<p>Una fuerza constante hace un trabajo \(W=\vec F\cdot\Delta\vec r=F\,\Delta r\cos\alpha\). Tirar de un carro con 50 N formando 30° con el suelo a lo largo de 10 m: \(W=50\cdot10\cos30°=433\) J. La normal y el peso en un movimiento horizontal no hacen trabajo. El rozamiento hace trabajo negativo. En una gráfica F-x, el trabajo es el área.</p>'''),
        ('Energía cinética y potencial', r'''<p>El <b>teorema de las fuerzas vivas</b>: el trabajo de todas las fuerzas es igual a la variación de energía cinética, \(W=\Delta E_c\). Las fuerzas <b>conservativas</b> (peso, elástica) tienen asociada una energía potencial: \(E_p=mgh\), \(E_{pe}=\tfrac12kx^2\). Su trabajo no depende del camino: \(W_{cons}=-\Delta E_p\).</p>'''),
        ('Conservación de la energía mecánica', r'''<p>Si solo actúan fuerzas conservativas, \(E_c+E_p\) se mantiene. Una vagoneta que baja 18 m sin rozamiento llega a \(v=\sqrt{2\cdot9{,}8\cdot18}=18{,}8\) m/s. Si hay rozamiento, la energía mecánica perdida es el trabajo del rozamiento, que acaba como energía térmica: \(E_{m,f}=E_{m,i}+W_{roz}\) (con \(W_{roz}<0\)).</p>'''),
        ('Potencia y rendimiento', r'''<p>La <b>potencia</b> es el trabajo por unidad de tiempo: \(P=\frac Wt=Fv\). Un montacargas que sube 500 kg 10 m en 20 s desarrolla 2450 W. El <b>rendimiento</b> compara la energía útil con la consumida. El kilovatio-hora es una unidad de energía, no de potencia: lo que se paga en la factura de la luz.</p>
<div class="box trap"><b>Cuidado</b> Llevar una maleta en horizontal a velocidad constante no hace trabajo físico sobre ella, aunque canse.</div>'''),
    ],
    reel='f1-t11-energia', sim=('montana', 'Montaña rusa', 'Suelta la vagoneta desde una altura y añade rozamiento: verás las barras de energía cinética, potencial y disipada en cada punto.'),
    ejemplos=[
        dict(t='Conservación', enun='Una vagoneta parte del reposo a 20 m de altura. Sin rozamiento, ¿qué velocidad lleva a 2 m y a 10 m de altura?',
             sol=r'''<p>\(v=\sqrt{2g\Delta h}\): \(\Delta h=18\) m y \(\Delta h=10\) m.</p><p class="sol-ok">18,8 m/s y 14 m/s.</p>'''),
        dict(t='Con rozamiento', enun='Un trineo de 2 kg baja desde 5 m de altura y llega abajo a 8 m/s. ¿Cuánta energía se ha disipado?',
             sol=r'''<p>\(E_{p}=2\cdot9{,}8\cdot5=98\) J; \(E_c=\tfrac12\cdot2\cdot64=64\) J.</p><p class="sol-ok">34 J convertidos en calor.</p>'''),
        dict(t='Energía elástica', enun='Un muelle de k = 400 N/m comprimido 10 cm lanza una bola de 0,2 kg. ¿Con qué velocidad sale?',
             sol=r'''<p>\(\tfrac12\cdot400\cdot0{,}01=\tfrac12\cdot0{,}2\,v^2\Rightarrow v^2=20\).</p><p class="sol-ok">4,47 m/s.</p>'''),
    ],
    test=[
        dict(q='Si se duplica la velocidad, la energía cinética…', o=[('se cuadruplica', True, 'Depende de v².'), ('se duplica', False, 'No.'), ('no cambia', False, 'No.'), ('se reduce', False, 'No.')]),
        dict(q='El trabajo del peso al mover un objeto horizontalmente es…', o=[('cero', True, 'cos 90° = 0.'), ('mgh', False, 'No hay h.'), ('negativo', False, 'No.'), ('igual a la E_c', False, 'No.')]),
        dict(q='1 kW·h son…', o=[('3,6·10⁶ J', True, '1000 W · 3600 s.'), ('1000 J', False, 'No.'), ('3600 J', False, 'No.'), ('60 J', False, 'No.')]),
        dict(q='Con rozamiento, la energía mecánica…', o=[('disminuye', True, 'Se disipa como calor.'), ('se conserva', False, 'Solo sin rozamiento.'), ('aumenta', False, 'No.'), ('es cero', False, 'No.')]),
    ],
    trucos=['Dibuja estado inicial y final, y escribe la energía en cada uno.', 'Elige el nivel h = 0 en el punto más bajo.', 'Si no te piden tiempos, piensa en energía antes que en Newton.'],
    errores=['Olvidar el cos α del trabajo.', 'Confundir kW con kW·h.', 'Contar el rozamiento como energía ganada.'],
    videos=[('X1cyOu1iwds', 'Conservación de la energía mecánica (FyQ 1.º Bach)', 'AntonioProfe')],
    mas=r'''<p>El simulador «Energía en la pista de patinaje» de PhET muestra los gráficos de energía de un patinador. Diseña una pista y comprueba qué pasa al añadir rozamiento.</p>''',
)
