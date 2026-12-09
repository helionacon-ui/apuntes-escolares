from svgs import *
from ._fig import tabla


def figs():
    b = arrow_defs()
    b += txt(30, 140, '●', FG, 16)
    b += line(40, 134, 150, 70, AC, 2.5) + line(40, 140, 150, 210, C4, 2.5)
    b += txt(90, 92, '0,4', AC, 13, bold=True) + txt(90, 196, '0,6', C4, 13, bold=True)
    b += txt(170, 74, 'Fábrica A', AC, 14, 'start', True) + txt(170, 214, 'Fábrica B', C4, 14, 'start', True)
    b += line(250, 68, 360, 36, C6, 2) + line(250, 74, 360, 104, MU, 2) + line(250, 208, 360, 176, C6, 2) + line(250, 214, 360, 244, MU, 2)
    b += txt(300, 44, '0,05', C6, 12, bold=True) + txt(300, 102, '0,95', MU, 12) + txt(300, 184, '0,02', C6, 12, bold=True) + txt(300, 242, '0,98', MU, 12)
    b += txt(368, 40, 'defectuosa', C6, 13, 'start') + txt(368, 108, 'buena', MU, 13, 'start') + txt(368, 180, 'defectuosa', C6, 13, 'start') + txt(368, 248, 'buena', MU, 13, 'start')
    b += txt(240, 276, 'P(D) = 0,4·0,05 + 0,6·0,02 = 0,032', FG, 13, 'middle', True)
    f1 = svg(470, 290, b, 'Diagrama de árbol de dos fábricas y piezas defectuosas')
    rows = [('Laplace', 'P(A) = casos favorables / casos posibles', AC), ('Contrario', 'P(Ā) = 1 − P(A)', C2), ('Unión', 'P(A ∪ B) = P(A) + P(B) − P(A ∩ B)', C3),
            ('Condicionada', 'P(A | B) = P(A ∩ B) / P(B)', C4), ('Independientes', 'P(A ∩ B) = P(A)·P(B)', C5), ('Bayes', 'P(Aᵢ | B) = P(Aᵢ)·P(B | Aᵢ) / P(B)', C6)]
    f2 = tabla(rows, x2=128, size=13, label='Reglas de la probabilidad')
    return [('Diagrama de árbol', f1, 'Se multiplica a lo largo de cada rama y se suman las ramas que llevan al suceso.'),
            ('Reglas de la probabilidad', f2, 'La probabilidad total suma ramas; Bayes da la vuelta a la condición.')]


