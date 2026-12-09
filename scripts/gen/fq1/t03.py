from svgs import *
from ._fig import tabla


def figs():
    b = ''
    filas = [('1s', 0), ('2s', 1), ('2p', 2), ('3s', 3), ('3p', 4), ('4s', 5), ('3d', 6), ('4p', 7), ('5s', 8), ('4d', 9), ('5p', 10), ('6s', 11)]
    for i, (s, k) in enumerate(filas):
        x = 30 + (i % 6) * 82
        y = 60 + (i // 6) * 70
        c = {'s': AC, 'p': C2, 'd': C4}[s[1]]
        b += f'<rect x="{x}" y="{y}" width="62" height="38" rx="8" fill="{c}" opacity=".15" stroke="{c}"/>' + txt(x + 31, y + 25, s, c, 15, 'middle', True)
        if i % 6 < 5:
            b += txt(x + 72, y + 25, '→', FG, 14, 'middle')
    b += txt(270, 30, 'Orden de llenado (regla de Madelung, n + l)', FG, 14, 'middle', True)
    b += txt(270, 215, 's: 2 e⁻   p: 6 e⁻   d: 10 e⁻   f: 14 e⁻', FG, 13, 'middle')
    f1 = svg(540, 232, b, 'Orden de llenado de los orbitales')
    P = Plot(440, 270, (0, 20), (0, 26), pad=38)
    P.axes(xt=[2, 4, 6, 8, 10, 12, 14, 16, 18], yt=[5, 10, 15, 20, 25], xl='Z', yl='Eᵢ (eV)')
    E = [13.6, 24.6, 5.4, 9.3, 8.3, 11.3, 14.5, 13.6, 17.4, 21.6, 5.1, 7.6, 6.0, 8.2, 10.5, 10.4, 13.0, 15.8, 4.3]
    pts = list(enumerate(E, 1))
    for (z1, e1), (z2, e2) in zip(pts, pts[1:]):
        P.seg(z1, e1, z2, e2, AC, 2)
    for z, e in pts:
        P.dot(z, e, C2 if z in (2, 10, 18) else (C4 if z in (3, 11, 19) else AC), 3.5)
    P.label(2, 25.4, 'He', C2, 12); P.label(10, 22.4, 'Ne', C2, 12); P.label(18, 16.6, 'Ar', C2, 12)
    P.label(3, 4, 'Li', C4, 12); P.label(11, 3.7, 'Na', C4, 12); P.label(19, 2.9, 'K', C4, 12)
    f2 = P.render('Primera energía de ionización frente a Z')
    return [('Orden de llenado', f1, 'Se llenan antes los orbitales de menor n + l; a igualdad, el de menor n.'),
            ('Energía de ionización', f2, 'Máximos en los gases nobles y mínimos en los alcalinos: la periodicidad se ve a simple vista.')]


T = dict(
    n=3, id='atomo', titulo='Estructura atómica y tabla periódica', bloque='Química', saberes=['A3'],
    objetivo='Describir la evolución de los modelos atómicos, escribir configuraciones electrónicas con los números cuánticos y explicar la variación de las propiedades periódicas.',
    flash=[
        'Z = protones; A = protones + neutrones; isótopos: igual Z, distinto A.',
        'Números cuánticos: n (capa), l (0..n−1), mₗ (−l..l), mₛ (±½).',
        'Pauli: dos electrones de un átomo no tienen los cuatro números iguales. Hund: máximo desapareamiento.',
        'El radio crece hacia abajo y hacia la izquierda; la energía de ionización y la electronegatividad, al revés.',
        'Los elementos de un mismo grupo tienen la misma configuración de la capa de valencia.',
    ],
    cero=[
        'El átomo tiene un núcleo diminuto con protones y neutrones, y electrones alrededor.',
        'Los electrones se colocan por niveles de energía, como las plantas de un edificio.',
        'La tabla periódica ordena los elementos por su número atómico y agrupa los que se parecen.',
    ],
    fondo=[
        ('De Thomson a la mecánica cuántica', r'''<p>Thomson descubrió el electrón y propuso un átomo de carga positiva con electrones incrustados. El experimento de Rutherford (partículas alfa sobre una lámina de oro) demostró que casi toda la masa está en un <b>núcleo</b> muy pequeño. Bohr explicó los espectros del hidrógeno con órbitas de energía fija: el electrón emite o absorbe un fotón \(E=h\nu\) al saltar entre ellas. El modelo actual, mecanocuántico, habla de <b>orbitales</b>: regiones donde es muy probable encontrar el electrón.</p>'''),
        ('Números cuánticos y configuración', r'''<p>Cada orbital queda definido por \(n\), \(l\) y \(m_l\); el electrón añade el espín \(m_s\). Los subniveles s, p, d, f (\(l=0,1,2,3\)) admiten 2, 6, 10 y 14 electrones. Se llenan por orden de energía (regla de Madelung): 1s 2s 2p 3s 3p 4s 3d 4p… El hierro (Z = 26): \(1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2\,3d^6\). Por la regla de Hund, los 3d⁶ tienen 4 electrones desapareados.</p>'''),
        ('Tabla periódica', r'''<p>Los 118 elementos se ordenan por Z en 7 periodos y 18 grupos. El periodo coincide con el mayor \(n\) ocupado; el grupo, con la configuración de valencia: alcalinos \(ns^1\), halógenos \(ns^2np^5\), gases nobles \(ns^2np^6\). Hay bloques s, p, d (metales de transición) y f (lantánidos y actínidos).</p>'''),
        ('Propiedades periódicas', r'''<p>La <b>carga nuclear efectiva</b> aumenta a lo largo de un periodo, y los electrones están más atraídos: el radio disminuye y la <b>energía de ionización</b> y la <b>electronegatividad</b> aumentan. Al bajar en un grupo se añaden capas y ocurre lo contrario. El flúor es el elemento más electronegativo; el cesio, uno de los menos. Los metales tienden a perder electrones y los no metales a ganarlos.</p>
<div class="box trap"><b>Cuidado</b> Al ionizar un metal de transición se pierden primero los electrones 4s, no los 3d: Fe²⁺ es [Ar] 3d⁶.</div>'''),
    ],
    reel='f1-t3-atomo', sim=('configuracion', 'Configuración electrónica', 'Mueve Z y verás la configuración, el diagrama de orbitales con flechas, el periodo, el grupo y el bloque del elemento.'),
    ejemplos=[
        dict(t='Configuración', enun='Escribe la configuración del azufre (Z = 16) e indica periodo, grupo y electrones desapareados.',
             sol=r'''<p>\(1s^2\,2s^2\,2p^6\,3s^2\,3p^4\). Valencia \(3s^2 3p^4\): periodo 3, grupo 16. En los tres orbitales 3p: ↑↓ ↑ ↑.</p><p class="sol-ok">Periodo 3, grupo 16, 2 electrones desapareados.</p>'''),
        dict(t='Números cuánticos', enun='¿Es posible el conjunto (2, 2, 0, +½)? ¿Y (3, 1, −1, −½)?',
             sol=r'''<p>Con \(n=2\), \(l\) solo puede ser 0 o 1.</p><p class="sol-ok">El primero no es posible; el segundo sí (un electrón 3p).</p>'''),
        dict(t='Ordenar propiedades', enun='Ordena Na, Mg, Cl y K por radio atómico creciente.',
             sol=r'''<p>Na, Mg y Cl están en el periodo 3: el radio disminuye hacia la derecha. K está debajo del Na.</p><p class="sol-ok">Cl &lt; Mg &lt; Na &lt; K.</p>'''),
    ],
    test=[
        dict(q='¿Cuántos electrones caben en un subnivel d?', o=[('10', True, '5 orbitales × 2.'), ('6', False, 'Es p.'), ('14', False, 'Es f.'), ('2', False, 'Es s.')]),
        dict(q='El experimento de Rutherford demostró…', o=[('la existencia de un núcleo pequeño y denso', True, 'Casi todas las alfa atravesaban.'), ('la existencia del electrón', False, 'Fue Thomson.'), ('las órbitas de Bohr', False, 'No.'), ('el espín', False, 'No.')]),
        dict(q='¿Qué elemento tiene mayor energía de ionización?', o=[('F', True, 'Arriba a la derecha.'), ('Na', False, 'Alcalino.'), ('Cs', False, 'Muy baja.'), ('Mg', False, 'Menor que F.')]),
        dict(q='Los isótopos de un elemento tienen distinto…', o=[('número de neutrones', True, 'Igual Z, distinto A.'), ('número de protones', False, 'Serían otro elemento.'), ('número de electrones en el átomo neutro', False, 'No.'), ('símbolo', False, 'No.')]),
    ],
    trucos=['Diagrama de Moeller: diagonales para el orden de llenado.', 'Periodo = mayor n; grupo = electrones de valencia (+10 en el bloque p).', 'Propiedades: piensa en la carga nuclear efectiva y en el número de capas.'],
    errores=['Escribir 3d antes que 4s al llenar.', 'Confundir el número atómico con el másico.', 'Decir que el radio crece hacia la derecha.'],
    videos=[('F9zob3ZDAFg', 'Configuración electrónica desde cero: diagrama de Moeller', 'Moléculas y Manzanas')],
    mas=r'''<p>Las excepciones del cromo (\(4s^1 3d^5\)) y del cobre (\(4s^1 3d^{10}\)) se deben a la estabilidad de los subniveles semillenos y llenos. Busca qué otras excepciones aparecen en la tabla.</p>''',
)
