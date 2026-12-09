from svgs import *
from ._fig import circ, pt, recta, arco, tabla, math


def figs():
    O, r, P = (250, 130), 60, (60, 130)
    M = ((O[0] + P[0]) / 2, O[1])
    d = O[0] - P[0]
    ang = math.acos(r / d)
    T1 = (O[0] - r * math.cos(ang), O[1] - r * math.sin(ang))
    T2 = (O[0] - r * math.cos(ang), O[1] + r * math.sin(ang))
    b = circ(*O, r, FG, 2) + circ(*M, d / 2, MU, 1, '4 3') + line(*P, *O, MU, 1)
    b += recta(P, T1, 40, AC, 2.2) + recta(P, T2, 40, AC, 2.2) + line(*O, *T1, C4, 1.2) + line(*O, *T2, C4, 1.2)
    b += pt(*O, 'O', FG, 6, 16) + pt(*P, 'P', FG, -14, -6) + pt(*M, 'M', MU, -4, 16) + pt(*T1, 'T₁', C4, -8, -10) + pt(*T2, 'T₂', C4, -8, 20)
    f1 = svg(340, 260, b, 'Rectas tangentes a una circunferencia desde un punto exterior')
    V0 = (60, 220)
    R = 60
    C = (V0[0] + R, V0[1] - R)
    b = line(V0[0], V0[1] - R, V0[0], 30, FG, 2.4) + line(V0[0] + R, V0[1], 330, V0[1], FG, 2.4)
    b += line(*V0, V0[0], V0[1] - R, MU, 1, '4 3') + line(*V0, V0[0] + R, V0[1], MU, 1, '4 3')
    b += arco(*C, R, 180, 270, AC, 2.6) + pt(*C, 'O', C4, 6, -6) + line(*C, V0[0], C[1], C4, 1, '3 3') + line(*C, C[0], V0[1], C4, 1, '3 3')
    b += pt(V0[0], C[1], 'T₁', C4, -24, 4) + pt(C[0], V0[1], 'T₂', C4, -6, 18)
    b += txt(220, 120, 'enlace de dos rectas', FG, 12, 'middle', True) + txt(220, 138, 'perpendiculares con radio R', FG, 12, 'middle')
    f2 = svg(340, 250, b, 'Enlace de dos rectas perpendiculares mediante un arco')
    return [('Tangentes desde un punto', f1, 'El radio OT es perpendicular a la tangente en T: arco capaz de 90° sobre OP.'),
            ('Enlace', f2, 'El centro está a distancia R de las dos rectas; los puntos de tangencia, en sus perpendiculares.')]


