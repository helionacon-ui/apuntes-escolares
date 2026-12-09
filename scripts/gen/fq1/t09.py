from svgs import *
from ._fig import tabla
import math


def figs():
    b = arrow_defs()
    x0, y0, L, ang = 60, 200, 360, math.radians(30)
    x1, y1 = x0 + L * math.cos(ang), y0 - L * math.sin(ang)
    b += f'<polygon points="{x0},{y0} {x1:.1f},{y0} {x1:.1f},{y1:.1f}" fill="{FG}" opacity=".08" stroke="{FG}"/>'
    cx, cy = x0 + 200 * math.cos(ang), y0 - 200 * math.sin(ang)
    ux, uy = math.cos(ang), -math.sin(ang)
    nx, ny = -math.sin(ang), -math.cos(ang)
    bx, by = cx + nx * 20, cy + ny * 20
    pts = [(cx - ux * 24, cy - uy * 24), (cx + ux * 24, cy + uy * 24), (cx + ux * 24 + nx * 40, cy + uy * 24 + ny * 40), (cx - ux * 24 + nx * 40, cy - uy * 24 + ny * 40)]
    b += '<polygon points="' + ' '.join(f'{p:.1f},{q:.1f}' for p, q in pts) + f'" fill="{AC}" opacity=".3" stroke="{AC}"/>'
    b += line(bx, by, bx, by + 80, C4, 2.5, arrow=True) + txt(bx + 6, by + 92, 'P = mg', C4, 12.5, 'start', True)
    b += line(bx, by, bx + nx * 70, by + ny * 70, C2, 2.5, arrow=True) + txt(bx + nx * 70 - 4, by + ny * 70 - 6, 'N', C2, 13, 'end', True)
    b += line(bx, by, bx + ux * 60, by + uy * 60, C6, 2.5, arrow=True) + txt(bx + ux * 60 + 4, by + uy * 60 - 4, 'Fᵣ = μN', C6, 12.5, 'start', True)
    b += txt(x0 + 50, y0 - 8, '30°', FG, 13, 'middle')
    b += txt(470, 60, 'Pₓ = mg sen α', FG, 13, 'middle') + txt(470, 82, 'N = mg cos α', FG, 13, 'middle') + txt(470, 104, 'a = g(sen α − μ cos α)', AC, 12.5, 'middle', True)
    f1 = svg(540, 230, b, 'Fuerzas sobre un bloque que baja por un plano inclinado con rozamiento')
    rows = [('1.ª ley (inercia)', 'ΣF = 0 ⇔ v constante', AC), ('2.ª ley', 'ΣF = m·a', C2), ('3.ª ley', 'acción y reacción, en cuerpos distintos', C3),
            ('Momento lineal', 'p = m·v ; ΣF = Δp/Δt', C4), ('Conservación', 'si ΣF_ext = 0, p_total cte', C6), ('Impulso', 'I = F·Δt = Δp', C5)]
    f2 = tabla(rows, x2=140, size=13, label='Leyes de Newton y momento lineal')
    return [('Plano inclinado', f1, 'Se descomponen las fuerzas en la dirección del plano y la perpendicular.'),
            ('Leyes de la dinámica', f2, 'Las fuerzas de acción y reacción nunca se anulan: actúan sobre cuerpos distintos.')]


