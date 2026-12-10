from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Boca', ['masticación', 'saliva (amilasa)'], AC), ('Esófago', ['peristaltismo'], C2), ('Estómago', ['jugo gástrico', 'quimo'], C3),
                ('Intestino delgado', ['absorción', 'vellosidades'], C4), ('Intestino grueso', ['agua y heces'], C5)], label='Recorrido de los alimentos', bw=118, h=72)
    rows = [('Glándulas salivales', 'saliva: inicia la digestión del almidón', AC), ('Hígado', 'bilis: emulsiona las grasas', C2), ('Páncreas', 'jugo pancreático: digiere de todo', C3),
            ('Estómago', 'pepsina y ácido clorhídrico: proteínas', C4), ('Intestino', 'enzimas finales y absorción', C5)]
    f2 = tabla(rows, x2=160, size=12.5, label='Glándulas y jugos digestivos')
    return [('El tubo digestivo', f1, 'El tubo digestivo de un adulto mide unos 8 metros.'),
            ('Glándulas anejas', f2, 'Las enzimas rompen las moléculas grandes en otras pequeñas que pueden pasar a la sangre.')]


T = dict(
    n=4, id='digestivo', titulo='El aparato digestivo', bloque='El cuerpo humano', saberes=['C2'],
    objetivo='Describir los órganos del aparato digestivo y sus glándulas, explicar la digestión mecánica y química, la absorción y la egestión, y conocer hábitos que lo cuidan.',
    flash=[
        'Tubo digestivo: boca, faringe, esófago, estómago, intestino delgado, intestino grueso, ano.',
        'Glándulas anejas: salivales, hígado y páncreas.',
        'Digestión mecánica (triturar, mezclar) y química (enzimas).',
        'Absorción: en el intestino delgado, gracias a las vellosidades.',
        'Intestino grueso: absorbe agua y forma las heces; flora intestinal.',
    ],
    cero=[
        'La comida tiene moléculas grandes que no pueden entrar en la sangre: hay que romperlas.',
        'Las enzimas son como tijeras químicas que cortan esas moléculas.',
        'Lo que no se absorbe se expulsa con las heces.',
    ],
    fondo=[
        ('De la boca al estómago', r'''<p>En la <b>boca</b>, los dientes trituran y la saliva humedece y empieza a digerir el almidón: se forma el <b>bolo alimenticio</b>. La deglución lo lleva por la faringe al <b>esófago</b>, que lo empuja con ondas musculares (<b>peristaltismo</b>). En el <b>estómago</b>, el jugo gástrico, muy ácido, digiere proteínas y mata muchos microbios; el bolo se convierte en <b>quimo</b>.</p>'''),
        ('Intestino delgado', r'''<p>Mide unos 6 m. Recibe la <b>bilis</b> del hígado y el <b>jugo pancreático</b>, que terminan la digestión. Su pared tiene pliegues, <b>vellosidades</b> y microvellosidades que multiplican la superficie de absorción. Los nutrientes pasan a la sangre (o a la linfa, las grasas) y viajan a todas las células.</p>'''),
        ('Intestino grueso y salud', r'''<p>Absorbe agua y sales y alberga la <b>microbiota intestinal</b>, billones de bacterias beneficiosas que fabrican vitaminas y nos protegen. Los restos forman las <b>heces</b>, que se expulsan por el ano (<b>egestión</b>). Para cuidarlo: fibra (fruta, verdura, legumbres), agua, masticar despacio y lavarse los dientes. Enfermedades frecuentes: caries, gastroenteritis, estreñimiento.</p>
<div class="box trap"><b>Cuidado</b> Egestión (expulsar heces) no es excreción (eliminar desechos del metabolismo celular, como la orina).</div>'''),
    ],
    reel='bg3-t4-digestivo', sim=('digestion', 'Viaje de un bocadillo', 'Sigue un bocadillo por el tubo digestivo: en cada órgano verás qué le ocurre al pan, al jamón y al aceite.'),
    ejemplos=[
        dict(t='Ordenar', enun='Ordena el recorrido: intestino grueso, faringe, estómago, boca, esófago, intestino delgado.',
             sol='<p>Sigue el tubo desde la entrada.</p><p class="sol-ok">Boca, faringe, esófago, estómago, intestino delgado, intestino grueso.</p>'),
        dict(t='Función', enun='Una persona sin vesícula biliar debe tomar comidas con poca grasa. ¿Por qué?',
             sol='<p>La vesícula almacena la bilis y la libera al comer.</p><p class="sol-ok">Sin ese aporte concentrado de bilis, las grasas se emulsionan peor y se digieren con dificultad.</p>'),
        dict(t='Superficie', enun='¿Para qué sirven las vellosidades intestinales?',
             sol='<p>Aumentan mucho la superficie en contacto con el alimento.</p><p class="sol-ok">Para absorber más nutrientes en menos espacio.</p>'),
    ],
    test=[
        dict(q='¿Dónde se absorbe la mayor parte de los nutrientes?', o=[
            ('Intestino delgado', True, 'Gracias a las vellosidades.'),
            ('Estómago', False, 'Absorbe muy poco.'),
            ('Intestino grueso', False, 'Absorbe sobre todo agua.'),
            ('Esófago', False, 'Solo transporta.')]),
        dict(q='La bilis la produce…', o=[
            ('el hígado', True, 'Se guarda en la vesícula.'),
            ('el páncreas', False, 'Produce jugo pancreático.'),
            ('el estómago', False, 'Produce jugo gástrico.'),
            ('la vesícula', False, 'Solo la almacena.')]),
        dict(q='El peristaltismo es…', o=[
            ('el movimiento muscular que empuja el alimento', True, 'Ondas de contracción.'),
            ('la absorción de agua', False, 'No.'),
            ('la masticación', False, 'No.'),
            ('una enzima', False, 'No.')]),
        dict(q='Expulsar las heces se llama…', o=[
            ('egestión', True, 'Restos no digeridos.'),
            ('excreción', False, 'Es eliminar desechos del metabolismo.'),
            ('absorción', False, 'Es lo contrario.'),
            ('deglución', False, 'Es tragar.')]),
    ],
    trucos=['Dibuja el tubo y coloca las glándulas a los lados.', 'Mecánica = romper en trozos; química = romper moléculas.', 'Asocia cada jugo con el nutriente que digiere.'],
    errores=['Confundir egestión y excreción.', 'Pensar que la bilis tiene enzimas: emulsiona, no digiere.', 'Creer que la digestión empieza en el estómago.'],
    videos=[('Mli-PVObT0o', 'Glándulas y órganos del aparato digestivo (3.º ESO)', 'Cuaderno de ciencias')],
    mas=r'''<p>Experimento: pon un trozo de clara de huevo cocida en dos vasos, uno con agua y otro con zumo de piña fresca (que contiene una enzima que digiere proteínas). Observa durante dos días y explica la diferencia.</p>''',
)
