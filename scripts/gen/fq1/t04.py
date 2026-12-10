from svgs import *
from ._fig import tabla


def figs():
    b = ''
    shapes = [('Lineal', 'CO₂, BeCl₂', 180, 2), ('Trigonal plana', 'BF₃', 120, 3), ('Tetraédrica', 'CH₄', 109.5, 4)]
    for i, (n, ej, ang, k) in enumerate(shapes):
        cx = 90 + i * 180; cy = 110
        import math
        b += f'<circle cx="{cx}" cy="{cy}" r="14" fill="{AC}"/>'
        for j in range(k):
            a = math.radians(-90 + j * 360 / k) if k != 2 else math.radians(j * 180)
            if k == 4:
                a = math.radians([-90, 30, 150, 90][j])
            x, y = cx + 52 * math.cos(a), cy + 52 * math.sin(a)
            dash = ' stroke-dasharray="4 3"' if (k == 4 and j == 3) else ''
            b += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{FG}" stroke-width="3"{dash}/><circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="{C2}"/>'
        b += txt(cx, 200, n, FG, 13.5, 'middle', True) + txt(cx, 218, f'{ej} · {ang}°', FG, 12.5, 'middle')
    f1 = svg(540, 230, b, 'Geometrías moleculares según la TRPECV')
    rows = [('Iónico', 'metal + no metal; red cristalina; NaCl', AC), ('Covalente', 'no metales; comparten electrones; H₂O, CH₄', C2), ('Metálico', 'nube de electrones; Fe, Cu', C3),
            ('Van der Waals', 'dipolo-dipolo, dispersión (London)', C4), ('Puente de hidrógeno', 'H unido a F, O o N; agua, ADN', C6)]
    f2 = tabla(rows, x2=170, size=13, label='Tipos de enlace y fuerzas intermoleculares')
    return [('Geometría molecular', f1, 'Los pares de electrones se alejan entre sí lo máximo posible.'),
            ('Enlaces y fuerzas', f2, 'Las fuerzas intermoleculares son mucho más débiles que los enlaces.')]