T = dict(
    n=11, id='probabilidad', titulo='Probabilidad', bloque='Probabilidad', saberes=['D3', 'E3'],
    objetivo='Describir experimentos aleatorios y sucesos, calcular probabilidades con la regla de Laplace, tablas de contingencia y diagramas de árbol, y aplicar la probabilidad condicionada, el teorema de la probabilidad total y el de Bayes.',
    flash=[
        r'Laplace: \(P(A)=\frac{\text{favorables}}{\text{posibles}}\) (casos equiprobables).',
        r'\(P(A\cup B)=P(A)+P(B)-P(A\cap B)\); \(P(\bar A)=1-P(A)\).',
        r'\(P(A|B)=\frac{P(A\cap B)}{P(B)}\).',
        r'Independientes: \(P(A\cap B)=P(A)P(B)\).',
        'Probabilidad total: suma de las ramas. Bayes: rama buscada / total.',
    ],
    cero=[
        'Un experimento es aleatorio si no se puede predecir su resultado: lanzar un dado, sacar una carta.',
        'La probabilidad es un número entre 0 (imposible) y 1 (seguro).',
        'Un diagrama de árbol organiza experimentos en varias etapas.',
    ],
    fondo=[
        ('Sucesos y Laplace', r'''<p>El <b>espacio muestral</b> \(E\) es el conjunto de resultados posibles; un <b>suceso</b> es un subconjunto. Operaciones: unión \(A\cup B\) (ocurre A o B), intersección \(A\cap B\) (ocurren los dos), contrario \(\bar A\). Si todos los resultados son igual de probables, <b>regla de Laplace</b>. En una urna con 3 bolas rojas y 5 azules, \(P(\text{roja})=\frac38\).</p>'''),
        ('Tablas de contingencia', r'''<p>Cuando se clasifica una población según dos características, una tabla de doble entrada da todas las probabilidades. Si de 200 alumnos de un instituto de Cartagena, 120 practican deporte y de ellos 70 son chicas, y hay 100 chicas en total, \(P(\text{deporte}|\text{chica})=\frac{70}{100}=0{,}7\) y \(P(\text{chica}|\text{deporte})=\frac{70}{120}\approx0{,}58\): no es lo mismo.</p>'''),
        ('Probabilidad condicionada e independencia', r'''<p>\(P(A|B)\) es la probabilidad de \(A\) sabiendo que ha ocurrido \(B\). Despejando: \(P(A\cap B)=P(B)\,P(A|B)\), que es lo que se hace al multiplicar a lo largo de una rama del árbol. Dos sucesos son <b>independientes</b> si saber uno no cambia la probabilidad del otro: \(P(A|B)=P(A)\). Sacar dos cartas <b>con</b> devolución da sucesos independientes; <b>sin</b> devolución, dependientes.</p>'''),
        ('Probabilidad total y Bayes', r'''<p>Si los sucesos \(A_1,\dots,A_n\) son una partición (cubren todo y no se solapan), \(P(B)=\sum P(A_i)P(B|A_i)\). El <b>teorema de Bayes</b> calcula la probabilidad de la causa sabiendo el efecto: \(P(A_i|B)=\frac{P(A_i)P(B|A_i)}{P(B)}\). Un hospital lo usa al interpretar una prueba médica: un positivo no significa estar enfermo con seguridad si la enfermedad es rara. Las matemáticas de la probabilidad nacieron en el siglo XVII con la correspondencia entre Pascal y Fermat sobre juegos de azar.</p>
<div class="box trap"><b>Cuidado</b> \(P(A|B)\neq P(B|A)\). Mira siempre cuál es la condición.</div>'''),
    ],
    reel='c1-t11-probabilidad', sim=('bayes', 'Árbol de Bayes con deslizadores', 'Mueve las probabilidades de las ramas: el árbol recalcula la probabilidad total y la de Bayes.'),
    ejemplos=[
        dict(t='Árbol', enun='Una empresa compra el 40 % de sus piezas a la fábrica A (5 % defectuosas) y el 60 % a la B (2 % defectuosas). ¿Probabilidad de que una pieza sea defectuosa?',
             sol=r'''<p>\(P(D)=0{,}4\cdot0{,}05+0{,}6\cdot0{,}02=0{,}02+0{,}012\).</p><p class="sol-ok">\(P(D)=0{,}032\) (3,2 %).</p>'''),
        dict(t='Bayes', enun='Con los datos anteriores, una pieza resulta defectuosa. ¿Probabilidad de que venga de A?',
             sol=r'''<p>\(P(A|D)=\frac{0{,}4\cdot0{,}05}{0{,}032}=\frac{0{,}02}{0{,}032}\).</p><p class="sol-ok">0,625: aunque A aporta menos piezas, es la causa más probable del defecto.</p>'''),
        dict(t='Unión', enun=r'En una clase, \(P(\text{inglés})=0{,}6\), \(P(\text{francés})=0{,}3\) y \(P(\text{ambos})=0{,}1\). ¿Probabilidad de que un alumno estudie alguno?',
             sol=r'''<p>\(P(I\cup F)=0{,}6+0{,}3-0{,}1\).</p><p class="sol-ok">0,8.</p>'''),
    ],
    test=[
        dict(q='Probabilidad de sacar suma 7 con dos dados:', o=[(r'\(\frac16\)', True, '6 casos de 36.'), (r'\(\frac1{12}\)', False, 'Cuenta bien: (1,6), (2,5)…'), (r'\(\frac7{36}\)', False, 'No.'), (r'\(\frac1{36}\)', False, 'Es un solo caso.')]),
        dict(q=r'Si \(P(A)=0{,}3\), \(P(B)=0{,}5\) e independientes, \(P(A\cap B)=\)', o=[('0,15', True, 'Producto.'), ('0,8', False, 'Eso es la suma.'), ('0,2', False, 'No.'), ('0,65', False, 'Es la unión.')]),
        dict(q='En el árbol, la probabilidad de una rama completa se obtiene…', o=[('multiplicando las probabilidades de la rama', True, 'Regla del producto.'), ('sumando', False, 'Se suman ramas distintas.'), ('restando', False, 'No.'), ('dividiendo', False, 'No.')]),
        dict(q=r'\(P(A|B)\) y \(P(B|A)\)…', o=[('en general son distintas', True, 'Cambia la condición.'), ('siempre son iguales', False, 'No.'), ('suman 1', False, 'No.'), ('son 0', False, 'No.')]),
    ],
    trucos=['Dibuja el árbol o la tabla antes de calcular.', 'Comprueba que las ramas que salen de un nudo suman 1.', 'En Bayes: numerador = una rama; denominador = probabilidad total.'],
    errores=['Confundir P(A|B) con P(B|A).', 'Sumar probabilidades de sucesos que no son incompatibles sin restar la intersección.', 'Olvidar si la extracción es con o sin devolución.'],
    videos=[('swxUrfeVRJA', 'Probabilidad total y teorema de Bayes con diagrama de árbol', 'lasmatematicas.es')],
    mas=r'''<p>La paradoja de Monty Hall es un famoso problema de probabilidad condicionada que confunde incluso a matemáticos. Simúlalo con tres cartas y un compañero, 30 veces cambiando de puerta y 30 sin cambiar, y compara.</p>''',
)
