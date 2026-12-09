from svgs import *
from ._fig import tabla


def figs():
    b = ''
    # pieza en L: alzado, planta, perfil (sistema europeo)
    def L(x, y, w, h, t, c, s):
        return (f'<path d="M{x},{y} h{t} v{h - t} h{w - t} v{t} h{-w} z" fill="{c}" fill-opacity=".15" stroke="{c}" stroke-width="2"/>' + txt(x + w / 2, y + h + 16, s, c, 12, 'middle', True))
    b += L(40, 20, 90, 70, 30, AC, 'Alzado')
    b += f'<rect x="40" y="130" width="90" height="50" fill="{C2}" fill-opacity=".15" stroke="{C2}" stroke-width="2"/>' + line(70, 130, 70, 180, C2, 1.5) + txt(85, 196, 'Planta', C2, 12, 'middle', True)
    b += f'<rect x="170" y="20" width="50" height="70" fill="{C4}" fill-opacity=".15" stroke="{C4}" stroke-width="2"/>' + line(170, 60, 220, 60, C4, 1.5) + txt(195, 106, 'Perfil izq.', C4, 12, 'middle', True)
    b += line(30, 115, 250, 115, MU, .8, dash=True) + line(150, 10, 150, 200, MU, .8, dash=True)
    b += txt(330, 60, 'Planta debajo', FG, 11.5, 'middle') + txt(330, 76, 'del alzado;', FG, 11.5, 'middle') + txt(330, 92, 'perfil izquierdo', FG, 11.5, 'middle') + txt(330, 108, 'a la derecha', FG, 11.5, 'middle')
    f1 = svg(400, 210, b, 'Vistas de una pieza en L (sistema europeo)')
    rows = [('1:1', 'natural: el dibujo mide lo mismo que el objeto', AC), ('1:20', 'reducción: 1 cm del plano = 20 cm reales', C2), ('5:1', 'ampliación: piezas pequeñas', C4),
            ('Cotas', 'siempre la medida real, en mm', C5), ('CAD', 'diseño por ordenador: 2D (planos) y 3D (modelos)', C6)]
    f2 = tabla(rows, x2=80, size=12.5, label='Escalas y acotación')
    return [('Vistas', f1, 'Alzado (de frente), planta (desde arriba) y perfil (de lado).'),
            ('Escalas', f2, 'Escala = medida en el dibujo : medida real.')]


