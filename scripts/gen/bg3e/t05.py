from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Nariz / boca', ['filtra y', 'calienta el aire'], AC), ('Tráquea', ['anillos de', 'cartílago'], C2), ('Bronquios', ['y bronquiolos'], C3),
                ('Alveolos', ['intercambio', 'O₂ ⇄ CO₂'], C4)], label='Vías respiratorias', bw=110, h=72)
    rows = [('Corazón', '4 cavidades: 2 aurículas y 2 ventrículos', AC), ('Arterias', 'salen del corazón; paredes gruesas', C4), ('Venas', 'vuelven al corazón; tienen válvulas', C2),
            ('Capilares', 'finísimos: intercambio con las células', C3), ('Circulación menor', 'corazón → pulmones → corazón', C5), ('Circulación mayor', 'corazón → cuerpo → corazón', C6)]
    f2 = tabla(rows, x2=150, size=12.5, label='El aparato circulatorio')
    return [('Respirar', f1, 'En los alveolos el oxígeno pasa a la sangre y el dióxido de carbono sale de ella.'),
            ('Circular', f2, 'La circulación humana es doble y completa: la sangre oxigenada y la no oxigenada no se mezclan.')]


T = dict(
    n=5, id='respiracion-circulacion', titulo='Respiración y circulación', bloque='El cuerpo humano', saberes=['C2'],
    objetivo='Explicar la ventilación pulmonar y el intercambio de gases, describir el corazón, los vasos sanguíneos y la doble circulación, y conocer la composición de la sangre y hábitos cardiosaludables.',
    flash=[
        'Inspiración: el diafragma baja y entra aire. Espiración: sube y sale.',
        'Intercambio en los alveolos por difusión: O₂ a la sangre, CO₂ al aire.',
        'Corazón: 4 cavidades; las válvulas impiden el retroceso.',
        'Doble circulación: menor (pulmones) y mayor (resto del cuerpo).',
        'Sangre: plasma, glóbulos rojos (O₂), glóbulos blancos (defensa), plaquetas (coagulación).',
    ],
    cero=[
        'Respiramos para llevar oxígeno a las células, que lo usan para obtener energía.',
        'La sangre es el «transporte» del cuerpo y el corazón, su bomba.',
        'Late unas 70 veces por minuto en reposo.',
    ],
    fondo=[
        ('El aparato respiratorio', r'''<p>El aire entra por las <b>fosas nasales</b> (que lo filtran, humedecen y calientan), pasa por faringe, laringe, tráquea y bronquios, y llega a unos 300 millones de <b>alveolos</b>. Sus paredes son tan finas que los gases pasan por difusión a los capilares. Los músculos intercostales y el <b>diafragma</b> mueven el aire. El tabaco paraliza los cilios que limpian las vías respiratorias y daña los alveolos.</p>'''),
        ('Corazón y vasos', r'''<p>El corazón es un músculo con <b>aurículas</b> (reciben sangre) y <b>ventrículos</b> (la impulsan). Cada latido tiene una <b>sístole</b> (contracción) y una <b>diástole</b> (relajación). En reposo bombea unos 70 mL por latido: con 70 latidos por minuto mueve unos 5 L/min, casi todo el volumen de sangre de un adulto. Las <b>arterias</b> llevan la sangre desde el corazón; las <b>venas</b>, hacia él; los <b>capilares</b> conectan ambas.</p>'''),
        ('La sangre y la salud', r'''<p>El <b>plasma</b> (agua con nutrientes, sales y proteínas) transporta las células: <b>glóbulos rojos</b> con hemoglobina, <b>glóbulos blancos</b> y <b>plaquetas</b>. España es líder mundial en donación de órganos y la donación de sangre (a partir de 18 años) salva vidas cada día. Hábitos cardiosaludables: ejercicio regular, dieta mediterránea, no fumar y dormir bien.</p>
<div class="box trap"><b>Cuidado</b> No todas las arterias llevan sangre oxigenada: la arteria pulmonar lleva sangre pobre en oxígeno a los pulmones.</div>'''),
    ],
    reel='bg3-t5-circulacion', sim=('corazon', 'Tu corazón en números', 'Cambia la frecuencia cardíaca y el volumen de cada latido: verás el gasto cardíaco, los latidos al día y cuánto tarda la sangre en dar la vuelta.'),
    ejemplos=[
        dict(t='Gasto cardíaco', enun='Durante una carrera, el corazón late 150 veces por minuto y expulsa 100 mL por latido. ¿Cuántos litros bombea por minuto?',
             sol=r'''<p>\(150\cdot100=15\,000\) mL.</p><p class="sol-ok">15 L/min, tres veces más que en reposo.</p>'''),
        dict(t='Recorrido', enun='Ordena el recorrido de un glóbulo rojo desde el ventrículo derecho hasta la aurícula izquierda.',
             sol='<p>Es la circulación menor.</p><p class="sol-ok">Ventrículo derecho → arteria pulmonar → capilares de los pulmones → venas pulmonares → aurícula izquierda.</p>'),
        dict(t='Intercambio', enun='¿Por qué el aire espirado tiene menos oxígeno y más CO₂ que el inspirado?',
             sol='<p>En los alveolos hay difusión de gases.</p><p class="sol-ok">Parte del O₂ pasa a la sangre y el CO₂ producido por las células pasa al aire de los alveolos.</p>'),
    ],
    test=[
        dict(q='¿Dónde se produce el intercambio de gases?', o=[
            ('en los alveolos', True, 'Paredes finísimas con capilares.'),
            ('en la tráquea', False, 'Solo conduce el aire.'),
            ('en el corazón', False, 'No.'),
            ('en la laringe', False, 'Tiene las cuerdas vocales.')]),
        dict(q='Las venas…', o=[
            ('llevan la sangre hacia el corazón', True, 'Y tienen válvulas.'),
            ('siempre llevan sangre sin oxígeno', False, 'Las venas pulmonares llevan sangre oxigenada.'),
            ('salen del corazón', False, 'Esas son las arterias.'),
            ('no tienen paredes', False, 'Sí tienen.')]),
        dict(q='Las células que transportan el oxígeno son…', o=[
            ('glóbulos rojos', True, 'Gracias a la hemoglobina.'),
            ('glóbulos blancos', False, 'Defienden.'),
            ('plaquetas', False, 'Coagulan.'),
            ('neuronas', False, 'No.')]),
        dict(q='La circulación humana es…', o=[
            ('doble y completa', True, 'Dos circuitos y sin mezcla.'),
            ('simple', False, 'Eso es en peces.'),
            ('abierta', False, 'Eso es en insectos.'),
            ('doble e incompleta', False, 'Eso es en anfibios.')]),
    ],
    trucos=['Arteria = Aleja del corazón.', 'Lado derecho del corazón: sangre pobre en O₂; izquierdo: rica.', 'Tómate el pulso en reposo y tras subir escaleras.'],
    errores=['Decir que las arterias siempre llevan sangre oxigenada.', 'Confundir respiración (celular) con ventilación (mover aire).', 'Pensar que el diafragma sube al inspirar.'],
    videos=[('fxgrwhS0M64', 'El aparato circulatorio (3.º ESO)', 'Color Comunitaria - antes Onda Color de Málaga')],
    mas=r'''<p>Mide tu frecuencia cardíaca en reposo, justo después de un minuto de saltos y cada minuto durante la recuperación. Dibuja la gráfica: cuanto antes vuelve al reposo, mejor forma física.</p>''',
)