T = dict(
    n=5, id='tangencias', titulo='Tangencias y enlaces', bloque='Fundamentos geométricos', saberes=['A4'],
    objetivo='Resolver tangencias básicas entre rectas y circunferencias y trazar enlaces que unan líneas de forma suave, aplicando sus propiedades fundamentales.',
    flash=[
        'La tangente es perpendicular al radio en el punto de tangencia.',
        'Dos circunferencias tangentes: el punto de tangencia está en la recta de centros.',
        'Tangentes desde un punto exterior: arco capaz de 90° (circunferencia de diámetro OP).',
        'Enlace: arco tangente a dos elementos; hay que hallar centro y puntos de tangencia.',
        'Siempre marca los puntos de tangencia antes de repasar.',
    ],
    cero=[
        'Una tangente toca a la circunferencia en un solo punto.',
        'Los enlaces hacen que las líneas pasen de recta a curva sin «picos».',
        'Las piezas mecánicas y las carreteras están llenas de enlaces.',
    ],
    fondo=[
        ('Propiedades', r'''<p>1) La tangente a una circunferencia es <b>perpendicular al radio</b> en el punto de tangencia. 2) Si dos circunferencias son tangentes, el punto de tangencia está en la <b>recta que une sus centros</b>; la distancia entre centros es la suma (exteriores) o la diferencia (interiores) de radios. 3) El centro de una circunferencia tangente a dos rectas está en su <b>bisectriz</b>.</p>'''),
        ('Tangentes a una circunferencia', r'''<p><b>Por un punto de ella</b>: perpendicular al radio. <b>Desde un punto exterior P</b>: se traza la circunferencia de diámetro OP; corta a la dada en T₁ y T₂ (el ángulo OTP es recto). <b>Tangentes comunes a dos circunferencias</b> (exteriores e interiores): se reduce el problema restando o sumando radios.</p>'''),
        ('Enlaces', r'''<p>Para enlazar dos rectas con un arco de radio R, se trazan paralelas a ambas a distancia R; su corte es el centro O. Los puntos de tangencia son los pies de las perpendiculares desde O. Para enlazar una recta y una circunferencia, o dos circunferencias, se usan paralelas y circunferencias concéntricas de radio aumentado o disminuido en R.</p>'''),
        ('Aplicaciones', r'''<p>Perfiles de piezas (llaves, levas, ganchos), trazados de carreteras y vías, arcos arquitectónicos y tipografía. En CAD se usa la orden de empalme (<i>fillet</i>).</p>
<div class="box trap"><b>Cuidado</b> Sin marcar los puntos de tangencia, el repasado deja escalones o cruces visibles.</div>'''),
    ],
    reel='dt1-t5-tangencias', sim=('tangente', 'Tangentes desde un punto', 'Mueve el punto P y cambia el radio: el simulador traza la circunferencia auxiliar, los puntos de tangencia y mide el ángulo recto.'),
    ejemplos=[
        dict(t='Distancia de centros', enun='Dos circunferencias de radios 3 y 5 cm son tangentes exteriores. ¿A qué distancia están sus centros? ¿Y si son interiores?',
             sol=r'''<p class="sol-ok">Exteriores: 8 cm. Interiores: 2 cm.</p>'''),
        dict(t='Longitud de la tangente', enun='Desde P, a 10 cm del centro, se traza una tangente a una circunferencia de radio 6 cm. ¿Cuánto mide PT?',
             sol=r'''<p>Triángulo rectángulo OTP: \(PT = \sqrt{10^2 - 6^2} = 8\) cm.</p><p class="sol-ok">8 cm.</p>'''),
        dict(t='Enlace', enun='¿Dónde está el centro de un arco de radio 2 cm que enlaza dos rectas que se cortan?',
             sol=r'''<p class="sol-ok">En la bisectriz del ángulo, en el corte de las paralelas a 2 cm de cada recta.</p>'''),
    ],
    test=[
        dict(q='La tangente en un punto es perpendicular…', o=[('al radio en ese punto', True, 'Propiedad básica.'), ('al diámetro horizontal', False, 'No.'), ('a la cuerda', False, 'No.'), ('a nada', False, 'No.')]),
        dict(q='El punto de tangencia de dos circunferencias está…', o=[('en la recta de centros', True, 'Siempre.'), ('en la mediatriz', False, 'No.'), ('en la bisectriz', False, 'No.'), ('fuera de ellas', False, 'No.')]),
        dict(q='Para tangentes desde un punto exterior se usa…', o=[('la circunferencia de diámetro OP', True, 'Arco capaz de 90°.'), ('la mediatriz de la cuerda', False, 'No.'), ('una homotecia', False, 'No necesaria.'), ('el transportador', False, 'No.')]),
        dict(q='El centro de una circunferencia tangente a dos rectas secantes está en…', o=[('su bisectriz', True, 'Equidista.'), ('su mediatriz', False, 'No.'), ('la recta de centros', False, 'No.'), ('el vértice', False, 'No.')]),
    ],
    trucos=['Radio ⟂ tangente.', 'Centros y punto de tangencia, alineados.', 'Enlaces: paralelas a distancia R.'],
    errores=['No señalar los puntos de tangencia.', 'Sumar radios en tangencias interiores.', 'Repasar antes de comprobar.'],
    videos=[('dzF_OhGfegg','Tangencias: conceptos generales','Curso de Dibujo Técnico')],
    mas=r'''<p>Dibuja a escala el perfil de una llave fija usando enlaces de rectas y arcos.</p>''',
)