T = dict(
    n=2, id='graficos', titulo='Expresión gráfica: vistas, escalas y CAD', bloque='Comunicación y difusión de ideas', saberes=['B1'],
    objetivo='Representar objetos con bocetos, croquis y vistas, aplicar escalas y normas de acotación, y crear modelos sencillos con programas de diseño asistido por ordenador.',
    flash=[
        'Boceto: dibujo rápido a mano alzada. Croquis: a mano, con medidas. Plano: con instrumentos o CAD.',
        'Vistas: alzado, planta y perfil (sistema europeo: planta debajo, perfil izquierdo a la derecha).',
        'Escala = dibujo : realidad. 1:50 reduce; 2:1 amplía.',
        'Las cotas indican la medida real en milímetros, sea cual sea la escala.',
        'CAD 3D: se parte de formas básicas y se suman, restan o extruyen.',
    ],
    cero=[
        'Para fabricar algo, otros tienen que entender cómo es.',
        'El dibujo técnico es un idioma común con reglas.',
        'Hoy casi todo se dibuja con el ordenador.',
    ],
    fondo=[
        ('Del boceto al plano', r'''<p>Las ideas empiezan con <b>bocetos</b> a mano alzada. Cuando se elige una, se hace un <b>croquis</b> con proporciones y medidas. El <b>plano</b> definitivo se hace con instrumentos o con un programa de <b>CAD</b> (diseño asistido por ordenador), siguiendo normas.</p>'''),
        ('Vistas y perspectivas', r'''<p>Un objeto se describe con sus <b>vistas</b>: <b>alzado</b> (de frente), <b>planta</b> (desde arriba) y <b>perfil</b> (desde un lado). En el sistema europeo, la planta va debajo del alzado y el perfil izquierdo, a la derecha. Las <b>perspectivas</b> (caballera, isométrica) dan una imagen en 3D más fácil de entender a primera vista.</p>'''),
        ('Escalas y cotas', r'''<p>La <b>escala</b> relaciona el dibujo con la realidad: en 1:20, 1 cm del plano son 20 cm reales. Un plano de vivienda suele ir a 1:50 o 1:100; una pieza diminuta, a 2:1 o 5:1. Las <b>cotas</b> llevan la medida real en milímetros, con líneas de cota, flechas y cifras encima.</p>
<div class="box trap"><b>Cuidado</b> Si dibujas a 1:2 una pieza de 80 mm, la dibujas de 40 mm pero la acotas con 80.</div>'''),
    ],
    reel='te2-t2-graficos', sim=('escala', 'Escalas y formatos', 'Introduce las medidas reales de un objeto, elige la escala y comprueba si el dibujo cabe en un A4, A3 o A2.'),
    ejemplos=[
        dict(t='Escala', enun='Una mesa de 1200 mm se dibuja a escala 1:10. ¿Cuánto mide en el plano?',
             sol='<p>1200 / 10 = 120 mm = 12 cm.</p><p class="sol-ok">12 cm, acotada con 1200.</p>'),
        dict(t='Escala real', enun='En un plano a 1:50 de un aula del instituto, una pared mide 16 cm. ¿Cuánto mide de verdad?',
             sol='<p>16 × 50 = 800 cm = 8 m.</p><p class="sol-ok">8 m.</p>'),
        dict(t='Vistas', enun='¿Qué vista muestra la altura y la anchura de un objeto? ¿Y la anchura y la profundidad?',
             sol='<p>El alzado muestra anchura y altura; la planta, anchura y profundidad; el perfil, profundidad y altura.</p><p class="sol-ok">Cada vista, dos dimensiones.</p>'),
    ],
    test=[
        dict(q='Una escala 1:100 es de…', o=[
            ('reducción', True, 'El dibujo es 100 veces menor.'),
            ('ampliación', False, 'Sería 100:1.'),
            ('tamaño natural', False, 'Es 1:1.'),
            ('ninguna', False, 'No.')]),
        dict(q='En el sistema europeo, la planta se coloca…', o=[
            ('debajo del alzado', True, 'Norma europea.'),
            ('encima del alzado', False, 'Sistema americano.'),
            ('a la izquierda', False, 'No.'),
            ('donde quieras', False, 'Hay norma.')]),
        dict(q='Las cotas indican…', o=[
            ('la medida real', True, 'En mm.'),
            ('la medida en el papel', False, 'No.'),
            ('la escala', False, 'Va aparte.'),
            ('el material', False, 'No.')]),
        dict(q='CAD significa…', o=[
            ('diseño asistido por ordenador', True, 'Computer Aided Design.'),
            ('cálculo de alturas', False, 'No.'),
            ('control automático digital', False, 'No.'),
            ('código abierto', False, 'No.')]),
    ],
    trucos=['Escala: dibujo / realidad.', 'Alzado arriba, planta debajo, perfil izquierdo a la derecha.', 'Cota = medida real.'],
    errores=['Acotar con la medida del papel.', 'Confundir 1:20 con 20:1.', 'Cambiar de lugar las vistas.'],
    videos=[('CIND0TViFZw', 'Vistas de un plano: alzado, planta y perfil en los sistemas europeo y americano', 'elmaestrodetecno')],
    mas=r'''<p>Diseña en un programa de CAD 3D gratuito sin registro una llave con tu nombre en relieve y prepara sus vistas.</p>''',
)