T = dict(
    n=4, id='enlace', titulo='Enlace químico y formulación', bloque='Química', saberes=['A4'],
    objetivo='Explicar los enlaces iónico, covalente y metálico, deducir estructuras de Lewis y geometrías, relacionar las fuerzas intermoleculares con las propiedades y formular compuestos inorgánicos según la IUPAC.',
    flash=[
        'Regla del octeto: los átomos tienden a 8 electrones de valencia (H a 2).',
        'Iónico: transferencia de electrones; covalente: compartición; metálico: mar de electrones.',
        'Diferencia de electronegatividad grande → iónico; pequeña → covalente polar; nula → apolar.',
        'TRPECV: 2 pares → lineal; 3 → trigonal; 4 → tetraédrica (si hay pares libres: angular, piramidal).',
        'Puente de hidrógeno: el agua hierve a 100 °C y no a −80 °C como cabría esperar.',
    ],
    cero=[
        'Los átomos se unen para ser más estables.',
        'La sal (NaCl) se forma porque el sodio cede un electrón al cloro.',
        'En el agua, el oxígeno y los hidrógenos comparten electrones.',
    ],
    fondo=[
        ('Enlace iónico', r'''<p>Se da entre un metal (baja energía de ionización) y un no metal (alta afinidad electrónica). El Na cede un electrón al Cl y se forman Na⁺ y Cl⁻, que se atraen y se ordenan en una <b>red cristalina</b>. Los compuestos iónicos tienen altos puntos de fusión, son duros pero frágiles, se disuelven en agua y conducen la electricidad fundidos o disueltos, pero no en estado sólido.</p>'''),
        ('Enlace covalente y Lewis', r'''<p>Dos no metales comparten pares de electrones. En la <b>estructura de Lewis</b> se cuentan los electrones de valencia y se colocan para que cada átomo cumpla el octeto: H₂O tiene dos pares enlazantes y dos libres en el O; CO₂ tiene dos dobles enlaces. La <b>TRPECV</b> predice la geometría: los pares de electrones del átomo central se repelen. Por eso el agua es <b>angular</b> (104,5°) y el amoníaco, <b>piramidal</b>. Una molécula es <b>polar</b> si sus enlaces son polares y no se anulan por simetría: H₂O es polar; CO₂, no.</p>'''),
        ('Fuerzas intermoleculares y metales', r'''<p>Entre moléculas actúan fuerzas débiles: de <b>dispersión</b> (todas), <b>dipolo-dipolo</b> (polares) y <b>puentes de hidrógeno</b> (H unido a F, O o N). Explican los puntos de ebullición: el agua es líquida a temperatura ambiente gracias a los puentes de hidrógeno. En los <b>metales</b>, los cationes forman una red bañada por electrones libres: son buenos conductores, dúctiles y maleables.</p>'''),
        ('Formulación inorgánica', r'''<p>Según las recomendaciones IUPAC de 2005: óxidos (Fe₂O₃, trióxido de dihierro u óxido de hierro(III)), hidruros (NH₃, azano o amoníaco), sales binarias (NaCl, cloruro de sodio), hidróxidos (Ca(OH)₂, hidróxido de calcio), oxoácidos (H₂SO₄, ácido sulfúrico) y oxosales (CaCO₃, carbonato de calcio). La sierra minera de Cartagena-La Unión fue famosa por la galena (PbS, sulfuro de plomo(II)) y la blenda (ZnS).</p>
<div class="box trap"><b>Cuidado</b> Una molécula con enlaces polares puede ser apolar si es simétrica, como CO₂ o CCl₄.</div>'''),
    ],
    reel='f1-t4-enlace', sim=('enlace', 'Tipo de enlace', 'Elige dos elementos: la diferencia de electronegatividad decide si el enlace es iónico, covalente polar o apolar, y verás hacia dónde se desplazan los electrones.'),
    ejemplos=[
        dict(t='Lewis y geometría', enun='Dibuja la estructura de Lewis del NH₃ y predice su geometría y polaridad.',
             sol=r'''<p>N tiene 5 e⁻ de valencia: 3 enlaces con H y un par libre. Cuatro pares alrededor del N → distribución tetraédrica, pero un vértice es un par libre.</p><p class="sol-ok">Pirámide trigonal (≈107°), molécula polar.</p>'''),
        dict(t='Puntos de ebullición', enun='¿Por qué el H₂O hierve a 100 °C y el H₂S a −60 °C, si el H₂S es más pesado?',
             sol=r'''<p>El O es muy electronegativo y pequeño: forma puentes de hidrógeno. El S no.</p><p class="sol-ok">Los puentes de hidrógeno entre moléculas de agua exigen más energía para separarlas.</p>'''),
        dict(t='Formular', enun='Formula: óxido de aluminio, ácido nítrico, sulfato de cobre(II), hidróxido de sodio.',
             sol=r'''<p class="sol-ok">Al₂O₃; HNO₃; CuSO₄; NaOH.</p>'''),
    ],
    test=[
        dict(q='KCl tiene enlace…', o=[('iónico', True, 'Metal + no metal.'), ('covalente apolar', False, 'No.'), ('metálico', False, 'No.'), ('puente de hidrógeno', False, 'Es una fuerza intermolecular.')]),
        dict(q='Geometría del CH₄:', o=[('tetraédrica', True, '4 pares enlazantes.'), ('plana cuadrada', False, 'No.'), ('lineal', False, 'No.'), ('angular', False, 'No.')]),
        dict(q='¿Cuál es apolar?', o=[('CO₂', True, 'Lineal y simétrica.'), ('H₂O', False, 'Angular, polar.'), ('NH₃', False, 'Polar.'), ('HCl', False, 'Polar.')]),
        dict(q='Los compuestos iónicos sólidos…', o=[('no conducen la electricidad', True, 'Los iones no se mueven.'), ('conducen siempre', False, 'Solo fundidos o disueltos.'), ('son blandos', False, 'Son duros.'), ('tienen bajo punto de fusión', False, 'Alto.')]),
    ],
    trucos=['Cuenta los pares totales del átomo central para la forma básica y luego quita los libres.', 'Las fuerzas intermoleculares explican estados y puntos de ebullición; el enlace, la reactividad.', 'Para formular, cruza las valencias y simplifica.'],
    errores=['Decir que un enlace polar implica molécula polar.', 'Pensar que el NaCl está formado por moléculas.', 'Confundir el puente de hidrógeno con un enlace covalente.'],
    videos=[('dNz4n8P9gvg', 'Enlace químico: repaso', 'AntonioProfe')],
    mas=r'''<p>El simulador «Forma de la molécula» de PhET permite construir moléculas y ver cómo cambian los ángulos al añadir pares libres.</p>''',
)
