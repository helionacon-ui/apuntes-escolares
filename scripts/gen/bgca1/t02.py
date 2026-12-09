from svgs import *
from ._fig import tabla


def figs():
    niv = [('Productores', 10000, C6), ('Consumidores 1.º', 1000, C3), ('Consumidores 2.º', 100, C2), ('Consumidores 3.º', 10, C5)]
    b = ''
    for i, (t, e, c) in enumerate(niv):
        w = 380 - i * 85
        x = 210 - w / 2
        y = 170 - i * 40
        b += f'<rect x="{x}" y="{y}" width="{w}" height="34" fill="{c}" opacity=".25" stroke="{c}"/>' + txt(210, y + 22, f'{t}: {e} kJ', c, 12, 'middle', True)
    b += txt(210, 20, 'Solo pasa ~10 % de la energía de un nivel al siguiente', FG, 11.5, 'middle')
    f1 = svg(420, 215, b, 'Pirámide de energía')
    rows = [('Carbono', 'fotosíntesis ⇄ respiración, combustión', AC), ('Nitrógeno', 'fijación por bacterias, nitrificación', C3), ('Fósforo', 'sin fase gaseosa: rocas → suelos → agua', C4),
            ('Agua', 'evaporación, condensación, precipitación', C2)]
    f2 = tabla(rows, x2=120, size=13, label='Ciclos biogeoquímicos')
    return [('Energía', f1, 'La energía fluye y se pierde como calor; la materia se recicla.'),
            ('Ciclos', f2, 'Los descomponedores devuelven los nutrientes al medio.')]


