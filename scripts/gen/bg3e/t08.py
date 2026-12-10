from svgs import *
from ._fig import tabla


def figs():
    rows = [('Hipófisis', 'controla otras glándulas; hormona del crecimiento', AC), ('Tiroides', 'tiroxina: regula el metabolismo', C2), ('Páncreas', 'insulina y glucagón: glucosa en sangre', C3),
            ('Suprarrenales', 'adrenalina: respuesta al estrés', C4), ('Ovarios', 'estrógenos y progesterona', C5), ('Testículos', 'testosterona', C6)]
    f1 = tabla(rows, x2=120, size=12.5, label='Glándulas endocrinas')
    rows2 = [('Huesos', '206 en el adulto: sostén, protección, fabrican células sanguíneas', AC), ('Articulaciones', 'unen huesos: móviles, semimóviles y fijas', C2),
             ('Músculos', 'más de 600; se contraen y tiran de los huesos', C3), ('Tendones', 'unen músculo y hueso', C4), ('Ligamentos', 'unen hueso con hueso', C5)]
    f2 = tabla(rows2, x2=125, size=12.5, label='El aparato locomotor')
    return [('Hormonas', f1, 'Las hormonas viajan por la sangre y actúan sobre órganos lejanos: su efecto es más lento y duradero que el nervioso.'),
            ('Moverse', f2, 'Los músculos trabajan por parejas: cuando uno se contrae, el antagonista se relaja.')]


T = dict(
    n=8, id='endocrino-locomotor', titulo='El sistema endocrino y el aparato locomotor', bloque='El cuerpo humano', saberes=['C3', 'D2'],
    objetivo='Conocer las principales glándulas endocrinas y sus hormonas, comparar la coordinación nerviosa y hormonal, y describir huesos, articulaciones y músculos con hábitos para cuidarlos.',
    flash=[
        'Hormonas: mensajeros químicos que viajan por la sangre.',
        'Insulina (páncreas): baja la glucosa en sangre; su falta causa diabetes tipo 1.',
        'Adrenalina: prepara para «luchar o huir».',
        'Esqueleto: 206 huesos; articulaciones móviles, semimóviles y fijas.',
        'Músculos antagonistas: bíceps y tríceps.',
    ],
    cero=[
        'El sistema nervioso manda mensajes eléctricos rápidos; el endocrino, químicos y lentos.',
        'En la pubertad, las hormonas producen grandes cambios en el cuerpo.',
        'Los huesos están vivos: crecen, se reparan y almacenan calcio.',
    ],
    fondo=[
        ('El sistema endocrino', r'''<p>La <b>hipófisis</b>, controlada por el hipotálamo, regula a las demás glándulas. El <b>páncreas</b> mantiene la glucosa estable: tras comer libera <b>insulina</b>; en ayunas, <b>glucagón</b>. En la <b>diabetes tipo 1</b> no se fabrica insulina y hay que inyectarla; la <b>tipo 2</b> se relaciona con el sedentarismo y la obesidad. En la <b>pubertad</b>, las hormonas sexuales producen el estirón, el vello y los demás caracteres sexuales secundarios.</p>'''),
        ('Huesos y articulaciones', r'''<p>El esqueleto sostiene, protege (el cráneo al encéfalo, las costillas a corazón y pulmones) y, en la médula ósea roja, fabrica células de la sangre. Las <b>articulaciones móviles</b> (rodilla, hombro) tienen cartílago y líquido sinovial. Los huesos necesitan calcio, vitamina D (sol) y ejercicio para ser densos.</p>'''),
        ('Músculos y lesiones', r'''<p>Los músculos esqueléticos son voluntarios y se unen al hueso por <b>tendones</b>. Trabajan en parejas antagonistas: el bíceps flexiona el codo y el tríceps lo extiende. Lesiones frecuentes: esguinces (ligamentos), fracturas (hueso), tendinitis y contracturas. Prevención: calentar, buena técnica y postura, mochila con las dos asas y bien ajustada.</p>
<div class="box trap"><b>Cuidado</b> Tendón une músculo con hueso; ligamento, hueso con hueso.</div>'''),
    ],
    reel='bg3-t8-endocrino', sim=('glucosa', 'Glucosa e insulina', 'Elige qué comes y cuándo: verás cómo sube la glucosa en sangre y cómo la insulina la devuelve a su nivel, con y sin diabetes.'),
    ejemplos=[
        dict(t='Nervioso u hormonal', enun='Clasifica: a) retirar la mano del fuego; b) crecer 10 cm en un año; c) el corazón se acelera ante un susto.',
             sol='<p>a) es un reflejo; b) hormona del crecimiento; c) adrenalina (junto con el sistema nervioso).</p><p class="sol-ok">a) nervioso · b) hormonal · c) ambos.</p>'),
        dict(t='Antagonistas', enun='Al dar una patada al balón, ¿qué músculo de la parte delantera del muslo se contrae y cuál se relaja?',
             sol='<p>Extender la rodilla.</p><p class="sol-ok">Se contrae el cuádriceps y se relajan los isquiotibiales.</p>'),
        dict(t='Lesión', enun='Una jugadora se tuerce el tobillo y se le estira un ligamento. ¿Qué lesión es?',
             sol='<p>Afecta a la unión entre huesos.</p><p class="sol-ok">Un esguince.</p>'),
    ],
    test=[
        dict(q='¿Qué hormona baja la glucosa en sangre?', o=[
            ('insulina', True, 'La fabrica el páncreas.'),
            ('glucagón', False, 'La sube.'),
            ('adrenalina', False, 'La sube.'),
            ('tiroxina', False, 'Regula el metabolismo.')]),
        dict(q='La glándula que controla a las demás es…', o=[
            ('la hipófisis', True, 'Junto con el hipotálamo.'),
            ('el tiroides', False, 'No.'),
            ('el páncreas', False, 'No.'),
            ('el timo', False, 'No.')]),
        dict(q='Un tendón une…', o=[
            ('músculo y hueso', True, 'Transmite la fuerza.'),
            ('hueso y hueso', False, 'Eso es un ligamento.'),
            ('dos músculos', False, 'No.'),
            ('nervio y músculo', False, 'No.')]),
        dict(q='La médula ósea roja…', o=[
            ('fabrica células de la sangre', True, 'Glóbulos y plaquetas.'),
            ('es parte del sistema nervioso', False, 'Esa es la médula espinal.'),
            ('une los huesos', False, 'No.'),
            ('produce insulina', False, 'No.')]),
    ],
    trucos=['Nervioso: rápido y breve. Hormonal: lento y duradero.', 'Tendón: músculo-hueso. Ligamento: hueso-hueso.', 'Sol, calcio y ejercicio para unos huesos fuertes.'],
    errores=['Confundir médula ósea y médula espinal.', 'Pensar que la diabetes tipo 1 se debe a comer dulces.', 'Confundir tendón y ligamento.'],
    videos=[('56-AFjqrJ_U', 'La coordinación endocrina (3.º ESO)', 'Víctor Blanco Gozalo')],
    mas=r'''<p>Revisa tu postura al estudiar y el peso de tu mochila (no debería superar el 10-15 % de tu peso). Propón tres cambios para cuidar tu espalda.</p>''',
)
