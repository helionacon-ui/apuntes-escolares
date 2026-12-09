from svgs import *
from ._fig import tabla


def figs():
    W, H = 420, 250
    b = f'<circle cx="150" cy="128" r="100" fill="none" stroke="{FG}" stroke-width="2"/>'
    b += f'<path d="M150,128 L150,28 A100,100 0 0,0 150,228 Z" fill="{C6}" opacity=".35"/>'
    b += f'<path d="M150,128 L150,28 A100,100 0 0,1 250,128 Z" fill="{C3}" opacity=".35"/>'
    b += f'<path d="M150,128 L250,128 A100,100 0 0,1 150,228 Z" fill="{C5}" opacity=".35"/>'
    b += txt(100, 132, 'verduras', FG, 12, 'middle', True) + txt(100, 148, 'y frutas', FG, 12, 'middle', True)
    b += txt(192, 92, 'cereales', FG, 11.5, 'middle', True) + txt(192, 106, 'integrales', FG, 11.5, 'middle', True)
    b += txt(192, 162, 'proteínas', FG, 11.5, 'middle', True) + txt(192, 176, 'saludables', FG, 11.5, 'middle', True)
    b += f'<rect x="300" y="60" width="36" height="110" rx="8" fill="{AC}" opacity=".25" stroke="{AC}"/>'
    b += txt(318, 190, 'agua', AC, 12, 'middle', True) + txt(318, 206, 'como bebida', MU, 11, 'middle') + txt(318, 222, 'habitual', MU, 11, 'middle')
    b += txt(150, 246, 'con aceite de oliva y poca sal', MU, 11, 'middle')
    f1 = svg(W, H, b, 'Plato saludable')
    rows = [('Antes', 'bebe con normalidad; comida ligera 2-3 h antes', AC), ('Durante', 'sorbos de agua si dura más de unos 30-45 min o hace calor', C2),
            ('Después', 'repón líquidos y come con normalidad', C3), ('Bebidas isotónicas', 'solo en esfuerzos largos e intensos', C4),
            ('Bebidas energéticas', 'no recomendadas en adolescentes: cafeína y azúcar', C5), ('Calor', 'evita las horas centrales en verano', C6)]
    f2 = tabla(rows, x2=140, size=12, label='Hidratación')
    return [('Plato saludable', f1, 'Un modelo visual sencillo: la mitad del plato, verduras y frutas; el resto, cereales integrales y proteínas.'),
            ('Hidratación', f2, 'En verano, en la Región de Murcia, la hidratación y el horario son clave para hacer deporte con seguridad.')]