T = dict(
    n=9, id='dinamica', titulo='Dinámica: leyes de Newton y momento lineal', bloque='Física', saberes=['E1'],
    objetivo='Aplicar las leyes de Newton a situaciones con peso, normal, tensiones y rozamiento, incluidos planos inclinados y sistemas de cuerpos enlazados, y usar la conservación del momento lineal en choques y explosiones.',
    flash=[
        'ΣF = m·a: la suma de fuerzas da la aceleración.',
        'Peso P = mg; rozamiento Fᵣ = μN.',
        'Plano inclinado: Pₓ = mg sen α (a lo largo), P_y = mg cos α (perpendicular).',
        'Momento lineal p = mv; se conserva si no hay fuerzas exteriores.',
        'Acción y reacción actúan sobre cuerpos distintos.',
    ],
    cero=[
        'Las fuerzas cambian el movimiento: sin fuerza neta no hay aceleración.',
        'Cuanta más masa, más cuesta acelerar un objeto.',
        'Si empujas una pared, la pared te empuja a ti.',
    ],
    fondo=[
        ('Las tres leyes', r'''<p><b>Inercia</b>: un cuerpo sin fuerza neta sigue en reposo o en MRU. <b>Fundamental</b>: \(\sum\vec F=m\vec a\). <b>Acción-reacción</b>: si A empuja a B, B empuja a A con fuerza igual y opuesta. Para resolver: aislar cada cuerpo, dibujar su <b>diagrama de fuerzas</b>, elegir ejes y aplicar la segunda ley en cada eje.</p>'''),
        ('Rozamiento y plano inclinado', r'''<p>La fuerza de rozamiento se opone al deslizamiento y vale \(F_r=\mu N\) (dinámico); el estático puede valer desde 0 hasta \(\mu_e N\). En un plano inclinado de 30° con \(\mu=0{,}2\), un bloque baja con \(a=g(\sin30°-\mu\cos30°)=3{,}20\) m/s², independiente de su masa. Ojo: en el plano la normal es \(mg\cos\alpha\), no \(mg\).</p>'''),
        ('Cuerpos enlazados y tensiones', r'''<p>Si dos cuerpos van unidos por una cuerda ideal, tienen la misma aceleración y la cuerda tira de ambos con la misma tensión. Se plantea la segunda ley para cada uno y se resuelve el sistema. En un ascensor que sube acelerando, la báscula marca \(m(g+a)\): te notas «más pesado».</p>'''),
        ('Momento lineal', r'''<p>El momento \(\vec p=m\vec v\) cumple \(\sum\vec F=\frac{d\vec p}{dt}\). Si las fuerzas exteriores se anulan, el momento total se conserva: en un choque, un disparo o una explosión. Un cañón retrocede al disparar; un cohete avanza expulsando gases. El <b>impulso</b> \(F\Delta t\) explica los airbags: alargar el tiempo de frenado reduce la fuerza.</p>
<div class="box trap"><b>Cuidado</b> La normal no siempre es igual al peso: cambia en planos inclinados, si hay fuerzas oblicuas o en ascensores.</div>'''),
    ],
    reel='f1-t9-dinamica', sim=('plano', 'Plano inclinado', 'Cambia el ángulo, la masa y el coeficiente de rozamiento: verás las fuerzas a escala y si el bloque se queda quieto o desliza, con qué aceleración.'),
    ejemplos=[
        dict(t='Plano inclinado', enun='Un bloque de 5 kg baja por un plano de 30° con μ = 0,2. Halla la aceleración y la normal.',
             sol=r'''<p>\(N=5\cdot9{,}8\cos30°=42{,}4\) N. \(a=9{,}8(0{,}5-0{,}2\cdot0{,}866)\).</p><p class="sol-ok">a = 3,20 m/s²; N = 42,4 N.</p>'''),
        dict(t='Fuerza horizontal', enun='Se empuja una caja de 10 kg con 50 N horizontales; μ = 0,3. ¿Qué aceleración adquiere?',
             sol=r'''<p>\(F_r=0{,}3\cdot98=29{,}4\) N. \(a=\frac{50-29{,}4}{10}\).</p><p class="sol-ok">2,06 m/s².</p>'''),
        dict(t='Conservación del momento', enun='Un patinador de 60 kg en reposo lanza una mochila de 4 kg hacia delante a 6 m/s. ¿Con qué velocidad retrocede?',
             sol=r'''<p>\(0=4\cdot6+60\,v\Rightarrow v=-0{,}4\) m/s.</p><p class="sol-ok">0,4 m/s hacia atrás.</p>'''),
    ],
    test=[
        dict(q='Un coche a velocidad constante en línea recta tiene fuerza neta…', o=[('nula', True, '1.ª ley.'), ('hacia delante', False, 'El motor compensa el rozamiento.'), ('hacia atrás', False, 'No.'), ('igual al peso', False, 'No.')]),
        dict(q='En un plano inclinado sin otras fuerzas, la normal vale…', o=[('mg cos α', True, 'Componente perpendicular.'), ('mg', False, 'Solo en horizontal.'), ('mg sen α', False, 'Es la paralela.'), ('0', False, 'No.')]),
        dict(q='La Tierra atrae a una manzana con 1 N. La manzana atrae a la Tierra con…', o=[('1 N', True, '3.ª ley.'), ('casi 0 N', False, 'Igual fuerza, distinta aceleración.'), ('más de 1 N', False, 'No.'), ('depende de la masa', False, 'No.')]),
        dict(q='El momento lineal se conserva cuando…', o=[('la fuerza exterior neta es nula', True, 'Sistema aislado.'), ('no hay rozamiento interno', False, 'No basta ni es necesario.'), ('la velocidad es constante', False, 'No.'), ('siempre', False, 'No.')]),
    ],
    trucos=['Un diagrama de fuerzas por cuerpo, siempre.', 'Ejes paralelo y perpendicular al plano.', 'Comprueba que el rozamiento no hace moverse algo que estaba quieto.'],
    errores=['Poner N = mg en un plano inclinado.', 'Sumar acción y reacción en el mismo cuerpo.', 'Olvidar el signo de la velocidad en los choques.'],
    videos=[('9tbYjeOSvoM', 'Plano inclinado con rozamiento desde cero', 'seletube')],
    mas=r'''<p>Investiga por qué los coches modernos tienen zonas de deformación programada y cómo se relacionan con el impulso y el tiempo de choque.</p>''',
)
