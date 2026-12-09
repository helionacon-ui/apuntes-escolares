from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Nitratos', ['abonos del campo', 'llegan al agua'], C4), ('Algas', ['crecen sin', 'control'], C6), ('Sin luz', ['mueren las', 'praderas'], MU),
                ('Sin oxígeno', ['al descomponerse', 'la materia'], C2), ('Mortandad', ['peces', '(2019, 2021)'], C5)], label='Eutrofización del Mar Menor')
    rows = [('Productores', 'plantas y algas: fotosíntesis', C6), ('Consumidores', 'herbívoros y carnívoros', C2), ('Descomponedores', 'hongos y bacterias reciclan', MU),
            ('Energía', 'fluye y se pierde (~10 % pasa al nivel siguiente)', C4), ('Materia', 'se recicla en ciclos (C, N, agua)', AC)]
    f2 = tabla(rows, x2=150, size=12.5, label='Claves del ecosistema')
    return [('Eutrofización', f1, 'Un caso cercano de ruptura del equilibrio.'),
            ('Ecosistema', f2, 'La energía fluye; la materia circula.')]


T = dict(
    n=12, id='ecologia', titulo='Ecosistemas y sostenibilidad', bloque='Ecología y sostenibilidad', saberes=['F1', 'F2'],
    objetivo='Describir los componentes de un ecosistema, las relaciones tróficas, el flujo de energía y los ciclos de materia, y analizar impactos ambientales como la crisis del Mar Menor y el cambio climático, proponiendo soluciones sostenibles.',
    flash=[
        'Ecosistema = biocenosis (seres vivos) + biotopo (medio físico).',
        'Niveles tróficos: productores, consumidores y descomponedores.',
        'Regla del 10 %: solo una pequeña parte de la energía pasa al nivel siguiente.',
        'La materia se recicla (ciclo del carbono, del nitrógeno); la energía no.',
        'Impactos: eutrofización (Mar Menor), cambio climático, pérdida de biodiversidad; respuesta: sostenibilidad.',
    ],
    cero=[
        'Un ecosistema son los seres vivos de un lugar y el medio donde viven.',
        'Unos se comen a otros: así pasa la energía de unos a otros.',
        'Las actividades humanas pueden romper ese equilibrio.',
    ],
    fondo=[
        ('Componentes y relaciones', r'''<p>El <b>biotopo</b> (agua, suelo, clima) y la <b>biocenosis</b> (seres vivos) forman el ecosistema. Entre los seres vivos hay relaciones: depredación, competencia, parasitismo, mutualismo… Los <b>productores</b> fabrican materia orgánica con la luz; los <b>consumidores</b> se alimentan de otros; los <b>descomponedores</b> devuelven los nutrientes al suelo. Las cadenas se entrelazan en <b>redes tróficas</b>.</p>'''),
        ('Energía y materia', r'''<p>La energía entra como luz y en cada nivel trófico se pierde la mayor parte como calor: por eso las cadenas tienen pocos eslabones y las pirámides de energía se estrechan. La materia, en cambio, se recicla: en el <b>ciclo del carbono</b>, el CO₂ pasa a las plantas por fotosíntesis y vuelve a la atmósfera por respiración y combustión.</p>'''),
        ('Impactos y sostenibilidad', r'''<p>El <b>Mar Menor</b>, la mayor laguna salada de Europa, sufre <b>eutrofización</b>: el exceso de nutrientes (sobre todo nitratos de la agricultura intensiva, también vertidos) dispara el crecimiento de algas, el agua se enturbia y, al descomponerse la materia, falta oxígeno; hubo mortandades masivas de peces en 2019 y 2021. En 2022 se le reconoció personalidad jurídica. El <b>cambio climático</b>, por el aumento de gases de efecto invernadero, agrava sequías y episodios de lluvias extremas. La <b>sostenibilidad</b> busca usar los recursos sin comprometer a las generaciones futuras: ahorro de agua y energía, renovables, consumo responsable y protección de espacios naturales.</p>
<div class="box trap"><b>Cuidado</b> El efecto invernadero natural es bueno (sin él la Tierra estaría helada): el problema es su aumento.</div>'''),
    ],
    reel='bg1e-t12-ecologia', sim=('piramide', 'Pirámide de energía', 'Ajusta la energía que captan los productores y la eficiencia de transferencia: verás cuánta energía llega a cada nivel y por qué las cadenas son cortas.'),
    ejemplos=[
        dict(t='Energía', enun='Los productores de un ecosistema captan 20 000 kJ. Con una eficiencia del 10 %, ¿cuánta energía llega a los consumidores secundarios?',
             sol='<p>Primarios: 2 000 kJ; secundarios: 200 kJ.</p><p class="sol-ok">200 kJ.</p>'),
        dict(t='Cadena', enun='Construye una cadena trófica del Mar Menor con tres eslabones.',
             sol='<p>Algas y fanerógamas marinas → pequeños crustáceos → caballito de mar.</p><p class="sol-ok">Productor → consumidor 1.º → consumidor 2.º.</p>'),
        dict(t='Impacto', enun='¿Por qué el exceso de nitratos acaba matando peces?',
             sol='<p>Provoca un crecimiento masivo de algas; al morir y descomponerse, las bacterias consumen el oxígeno del agua y los peces se asfixian.</p><p class="sol-ok">Eutrofización y anoxia.</p>'),
    ],
    test=[
        dict(q='El biotopo es…', o=[
            ('el medio físico del ecosistema', True, 'Agua, suelo, clima.'),
            ('el conjunto de seres vivos', False, 'Es la biocenosis.'),
            ('un tipo de alga', False, 'No.'),
            ('un nivel trófico', False, 'No.')]),
        dict(q='Los hongos y bacterias que reciclan la materia son…', o=[
            ('descomponedores', True, 'Cierran el ciclo.'),
            ('productores', False, 'No fabrican materia con luz.'),
            ('herbívoros', False, 'No.'),
            ('depredadores', False, 'No.')]),
        dict(q='La energía en un ecosistema…', o=[
            ('fluye y se pierde como calor', True, 'No se recicla.'),
            ('se recicla siempre', False, 'Eso hace la materia.'),
            ('aumenta en cada nivel', False, 'Disminuye.'),
            ('no existe', False, 'No.')]),
        dict(q='La eutrofización del Mar Menor se debe sobre todo a…', o=[
            ('exceso de nutrientes (nitratos)', True, 'De origen agrícola y vertidos.'),
            ('falta de sal', False, 'No.'),
            ('el frío', False, 'No.'),
            ('los terremotos', False, 'No.')]),
    ],
    trucos=['Energía: flecha de un solo sentido. Materia: círculo.', 'Divide entre 10 en cada nivel.', 'Más nutrientes no siempre es mejor.'],
    errores=['Decir que la energía se recicla.', 'Olvidar a los descomponedores.', 'Confundir efecto invernadero con agujero de ozono.'],
    videos=[('S8pgmBBvVBc', 'Niveles tróficos, ciclo de materia y flujo de energía', 'Ángel Bardasco')],
    mas=r'''<p>Consulta los datos abiertos del estado del Mar Menor (temperatura, clorofila, oxígeno) que publican organismos científicos y haz una gráfica de su evolución.</p>''',
)