T = dict(
    n=2, id='ecosistemas', titulo='Los ecosistemas: energía y materia', bloque='Ecología y sostenibilidad', saberes=['B1'],
    objetivo='Describir los componentes de un ecosistema, las relaciones entre organismos, el flujo de energía por los niveles tróficos y los ciclos de la materia.',
    flash=[
        'Ecosistema = biocenosis (seres vivos) + biotopo (medio físico).',
        'Niveles tróficos: productores, consumidores, descomponedores.',
        'Regla del 10 %: solo una pequeña parte de la energía pasa al nivel siguiente.',
        'La energía fluye (no se recicla); la materia circula en ciclos.',
        'Relaciones: depredación, competencia, parasitismo, mutualismo, comensalismo.',
    ],
    cero=[
        'Las plantas captan la energía del Sol y la convierten en materia orgánica.',
        'Los animales obtienen energía comiendo a otros seres vivos.',
        'Hongos y bacterias descomponen los restos y cierran el ciclo.',
    ],
    fondo=[
        ('Componentes y relaciones', r'''<p>Un ecosistema reúne la <b>biocenosis</b> y el <b>biotopo</b>. Los factores abióticos (luz, temperatura, salinidad) limitan la vida: el Mar Menor es más salado que el Mediterráneo y alberga especies adaptadas como el caballito de mar. Las relaciones <b>intraespecíficas</b> (familias, colonias, competencia) e <b>interespecíficas</b>: depredación, competencia, parasitismo (+/−), mutualismo (+/+, líquenes) y comensalismo (+/0).</p>'''),
        ('Flujo de energía', r'''<p>Los <b>productores</b> (plantas, algas, cianobacterias) hacen fotosíntesis. Los <b>consumidores</b> primarios (herbívoros), secundarios y terciarios se alimentan de otros niveles. Los <b>descomponedores</b> transforman la materia orgánica en inorgánica. En cada paso, la mayor parte de la energía se pierde como calor en la respiración: solo pasa en torno al <b>10 %</b>. Por eso las cadenas tróficas son cortas.</p>'''),
        ('Parámetros tróficos', r'''<p><b>Biomasa</b>: materia orgánica por unidad de superficie. <b>Producción primaria bruta</b>: lo que fabrican los productores; la <b>neta</b> descuenta lo que gastan al respirar. <b>Productividad</b>: producción / biomasa. Las pirámides de energía nunca están invertidas; las de biomasa o número pueden estarlo.</p>'''),
        ('Ciclos biogeoquímicos', r'''<p><b>Carbono</b>: la fotosíntesis lo fija; la respiración, la descomposición y la quema de combustibles lo devuelven como CO₂. <b>Nitrógeno</b>: bacterias fijadoras (Rhizobium en leguminosas) lo hacen aprovechable; las nitrificantes forman nitratos; las desnitrificantes lo devuelven a la atmósfera. <b>Fósforo</b>: ciclo sedimentario, sin fase gaseosa. El exceso de nitratos y fosfatos en el agua produce <b>eutrofización</b>.</p>
<div class="box trap"><b>Cuidado</b> La energía no se recicla: entra como luz y sale como calor. Lo que se recicla es la materia.</div>'''),
    ],
    reel='bg1-t2-ecosistemas', sim=('piramide', 'Pirámide de energía', 'Ajusta la energía que captan los productores y la eficiencia de transferencia: verás cuánta energía llega a cada nivel y por qué las cadenas son cortas.'),
    ejemplos=[
        dict(t='Regla del 10 %', enun='Las praderas de algas de una laguna fijan 50 000 kJ/m² al año. ¿Cuánta energía llega a un pez carnívoro (consumidor secundario)?',
             sol=r'''<p>Consumidor primario: \(50\,000 \cdot 0{,}1 = 5000\) kJ; secundario: \(5000 \cdot 0{,}1 = 500\) kJ.</p><p class="sol-ok">Unos 500 kJ/m² al año.</p>'''),
        dict(t='Relaciones', enun='Clasifica: garrapata y perro; abeja y flor; dos gaviotas por un pez.',
             sol=r'''<p class="sol-ok">Parasitismo; mutualismo; competencia intraespecífica.</p>'''),
        dict(t='Eutrofización', enun='Explica por qué el exceso de nitratos agrícolas puede matar peces en el Mar Menor.',
             sol=r'''<p>Los nutrientes hacen proliferar el fitoplancton («sopa verde»), que tapa la luz; al morir, su descomposición consume el oxígeno del fondo (anoxia).</p><p class="sol-ok">Falta de oxígeno por la descomposición masiva de algas.</p>'''),
    ],
    test=[
        dict(q='La materia en un ecosistema…', o=[('circula en ciclos', True, 'Se recicla.'), ('fluye y se pierde', False, 'Es la energía.'), ('no cambia', False, 'No.'), ('solo la usan los productores', False, 'No.')]),
        dict(q='La relación entre una abeja y una flor es…', o=[('mutualismo', True, '+/+.'), ('parasitismo', False, '+/−.'), ('comensalismo', False, '+/0.'), ('competencia', False, '−/−.')]),
        dict(q='Las bacterias del género Rhizobium…', o=[('fijan nitrógeno atmosférico', True, 'En raíces de leguminosas.'), ('hacen fotosíntesis', False, 'No.'), ('desnitrifican', False, 'Otras.'), ('producen fósforo', False, 'No.')]),
        dict(q='El ciclo del fósforo no tiene…', o=[('fase gaseosa', True, 'Es sedimentario.'), ('fase en las rocas', False, 'Sí tiene.'), ('seres vivos', False, 'Sí.'), ('fase acuática', False, 'Sí.')]),
    ],
    trucos=['Energía: flecha que sale; materia: círculo.', 'Multiplica por 0,1 en cada nivel.', 'Relaciones: escribe los signos (+, −, 0).'],
    errores=['Decir que la energía se recicla.', 'Olvidar a los descomponedores.', 'Confundir producción bruta y neta.'],
    videos=[('S8pgmBBvVBc','Niveles tróficos, ciclo de materia y flujo de energía','Ángel Bardasco')],
    mas=r'''<p>Dibuja una red trófica del Mar Menor con al menos ocho especies (fanerógamas, fitoplancton, caballito de mar, dorada, flamenco…).</p>''',
)
