from svgs import *
import math


def figs():
    b = ''
    levels = [(1, 230), (2, 140), (3, 100), (4, 82), (5, 72)]
    for n, y in levels:
        b += line(40, y, 300, y, FG if n < 5 else MU, 2) + txt(310 + (30 if n == 5 else 0), y + (0 if n == 5 else 5), f'n = {n}', FG, 12, anchor='start')
    b += txt(300, 44, 'n = ∞ (ionizado)', MU, 13, anchor='start') + line(40, 50, 300, 50, MU, 1.5, '4 3')
    b += arrow_defs() + line(115, 100, 115, 138, C4, 3.5, arrow=True) + txt(104, 124, '658 nm', C4, 12, anchor='end', bold=True)
    b += line(170, 82, 170, 138, C3, 3, arrow=True) + line(230, 140, 230, 228, C5, 3, arrow=True) + txt(240, 190, 'UV', C5, 12, anchor='start', bold=True)
    b += txt(170, 20, 'Niveles de energía del hidrógeno: Eₙ = −13,6/n² eV', FG, 13, bold=True)
    f1 = svg(410, 250, b, 'Niveles de energía del átomo de hidrógeno y saltos que emiten luz')
    order = ['1s', '2s', '2p', '3s', '3p', '4s', '3d', '4p', '5s', '4d', '5p', '6s']
    b = arrow_defs()
    for k, o in enumerate(order):
        x, y = 30 + (k % 6) * 62, 50 + (k // 6) * 80
        col = {'s': AC, 'p': C6, 'd': C4}[o[1]]
        b += f'<rect x="{x}" y="{y}" width="50" height="34" rx="6" fill="{col}" opacity=".2" stroke="{col}"/>' + txt(x + 25, y + 23, o, FG, 15, bold=True)
        if k % 6 < 5:
            b += line(x + 52, y + 17, x + 60, y + 17, MU, 1.5, arrow=True)
    b += txt(205, 25, 'Orden de llenado (regla n + l)', FG, 14, bold=True) + txt(205, 200, 's: 2 e⁻ · p: 6 e⁻ · d: 10 e⁻', MU, 13)
    f2 = svg(410, 215, b, 'Orden de llenado de los orbitales atómicos')
    return [('Espectro del hidrógeno', f1, 'Cada salto de un nivel alto a uno bajo emite un fotón de energía igual a la diferencia: por eso el espectro tiene líneas.'),
            ('Orden de llenado', f2, 'Los electrones ocupan primero los orbitales de menor \\(n+l\\); a igual suma, el de menor \\(n\\). Por eso el 4s va antes que el 3d.')]


T = dict(
    n=1, id='estructura-atomica', titulo='Estructura atómica y configuración electrónica', bloque='Estructura de la materia', saberes=['A1', 'A2'],
    objetivo='Explicar los espectros atómicos con el modelo de Bohr, usar los números cuánticos para describir orbitales y escribir configuraciones electrónicas de átomos e iones.',
    flash=[
        'Bohr: \\(E_n=-\\frac{13{,}6}{n^2}\\) eV en el H; un salto emite \\(\\Delta E=hf=\\frac{hc}{\\lambda}\\).',
        'Números cuánticos: \\(n\\ge1\\); \\(l=0\\ldots n-1\\); \\(m_l=-l\\ldots+l\\); \\(m_s=\\pm\\frac12\\).',
        'Orbitales: \\(l=0\\) s, 1 p, 2 d, 3 f; caben 2, 6, 10, 14 electrones.',
        'Aufbau (n + l), Pauli (dos electrones nunca con los 4 números iguales) y Hund (máximo desapareamiento).',
        'Iones: los electrones se quitan primero del nivel más externo (Fe³⁺: [Ar] 3d⁵).',
    ],
    cero=[
        'Si calientas sal en una llama, se pone amarilla; el cobre la pone verde. Cada elemento emite luz de unos colores concretos, como una huella dactilar: su espectro.',
        'Bohr lo explicó diciendo que los electrones solo pueden estar en ciertos niveles de energía. Al bajar de un nivel a otro sueltan un fotón con la energía justa. El modelo actual sustituye las órbitas por orbitales: zonas donde es probable encontrar al electrón.',
        'La configuración electrónica es la «dirección» de cada electrón del átomo. Con ella se entiende casi toda la química: con quién reacciona un átomo, qué iones forma y dónde está en la tabla periódica.',
    ],
    fondo=[
        ('Espectros y modelo de Bohr', r'''<div class="eqd">\[E_n=-\frac{13{,}6\ \mathrm{eV}}{n^2}\qquad\Delta E=E_{n_2}-E_{n_1}=h f=\frac{hc}{\lambda}\]</div><p>El modelo explica el espectro del hidrógeno pero falla con átomos de varios electrones y no justifica por qué las órbitas están cuantizadas.</p>'''),
        ('Modelo mecanocuántico y números cuánticos', r'''<table class="tabla"><tr><th>Número</th><th>Valores</th><th>Indica</th></tr><tr><td>\(n\)</td><td>1, 2, 3…</td><td>nivel (tamaño y energía)</td></tr><tr><td>\(l\)</td><td>0 … \(n-1\)</td><td>forma del orbital (s, p, d, f)</td></tr><tr><td>\(m_l\)</td><td>\(-l\) … \(+l\)</td><td>orientación</td></tr><tr><td>\(m_s\)</td><td>\(\pm\frac12\)</td><td>espín</td></tr></table>
<div class="box trap"><b>Cuidado</b> \((2,2,0,+\frac12)\) es imposible: \(l\) tiene que ser menor que \(n\).</div>'''),
        ('Configuraciones electrónicas', r'''<p>Orden: 1s 2s 2p 3s 3p 4s 3d 4p 5s 4d 5p 6s 4f 5d 6p…</p>
<p>Hund: en orbitales de igual energía, los electrones se reparten con espines paralelos antes de emparejarse (el N tiene 3 electrones desapareados en 2p).</p>
<div class="box key"><b>Idea clave</b> Excepciones habituales: Cr \([\mathrm{Ar}]\,3d^54s^1\) y Cu \([\mathrm{Ar}]\,3d^{10}4s^1\): capas d semillenas o llenas son más estables.</div>'''),
    ],
    reel='q-t1-atomo', sim=('aufbau', 'Rellena los orbitales', 'Elige un elemento (Z de 1 a 36) o un ion: verás su configuración electrónica, sus orbitales con flechas y los electrones desapareados.'),
    ejemplos=[
        dict(t='Una línea del hidrógeno', enun=r'Calcula la longitud de onda emitida cuando el electrón del hidrógeno pasa de \(n=3\) a \(n=2\).',
             sol=r'''<p>\(\Delta E=13{,}6\left(\frac14-\frac19\right)\approx1{,}89\) eV \(=3{,}02\cdot10^{-19}\) J. \(\lambda=\frac{hc}{\Delta E}=\frac{6{,}63\cdot10^{-34}\cdot3\cdot10^8}{3{,}02\cdot10^{-19}}\).</p><p class="sol-ok">\(\lambda\approx658\) nm: luz roja (línea Hα del hidrógeno).</p>'''),
        dict(t='Hierro y sus iones', enun=r'Escribe la configuración del Fe (Z = 26) y del ion Fe³⁺. ¿Cuántos electrones desapareados tiene cada uno?',
             sol=r'''<p>Fe: \(1s^22s^22p^63s^23p^64s^23d^6\) = \([\mathrm{Ar}]\,4s^23d^6\): 4 desapareados (Hund en los 3d).</p><p>Fe³⁺: se quitan los dos 4s y un 3d: \([\mathrm{Ar}]\,3d^5\): 5 desapareados.</p><p class="sol-ok">Fe: 4; Fe³⁺: 5.</p>'''),
        dict(t='Números cuánticos', enun=r'¿Son posibles \((2,1,2,+\frac12)\) y \((3,2,-1,-\frac12)\)? Da un conjunto para el último electrón del oxígeno (Z = 8).',
             sol=r'''<p>El primero no: con \(l=1\), \(m_l\) solo puede ser −1, 0 o +1. El segundo sí: es un orbital 3d.</p><p>O: \(1s^22s^22p^4\). El cuarto electrón 2p se empareja: por ejemplo \((2,1,-1,-\frac12)\).</p><p class="sol-ok">Imposible · posible · \((2,1,-1,-\frac12)\).</p>'''),
    ],
    test=[
        dict(q='¿Cuántos orbitales hay en el subnivel 3d?', o=[
            ('5', True, '\\(m_l=-2\\ldots+2\\).'),
            ('3', False, 'Eso es un subnivel p.'),
            ('10', False, 'Son los electrones que caben.'),
            ('9', False, 'Son los orbitales de todo el nivel 3.')]),
        dict(q='¿Por qué el 4s se llena antes que el 3d?', o=[
            ('Porque tiene menor n + l', True, '4 + 0 = 4 frente a 3 + 2 = 5.'),
            ('Porque tiene menor n', False, 'Tiene mayor n.'),
            ('Porque es esférico', False, 'No es la razón.'),
            ('Es una excepción', False, 'Es la regla general.')]),
        dict(q='La regla de Hund dice que…', o=[
            ('Los electrones ocupan orbitales iguales por separado antes de emparejarse', True, 'Máxima multiplicidad.'),
            ('Dos electrones no pueden tener los cuatro números iguales', False, 'Eso es Pauli.'),
            ('Se llenan los orbitales por energía creciente', False, 'Eso es Aufbau.'),
            ('Los electrones giran en órbitas', False, 'Es el modelo de Bohr.')]),
        dict(q='Al pasar de n = 4 a n = 2 en el H, el átomo…', o=[
            ('Emite un fotón', True, 'Baja de energía.'),
            ('Absorbe un fotón', False, 'Eso es al subir.'),
            ('Se ioniza', False, 'Ionizar es ir a n = ∞.'),
            ('No cambia de energía', False, 'Cambia.')]),
    ],
    trucos=['Para la configuración, usa el gas noble anterior entre corchetes.', 'Cuenta electrones al final: la suma de exponentes debe dar Z (menos o más la carga).', 'En iones de metales de transición quita primero los 4s.'],
    errores=['Escribir 3d antes que 4s al quitar electrones a un ion.', 'Olvidar las excepciones del Cr y el Cu.', 'Confundir número de orbitales con número de electrones.'],
    videos=[('eEmK5agOJ00', 'Configuración electrónica y números cuánticos (ejercicios paso a paso)', 'EMMANUEL ASESORÍAS'),
            ('RJGNaPDzAmM', 'Estructura atómica de la materia: fórmulas y resumen', 'profesor10demates')],
    mas=r'''<p>La espectroscopía permite saber de qué están hechas las estrellas sin ir allí: el helio se descubrió en el Sol, por su espectro, antes que en la Tierra. Los fuegos artificiales de las fiestas usan sales de estroncio (rojo), sodio (amarillo) y cobre (verde azulado).</p>''',
)