T = dict(
    n=7, id='nutricion', titulo='Alimentación, hidratación y descanso', bloque='Vida activa y saludable', saberes=['A1'],
    objetivo='Relacionar alimentación, hidratación y sueño con la salud y el rendimiento, analizar críticamente mitos y mensajes publicitarios sobre dietas, suplementos y bebidas, y adoptar hábitos sostenibles y respetuosos con la diversidad corporal.',
    flash=[
        'Dieta mediterránea: verduras, frutas, legumbres, cereales integrales, aceite de oliva, pescado.',
        'Plato saludable: ½ verduras y frutas, ¼ cereales integrales, ¼ proteínas; agua.',
        'Hidratación antes, durante (si es largo o hace calor) y después.',
        'Bebidas energéticas: no recomendadas en adolescentes.',
        'Dormir 8-10 horas a tu edad es parte del entrenamiento.',
    ],
    cero=[
        'Comer bien es comer variado, no comer poco.',
        'El agua es la mejor bebida casi siempre.',
        'Dormir bien te hace rendir más en clase y en el deporte.',
    ],
    fondo=[
        ('Una alimentación saludable', r'''<p>La <b>dieta mediterránea</b>, tradicional en Murcia, es uno de los modelos más saludables: abundantes <b>verduras</b>, <b>frutas</b>, <b>legumbres</b>, cereales preferiblemente <b>integrales</b>, frutos secos, <b>aceite de oliva</b> como grasa principal, pescado con frecuencia y carnes rojas y ultraprocesados de forma ocasional. El modelo del <b>plato saludable</b> ayuda a organizar cada comida. Las personas activas necesitan más energía, pero no «alimentos especiales»: basta con comer suficiente y variado.</p>
<div class="box trap"><b>Cuidado</b> Comparar tu cuerpo con imágenes de redes sociales puede ser dañino. Si te preocupa tu alimentación o tu imagen corporal, habla con tu familia, tu tutor o un profesional sanitario.</div>'''),
        ('Hidratación', r'''<p>Durante el ejercicio perdemos agua y sales con el sudor. Bebe con normalidad a lo largo del día, también <b>antes</b> de la actividad; <b>durante</b>, toma sorbos si dura más de 30-45 minutos o hace calor; <b>después</b>, repón lo perdido. Para la mayoría de actividades escolares, el <b>agua</b> basta. Las bebidas isotónicas solo tienen sentido en esfuerzos largos e intensos. Las <b>bebidas energéticas</b> no son lo mismo: contienen mucha cafeína y azúcar y no se recomiendan en adolescentes. En los veranos murcianos, evita las horas centrales del día y vigila los síntomas de golpe de calor (dolor de cabeza, mareo, piel muy caliente).</p>'''),
        ('Descanso y sueño', r'''<p>Mientras duermes el cuerpo se recupera y el cerebro consolida lo aprendido. A los 13-18 años se recomiendan entre <b>8 y 10 horas</b> de sueño. Ayudan los horarios regulares, apagar las pantallas un rato antes de dormir y hacer ejercicio, pero no justo antes de acostarse si es muy intenso. Dormir poco aumenta el cansancio, el riesgo de lesiones y empeora el estado de ánimo.</p>'''),
        ('Mitos frecuentes', r'''<p>«<b>Sudar adelgaza</b>»: lo que se pierde es agua, que se recupera al beber. «<b>Hay que tomar suplementos para ganar músculo</b>»: con una dieta variada no hacen falta a tu edad. «<b>Saltarse comidas mejora el rendimiento</b>»: al contrario, falta energía. «<b>Los alimentos light adelgazan</b>»: solo tienen menos de algo, no son mágicos. Ante cualquier anuncio, pregúntate quién lo dice, qué vende y qué pruebas da.</p>'''),
    ],
    reel='ef1e-t7-nutricion', sim=('mitos', '¿Mito o realidad?', 'Lee cada afirmación sobre alimentación, hidratación y descanso y decide si es un mito o una realidad.'),
    ejemplos=[
        dict(t='Analizar un menú', enun=r'''<p>Comida: macarrones con tomate, filete empanado con patatas fritas, refresco y helado. ¿Cómo la mejorarías?</p>''',
             sol=r'''<p>Añadir <b>verdura</b> (ensalada o pisto), cambiar las patatas fritas por verdura o patata asada, usar pasta <b>integral</b> si es posible, sustituir el refresco por <b>agua</b> y el helado por <b>fruta</b> de temporada. No se trata de prohibir, sino de que lo ocasional no sea diario.</p>'''),
        dict(t='Hidratación', enun=r'''<p>Partido de fútbol de 90 min en junio a las 18 h en Cartagena. ¿Qué pautas de hidratación propones?</p>''',
             sol=r'''<p>Beber normalmente durante el día y un vaso de agua antes; en el partido, <b>sorbos</b> en cada pausa y en el descanso; al terminar, seguir bebiendo y comer. Por la duración y el calor, una bebida con sales puede ser útil. Ropa ligera y sombra en los descansos.</p>'''),
        dict(t='Anuncio', enun=r'''<p>Un anuncio dice: «Con este batido ganarás 5 kg de músculo en un mes». Analízalo críticamente.</p>''',
             sol=r'''<p>Promete un resultado <b>rápido y exagerado</b>, no cita pruebas independientes y quiere <b>vender</b> un producto. El músculo se gana con entrenamiento, descanso y alimentación suficiente durante meses. Desconfía de promesas milagrosas.</p>'''),
    ],
    test=[
        dict(q='Para la mayoría de las actividades escolares, la mejor bebida es…', o=[
            ('El agua', True, 'Suficiente en esfuerzos cortos.'),
            ('Una bebida energética', False, 'No recomendada en adolescentes.'),
            ('Un refresco', False, 'Mucho azúcar.'),
            ('Ninguna', False, 'Hay que hidratarse.')]),
        dict(q='A tu edad se recomienda dormir…', o=[
            ('Entre 8 y 10 horas', True, 'Adolescentes.'),
            ('5 horas', False, 'Insuficiente.'),
            ('12-14 horas', False, 'Eso es en la infancia temprana.'),
            ('Da igual', False, 'No.')]),
        dict(q='«Sudar mucho adelgaza» es…', o=[
            ('Un mito: se pierde agua', True, 'Se recupera al beber.'),
            ('Cierto siempre', False, 'No.'),
            ('Cierto con plástico', False, 'Peligroso y falso.'),
            ('Una recomendación de la OMS', False, 'No.')]),
        dict(q='En el plato saludable, la mitad son…', o=[
            ('Verduras y frutas', True, 'Base de la dieta.'),
            ('Carnes', False, 'No.'),
            ('Dulces', False, 'No.'),
            ('Pan', False, 'No.')]),
    ],
    trucos=['Plato: ½ verde, ¼ cereal integral, ¼ proteína, agua.', 'Antes, durante, después: bebe.', 'Duerme como entrenas: con regularidad.'],
    errores=['Confundir bebidas isotónicas con energéticas.', 'Saltarse comidas antes de hacer deporte.', 'Creer en suplementos milagro.'],
    videos=[('hz7Nhi3klfo', 'Plato saludable de la Universidad de Harvard en Educación Física', 'Mi Educación Física')],
    mas=r'''<p>Registra tu alimentación y tus horas de sueño durante una semana y compáralo con lo aprendido. Plantea un solo cambio realista y mantenlo un mes.</p>''',
)
